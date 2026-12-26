---
name: "editor-reel-dosis"
description: "Arma el video final de un reel de la serie Dosis (1080x1920, 30 fps): fondos de marca, ilustraciones animadas, texto que aparece palabra por palabra sincronizado con la voz, @weholos y tarjeta final. Usar cuando un Dosis ya tiene ilustraciones y voz, o para corregir el montaje de un Dosis."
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
3. Renderizar:
   `python editor-reel-dosis/scripts/renderizar.py <carpeta_produccion> [--musica pista.mp3]`
   Tarda alrededor de un minuto: usa 3 Chromes en paralelo (`--procesos`). Cerrar antes el `reel.mp4` anterior en el reproductor.
4. **Revisar** `previa.jpg` y mirar `reel.mp4` entero con sonido, en el reproductor de Windows (el de VS Code no reproduce el audio AAC y parece mudo):
   - el gancho se lee completo en el primer cuadro;
   - la URL de la pantalla del artículo es la correcta y abre;
   - los sonidos acompañan sin distraer;
   - el texto aparece con la voz, sin adelantarse ni atrasarse;
   - los dibujos aparecen cuando se nombran;
   - nada queda tapado por la interfaz de Instagram (abajo y a la derecha);
   - la tarjeta final se lee.
5. Si algo falla, corregirlo en su paso: el texto en el guion, el dibujo en `ilustraciones.py`, el ritmo en la voz. Después volver a renderizar.
6. Actualizar el estado del guion a **Para revisión final**. Después de la revisión humana pasa a **Listo para publicar**, y se anota en el registro.

## Estructura del reel

| Parte | Duración | Qué es |
|---|---|---|
| Gancho relámpago | 2 s | La frase del cuadro 1, gigante y completa desde el segundo 0, sin voz, con dos golpes (0 s y 0,7 s) |
| Escenas | según la voz | Empiezan con la misma frase, ahora con dibujo y voz |
| Pantalla del artículo | unos 4 s | Escena `"tipo": "cierre"`: título del artículo y su URL |
| Tarjeta final | 2 s | "Dosis", "una idea a la vez" y @weholos |

El total tiene que quedar entre 45 y 60 s. Las duraciones fijas están en `scripts/renderizar.py` (`PORTADA_SEG`, `TARJETA_SEG`) y el segundo golpe en la plantilla (`GOLPE`).

## Qué hace la plantilla (`assets/plantilla.html`)

- **Fondo y colores:** solo blanco o aguamarina, según cada escena (`estetica-visual.md`).
- **@weholos** arriba a la derecha en todos los cuadros.
- **Ilustración** en la mitad superior. Los elementos marcados con `aparece(...)` entran cuando se dice su palabra, y el trazo "respira" (cambia levemente unas 8 veces por segundo, como un dibujo animado a mano).
- **Subtítulos** iguales a la voz: cada palabra aparece en el momento exacto en que se pronuncia (60 ms antes, para que se perciba simultánea). La palabra clave va más grande y en violeta; con "subrayado a mano" lleva un trazo debajo.
- **Tarjeta final** de 2 s: fondo aguamarina, "Dosis", "una idea a la vez" y @weholos.

## Sonidos sutiles (`scripts/efectos.py`)

Se generan solos, sintetizados (sin licencias), a partir de lo que aparece en pantalla: `pop` → pop, `sube` → soplido, `fade` → roce, palabra subrayada y URL → campanita. Si dos caen a menos de 0,35 s, suena uno. Van muy por debajo de la voz. `--efectos 0.5` los baja a la mitad y `--efectos 0` los quita (los golpes del gancho quedan). El volumen de cada uno está en `VOLUMEN`.

## Música

Por defecto sale sin música. Con `--musica`, la pista se mezcla al 12 % por debajo de la voz. Usar solo música con licencia para uso comercial en redes (por ejemplo, la biblioteca de audio de Instagram al publicar, o una pista libre de derechos con licencia guardada en la carpeta de producción).

## Requisitos

Playwright para Python, Google Chrome instalado y ffmpeg en el PATH. Las tipografías Poppins y Caveat están en `assets/fonts/` (licencia OFL).
