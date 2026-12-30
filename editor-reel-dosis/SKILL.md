---
name: "editor-reel-dosis"
description: "Arma el video final de un reel de la serie Dosis (1080x1920, 30 fps): ilustraciones animadas sobre blanco, texto que aparece palabra por palabra sincronizado con la voz y pantalla del artículo y portada con latido al final. Usar cuando un Dosis ya tiene ilustraciones y voz, o para corregir el montaje de un Dosis."
---

# Editor de la serie Dosis

**Paso 4** de la producción de Dosis. Junta lo que dejaron los pasos anteriores en `reel.mp4`, listo para la revisión final humana.

## Entrada y salida

| Entra (en la carpeta de producción) | Sale |
|---|---|
| `escenas.json`, `ilustraciones/NN.svg`, `voz/voz.mp3`, `voz/tiempos.json` | `reel.html` (el reel animado, se abre en el navegador), `previa.jpg` (un cuadro por escena) y `reel.mp4` |

## Flujo

1. Confirmar que el guion está en estado **Ilustrado** y **Con voz**.
2. **Validar la sincronía** antes de renderizar:
   `python editor-reel-dosis/scripts/validar_sincronia.py <carpeta_produccion>`
   Escribe `validacion_sincronia.md`. Comprueba que el subtítulo sea igual a la voz y que cada palabra aparezca cuando se oye: Whisper escucha el audio y, si no coincide, la medición del sonido desempata. Tiene que dar **OK**. Si da error, corregir la voz o el guion y volver a generar la voz.
3. Renderizar (si el `reel.mp4` está abierto en un reproductor, cerrarlo o queda trabado):
   `python editor-reel-dosis/scripts/renderizar.py <carpeta_produccion> [--musica pista.mp3]`
   Tarda alrededor de un minuto: usa 3 Chromes en paralelo (`--procesos`). Cerrar antes el `reel.mp4` anterior en el reproductor.
4. **Revisar** `previa.jpg` y mirar `reel.mp4` entero con sonido, en el reproductor de Windows (el de VS Code no reproduce el audio AAC y parece mudo):
   - el reel arranca directo con el cuadro 1; la portada se lee completa al final y el latido se oye (un tuc-tuc en "Dosis", otro en la palabra clave);
   - el título del artículo de la pantalla final es el correcto y su link abre;
   - los sonidos acompañan sin distraer;
   - el texto aparece con la voz, sin adelantarse ni atrasarse;
   - los dibujos aparecen cuando se nombran;
   - nada queda tapado por la interfaz de Instagram (abajo y a la derecha).
5. Si algo falla, corregirlo en su paso: el texto en el guion, el dibujo en `ilustraciones.py`, el ritmo en la voz. Después volver a renderizar.
6. Actualizar el estado del guion a **Para revisión final**. Después de la revisión humana pasa a **Listo para publicar**, y se anota en el registro.

## Entrega: textos para publicar

Decisión del 30/12/2026: **cada vez que se genera un reel** (también al volver a renderizarlo), la respuesta que lo entrega incluye los textos listos para copiar, cada uno en su propio bloque de código. Guardarlos además en el guion, en la sección "Textos para publicar".

| Bloque | Qué lleva |
|---|---|
| YouTube · Título | Hasta 100 caracteres, con la palabra fuerte y `#Shorts` |
| YouTube · Descripción | El caption del guion, el link del artículo y de 3 a 5 hashtags |
| YouTube · Etiquetas | Separadas por comas, hasta 500 caracteres en total |
| TikTok · Descripción | TikTok no tiene título aparte: gancho en la primera línea, caption breve y de 3 a 5 hashtags. "Link en la bio" |

Se aplican las mismas reglas de voz y marca que al guion. Dónde va el link en cada red: ver `estetica-visual.md` de la skill del guion.

## Estructura del reel

| Parte | Duración | Qué es |
|---|---|---|
| Escenas (arranca directo) | según la voz | Fondo blanco, dibujo y subtítulo |
| Pantalla del artículo | unos 7 s | Escena `"tipo": "cierre"`, con voz: artículo, "Link en la bio" y "Síguenos en @weholos" (sin botones) |
| Portada (cierra el reel) | 3 s | Textura de marca, "Dosis", lema, título y logo. Sin voz, con dos tuc-tuc (`LATIDOS` en la plantilla) |

El total tiene que quedar entre 45 y 60 s. La portada dura `PORTADA_SEG` (`scripts/renderizar.py`); la pantalla final, `CIERRE_SEG` (`voz-reel-dosis/scripts/generar_voz.py`). El diseño está en `references/estetica-visual.md` de la skill del guion y en `assets/plantilla.html`; la textura y el logo, en `assets/marca/`.

El mp4 no lleva enlaces que se puedan tocar. Dónde poner el link en YouTube, TikTok e Instagram: ver `estetica-visual.md`.

## Sonidos sutiles (`scripts/efectos.py`)

Se generan solos, sintetizados (sin licencias): latido en la portada, `pop` → pop, `sube` → soplido, `fade` → roce, palabra subrayada y pantalla final → campanita. Si dos caen a menos de 0,35 s, suena uno (el latido se respeta siempre). `--efectos 0.5` los baja a la mitad y `--efectos 0` deja solo el latido. El volumen de cada uno está en `VOLUMEN`.

## Música

Todos los Dosis llevan la música ambiente de la serie, `assets/musica/dosis-ambiente.mp3` (generada en ElevenLabs Music, elegida el 29/12/2026). El script la agrega solo, siempre 18 dB por debajo de la voz (`--musica-db`; un número más alto la baja más), con entrada y salida suaves: tiene que quedar tenue y la voz, clara. `--musica pista.mp3` usa otra y `--musica no` la quita. Para probar músicas sin volver a renderizar la imagen: `--solo-audio --salida reel-prueba.mp4`, que reutiliza la imagen del `reel.mp4`. Usar solo música con licencia para uso comercial en redes (por ejemplo, la biblioteca de audio de Instagram al publicar, o una pista libre de derechos con licencia guardada en la carpeta de producción).

## Requisitos

Playwright para Python, Google Chrome instalado y ffmpeg en el PATH. Las tipografías Poppins y Caveat están en `assets/fonts/` (licencia OFL).
