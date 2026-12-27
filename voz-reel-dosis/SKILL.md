---
name: "voz-reel-dosis"
description: "Genera la voz en off de un reel de la serie Dosis con ElevenLabs (o una voz de prueba gratuita) y los tiempos exactos de cada palabra y escena, a partir de un guion aprobado. Usar cuando un guion de Dosis está aprobado y hay que grabar la voz, o para cambiar la voz o el ritmo de un Dosis."
---

# Voz en off de la serie Dosis

**Paso 3** de la producción de Dosis. Lee `escenas.json` de la carpeta de producción, genera `voz/voz.mp3` y `voz/tiempos.json`, que el editor usa para sincronizar el texto y los dibujos con la voz.

## Flujo

La voz sigue hasta la pantalla final, que invita a seguir en Weholos (se dice "Wiolos") y a leer el artículo. Si ya hay un `voz.mp3` aprobado, no regenerarlo (cada toma sale distinta).

1. Confirmar que existe `<carpeta_produccion>/escenas.json` (lo crea el paso 2 con `exportar_escenas.py`).
2. Generar:
   `python voz-reel-dosis/scripts/generar_voz.py <carpeta_produccion>`
   Usa por defecto la voz oficial y su velocidad. `--voz` y `--velocidad` solo para probar otra cosa.
3. **Validar la sincronía** con `python editor-reel-dosis/scripts/validar_sincronia.py <carpeta>`: el subtítulo tiene que coincidir con la voz en texto y en tiempo.
4. **Revisar la duración** que imprime el script: tiene que quedar entre 45 y 60 s.
   - Se cuenta el reel completo: voz (con la pantalla del artículo) + 3 s de portada al final (el script ya los suma a `tiempos.json`).
   - **Cada toma sale distinta**, aun con velocidades parecidas: casi el mismo guion dio 57 s a 1.10, 44,8 s a 1.15 y 54,9 s a 1.03. Si sale apurada o larga, primero generar otra toma, guardando antes una copia de la anterior.
   - Si sigue larga, pedir recortes en el guion antes que acelerar. No pasar de 1.1: suena apurada.
   - Cada toma gasta créditos (unos 750 caracteres).
5. **Escuchar** `voz/voz.mp3` entero. Revisar:
   - nombres propios y palabras extranjeras;
   - pausas en las comas;
   - que no suene a lectura apurada.

   Si una palabra suena mal, agregarla al diccionario `PRONUNCIACION` de `generar_voz.py` (cambia lo que se le manda a la voz, no lo que se ve) y anotarla en la tabla de abajo.
6. Actualizar el estado del guion a **Con voz** y anotar en el guion el motor, la voz y la velocidad usados.

## Conectar ElevenLabs (una sola vez)

1. Desde la raíz del repo, correr `npx -y @elevenlabs/cli@latest onboard init` y aprobar el acceso en el navegador, con la misma cuenta donde está guardada la voz oficial.
2. La key queda en el archivo `.env` de la raíz, que git ignora, y el script la lee de ahí. También sirve la variable de entorno `ELEVENLABS_API_KEY`. La key no se pega en el chat ni se sube al repo.

**Plan gratuito:** alcanza para unos 10 minutos de voz por mes, es decir, unos 8 a 10 Dosis con sus pruebas. Ojo: el plan gratuito **no incluye licencia comercial y pide atribución a ElevenLabs**. Para publicar en la cuenta de una marca conviene el plan Starter, que sí la incluye. Revisar las condiciones vigentes antes del primer estreno.

## Voz de prueba sin ElevenLabs

`--motor edge` usa voces neuronales gratuitas de Microsoft. Por defecto, `en-US-AvaMultilingualNeural`: habla español nativo y es la más natural y relajada de las gratuitas (comparada el 26/12/2026 con Emma, Paloma, Salomé y Dalia; Paloma pronunciaba mal "Piers Steel"). Usar velocidad 0.95. Sirve para revisar ritmo y tiempos antes de gastar créditos. No usarla para publicar: depende de un servicio no oficial.

## Voz oficial de la serie

| Dato | Valor |
|---|---|
| Motor | ElevenLabs · eleven_multilingual_v2 |
| Nombre | Dosis Voice (diseñada y elegida el 26/12/2026) |
| Voice ID | `LH9vZGFwmJzGyYZz5DOc` |
| Cómo suena | Mujer hispanoamericana, acento latino neutro, cálida, relajada y cercana |
| Velocidad habitual | 0.93 (unas 120 palabras, con el cierre, dan 51 s de reel) |

Es una voz creada con **Voice Design** (gratis) en la cuenta de ElevenLabs cuya key está en `.env`. La key necesita los permisos **Text to Speech** y, para listar voces, **Voices: Read**. Con la key de otra cuenta da `voice_not_found`. No reemplazar la voz sin preguntar.

La voz anterior, "Dosis - Latina neutra" (`75vOBj0SMxCPWZ2KIcsj`), quedó en otra cuenta. Solo la usa el audio ya guardado del reel del 29/12/2026, que no hay que regenerar.

## Pronunciación

| Palabra | Cómo escribirla en la voz |
|---|---|
| Lee (imperativo) | No usarla: suena "Leé". Cambiar por "Encuentra" |
| Weholos | **Wiolos** (la h es muda). El script lo cambia solo |
