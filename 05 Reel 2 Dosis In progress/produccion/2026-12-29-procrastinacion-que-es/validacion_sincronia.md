# Validación de sincronía voz ↔ subtítulos

Voz: edge · en-US-AvaMultilingualNeural · 58.5 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 140 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 134/140 (96%) |
| Desfase promedio | 44 ms |
| Desfase p95 | 86 ms |
| Desfase máximo | 193 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Piers, Steel,, cras,, Steel,, cinco, cinco

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 11: '¿Por' · subtítulo 28.59 s · Whisper 28.02 s · el sonido empieza a 28.62 s → subtítulo correcto.
- Escena 18: 'hoy.' · subtítulo 52.15 s · Whisper 51.64 s · el sonido empieza a 52.21 s → subtítulo correcto.
- Escena 19: 'empezar' · subtítulo 54.09 s · Whisper 53.62 s · el sonido empieza a 54.16 s → subtítulo correcto.
- Escena 20: '¿Qué' · subtítulo 56.05 s · Whisper 55.38 s · el sonido empieza a 56.08 s → subtítulo correcto.
