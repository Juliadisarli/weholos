# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 51.3 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 124 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 122/124 (98%) |
| Desfase promedio | 71 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 240 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

quince, Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 2: 'Es' · subtítulo 2.48 s · Whisper 2.22 s · el sonido empieza a 2.51 s → subtítulo correcto.
- Escena 6: 'Y' · subtítulo 12.88 s · Whisper 12.30 s · el sonido empieza a 12.91 s → subtítulo correcto.
- Escena 6: '¿cómo' · subtítulo 14.72 s · Whisper 14.22 s · el sonido empieza a 14.76 s → subtítulo correcto.
- Escena 7: 'Y' · subtítulo 16.12 s · Whisper 15.62 s · el sonido empieza a 16.14 s → subtítulo correcto.
- Escena 9: 'Y' · subtítulo 22.00 s · Whisper 21.66 s · el sonido empieza a 22.03 s → subtítulo correcto.
- Escena 12: 'Regálale' · subtítulo 29.36 s · Whisper 28.64 s · el sonido empieza a 29.33 s → subtítulo correcto.
- Escena 18: 'con' · subtítulo 48.80 s · Whisper 48.34 s · el sonido empieza a 48.76 s → subtítulo correcto.
