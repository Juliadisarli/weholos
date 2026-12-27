# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · LH9vZGFwmJzGyYZz5DOc · 47.9 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 127 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 126/127 (99%) |
| Desfase promedio | 80 ms |
| Desfase p95 | 171 ms |
| Desfase máximo | 240 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 1: 'no' · subtítulo 0.85 s · Whisper 0.58 s · el sonido empieza a 0.81 s → subtítulo correcto.
- Escena 10: 'escribe' · subtítulo 27.96 s · Whisper 27.64 s · el sonido empieza a 27.97 s → subtítulo correcto.
- Escena 12: 'y' · subtítulo 33.95 s · Whisper 33.66 s · el sonido empieza a 33.99 s → subtítulo correcto.
- Escena 17: 'con' · subtítulo 45.43 s · Whisper 45.08 s · el sonido empieza a 45.46 s → subtítulo correcto.
