# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · LH9vZGFwmJzGyYZz5DOc · 49.6 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 121 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 120/121 (99%) |
| Desfase promedio | 83 ms |
| Desfase p95 | 199 ms |
| Desfase máximo | 247 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 15: 'con' · subtítulo 47.02 s · Whisper 46.74 s · el sonido empieza a 47.05 s → subtítulo correcto.
