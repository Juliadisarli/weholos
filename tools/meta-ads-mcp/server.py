"""Conector local de solo lectura para Meta Ads (Weholos).

Usa la Graph API con GET únicamente. No crea, edita, pausa ni publica nada.

Variables de entorno (se configuran en claude_desktop_config.json, nunca en el chat):
  META_ADS_TOKEN        Token de System User con permiso ads_read sobre la cuenta publicitaria.
  META_GRAPH_VERSION    Versión de la Graph API (por defecto v21.0; revisar la vigente).
"""

import json
import os
import urllib.parse
import urllib.request
import urllib.error

from fastmcp import FastMCP

GRAPH = os.environ.get("META_GRAPH_VERSION", "v21.0")
BASE = f"https://graph.facebook.com/{GRAPH}"

mcp = FastMCP("meta-ads-weholos")


def _token() -> str:
    token = os.environ.get("META_ADS_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Falta META_ADS_TOKEN en la configuración del conector.")
    return token


def _get(path: str, params: dict | None = None) -> dict:
    """GET a la Graph API. Solo lectura."""
    q = dict(params or {})
    q["access_token"] = _token()
    url = f"{BASE}/{path.lstrip('/')}?{urllib.parse.urlencode(q)}"
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": "weholos-meta-ads-mcp"})
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise RuntimeError(f"Graph API {e.code}: {body[:500]}") from None


def _all_pages(path: str, params: dict, limit: int = 500) -> list:
    """Sigue la paginación de la Graph API hasta `limit` filas."""
    out: list = []
    data = _get(path, params)
    while True:
        out.extend(data.get("data", []))
        nxt = data.get("paging", {}).get("next")
        if not nxt or len(out) >= limit:
            break
        with urllib.request.urlopen(nxt, timeout=60) as resp:  # next ya trae el token
            data = json.loads(resp.read().decode("utf-8"))
    return out[:limit]


def _act(account_id: str) -> str:
    acc = str(account_id).strip()
    return acc if acc.startswith("act_") else f"act_{acc}"


@mcp.tool
def list_ad_accounts() -> list:
    """Lista las cuentas publicitarias a las que tiene acceso el token."""
    return _all_pages("me/adaccounts", {
        "fields": "id,name,account_status,currency,business_name",
    })


@mcp.tool
def list_campaigns(account_id: str, status: str = "") -> list:
    """Campañas de una cuenta publicitaria. status opcional: ACTIVE, PAUSED, etc."""
    params = {"fields": "id,name,objective,status,daily_budget,lifetime_budget,start_time,stop_time"}
    if status:
        params["effective_status"] = json.dumps([status.upper()])
    return _all_pages(f"{_act(account_id)}/campaigns", params)


@mcp.tool
def list_ads(account_id: str, page_id: str = "", limit: int = 200) -> list:
    """Anuncios de una cuenta. Si se pasa page_id, filtra por la página de la marca
    (effective_object_story_id empieza con '<page_id>_'). Útil en cuentas compartidas."""
    rows = _all_pages(f"{_act(account_id)}/ads", {
        "fields": "id,name,status,effective_status,campaign_id,adset_id,created_time,"
                  "creative{id,effective_object_story_id,title,body,object_type}",
    }, limit=limit)
    if page_id:
        rows = [r for r in rows if str(
            (r.get("creative") or {}).get("effective_object_story_id", "")
        ).startswith(f"{page_id}_")]
    return rows


@mcp.tool
def account_insights(account_id: str, since: str, until: str,
                     level: str = "campaign") -> list:
    """Métricas de la cuenta entre dos fechas (AAAA-MM-DD).
    level: account, campaign, adset o ad. Devuelve gasto, alcance, impresiones,
    clics y acciones (conversaciones, registros, etc.) tal como los reporta Meta."""
    if level not in {"account", "campaign", "adset", "ad"}:
        raise ValueError("level debe ser account, campaign, adset o ad")
    params = {
        "level": level,
        "time_range": json.dumps({"since": since, "until": until}),
        "fields": "campaign_name,adset_name,ad_name,spend,impressions,reach,clicks,ctr,cpc,"
                  "actions,cost_per_action_type,account_currency",
        "time_increment": "all_days",
    }
    return _all_pages(f"{_act(account_id)}/insights", params)


@mcp.tool
def ad_insights(ad_id: str, since: str, until: str) -> list:
    """Métricas de un anuncio puntual entre dos fechas (AAAA-MM-DD)."""
    return _all_pages(f"{ad_id}/insights", {
        "time_range": json.dumps({"since": since, "until": until}),
        "fields": "ad_name,spend,impressions,reach,clicks,ctr,actions,video_thruplay_watched_actions",
    })


if __name__ == "__main__":
    mcp.run()
