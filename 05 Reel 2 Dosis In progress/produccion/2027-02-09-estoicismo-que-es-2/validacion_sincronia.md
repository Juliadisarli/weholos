# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 54.3 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 127 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 126/127 (99%) |
| Desfase promedio | 77 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 280 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 8: 'respuesta,' · subtítulo 22.32 s · Whisper 22.02 s · el sonido empieza a 22.31 s → subtítulo correcto.
- Escena 16: 'con' · subtítulo 51.84 s · Whisper 51.40 s · el sonido empieza a 51.82 s → subtítulo correcto.

## Errores

- Escena 8: 'no' aparece a 20.40 s pero se oye a 20.12 s (desfase 0.28 s).

## Segunda escucha (30/12/2026)

El control automático (Whisper "small") marcó "no" (escena 8). Con Whisper "medium" queda a 0,16 s, dentro de la tolerancia. El resultado automático de arriba se deja como salió.
