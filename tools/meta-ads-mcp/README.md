# Conector local · Meta Ads (Weholos)

Servidor MCP de **solo lectura** para la cuenta publicitaria de Weholos. Solo hace GET a la Graph API: no crea, edita, pausa ni publica anuncios.

Herramientas: `list_ad_accounts`, `list_campaigns`, `list_ads` (con filtro por página), `account_insights`, `ad_insights`.

## 1. Crear el token (una sola vez)

1. En [Meta for Developers](https://developers.facebook.com), creá una app de tipo **Business** y agregá el producto **Marketing API**.
2. En **Business Manager de Weholos → Configuración → Usuarios → Usuarios del sistema**, creá un usuario del sistema (rol Empleado o Admin según corresponda).
3. Asignale la cuenta publicitaria de Weholos con permiso **Ver rendimiento** (solo lectura).
4. Generá un token para esa app con el permiso `ads_read` (y `business_management` si lo pide para listar cuentas). Guardalo: no se vuelve a mostrar.

El token nunca va en el chat ni en este repositorio.

## 2. Configurar Claude Desktop

Abrí `~/Library/Application Support/Claude/claude_desktop_config.json` y agregá el servidor en `mcpServers` (ajustá la ruta absoluta si cambia):

```json
{
  "mcpServers": {
    "meta-ads-weholos": {
      "command": "/Users/juliadisarli/Documents/GitHub/weholos/tools/meta-ads-mcp/.venv/bin/python",
      "args": ["/Users/juliadisarli/Documents/GitHub/weholos/tools/meta-ads-mcp/server.py"],
      "env": {
        "META_ADS_TOKEN": "PEGAR_TOKEN_AQUI",
        "META_GRAPH_VERSION": "v21.0"
      }
    }
  }
}
```

Reiniciá Claude Desktop para que cargue el servidor.

## 3. Probar

En una conversación nueva, pedí: "listá las cuentas publicitarias de Meta". Debería aparecer la cuenta de Weholos. Si la cuenta es compartida con otras marcas, usá `list_ads` con `page_id` de Weholos para filtrar.

## Notas

- Si la versión `v21.0` de la Graph API ya no está vigente, cambiá `META_GRAPH_VERSION` por la actual.
- Los datos de campañas se toman tal cual los reporta Meta: no se inventan gastos ni conversiones.
- Para instalar el entorno de nuevo: `python3 -m venv .venv && ./.venv/bin/pip install fastmcp`.
