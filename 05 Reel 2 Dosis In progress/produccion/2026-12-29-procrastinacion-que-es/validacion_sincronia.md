# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · LH9vZGFwmJzGyYZz5DOc · 52.1 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 125 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 122/125 (98%) |
| Desfase promedio | 83 ms |
| Desfase p95 | 185 ms |
| Desfase máximo | 242 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

cinco, cinco, Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 12: 'tienta' · subtítulo 19.39 s · Whisper 19.12 s · el sonido empieza a 19.41 s → subtítulo correcto.
- Escena 17: 'Prueba' · subtítulo 29.25 s · Whisper 28.82 s · el sonido empieza a 29.30 s → subtítulo correcto.
- Escena 18: 'y' · subtítulo 33.18 s · Whisper 32.82 s · el sonido empieza a 33.23 s → subtítulo correcto.
- Escena 23: 'con' · subtítulo 49.66 s · Whisper 49.30 s · el sonido empieza a 49.68 s → subtítulo correcto.
