---
name: "voz-reel-dosis"
description: "Genera la voz en off de un reel de la serie Dosis con ElevenLabs (o una voz de prueba gratuita) y los tiempos exactos de cada palabra y escena, a partir de un guion aprobado. Usar cuando un guion de Dosis está aprobado y hay que grabar la voz, o para cambiar la voz o el ritmo de un Dosis."
---

# Voz en off de la serie Dosis

**Paso 3** de la producción de Dosis. Lee `escenas.json` de la carpeta de producción, genera `voz/voz.mp3` y `voz/tiempos.json`, que el editor usa para sincronizar el texto y los dibujos con la voz.

## Flujo

1. Confirmar que existe `<carpeta_produccion>/escenas.json` (lo crea el paso 2 con `exportar_escenas.py`).
2. Generar:
   `python voz-reel-dosis/scripts/generar_voz.py <carpeta_produccion> --motor elevenlabs --voz <VOICE_ID>`
3. **Validar la sincronía** con `python editor-reel-dosis/scripts/validar_sincronia.py <carpeta>`: el subtítulo tiene que coincidir con la voz en texto y en tiempo.
4. **Revisar la duración** que imprime el script: tiene que quedar entre 45 y 60 s.
   - Si se pasa, subir `--velocidad` (de 1.05 a 1.15) o pedir recortes en el guion.
   - Si queda corta, bajarla (0.95).
   - No pasar de 1.2: se pierde la calidez.
5. **Escuchar** `voz/voz.mp3` entero. Revisar:
   - nombres propios y palabras extranjeras ("Piers Steel", "cras");
   - pausas en las comas;
   - que no suene a lectura apurada.

   Si un nombre suena mal, escribirlo como se pronuncia solo en la voz del guion (por ejemplo, "Pirs Stil") y anotarlo en la tabla de pronunciación de abajo.
6. Actualizar el estado del guion a **Con voz** y anotar en el guion el motor, la voz y la velocidad usados.

## Conectar ElevenLabs (una sola vez)

1. Crear la cuenta en elevenlabs.io y generar una API key (Settings → API Keys).
2. Guardarla como variable de entorno de Windows. La key no se pega en el chat ni en el repo:
   `setx ELEVENLABS_API_KEY "la-key"`
   Después cerrar y volver a abrir VS Code.
3. Elegir la voz: mujer, relajada, dicción humana (no locutora de noticias). En la Voice Library, filtrar por español y acento latinoamericano neutro, escuchar 3 o 4 voces con el mismo fragmento del guion, y copiar el **Voice ID** de la elegida. Anotarlo abajo como voz oficial de la serie.

**Plan gratuito:** alcanza para unos 10 minutos de voz por mes, es decir, unos 8 a 10 Dosis con sus pruebas. Ojo: el plan gratuito **no incluye licencia comercial y pide atribución a ElevenLabs**. Para publicar en la cuenta de una marca conviene el plan Starter, que sí la incluye. Revisar las condiciones vigentes antes del primer estreno.

## Voz de prueba sin ElevenLabs

`--motor edge` usa voces neuronales gratuitas de Microsoft. Por defecto, `en-US-AvaMultilingualNeural`: habla español nativo y es la más natural y relajada de las gratuitas (comparada el 26/12/2026 con Emma, Paloma, Salomé y Dalia; Paloma pronunciaba mal "Piers Steel"). Usar velocidad 0.95. Sirve para revisar ritmo y tiempos antes de gastar créditos. No usarla para publicar: depende de un servicio no oficial.

## Voz oficial de la serie

| Dato | Valor |
|---|---|
| Motor | ElevenLabs · eleven_multilingual_v2 |
| Voice ID | _pendiente: elegirla al conectar ElevenLabs_ |
| Velocidad habitual | _pendiente_ |

## Pronunciación

| Palabra | Cómo escribirla en la voz |
|---|---|
| _(se completa a medida que aparezcan)_ | |
