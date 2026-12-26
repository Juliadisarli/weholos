# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 75vOBj0SMxCPWZ2KIcsj · 54.9 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 138 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 135/138 (98%) |
| Desfase promedio | 77 ms |
| Desfase p95 | 179 ms |
| Desfase máximo | 236 ms |
| Tolerancia | 250 ms |

**Resultado: OK**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Steel,, weholos, punto

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 5: 'cras,' · subtítulo 12.11 s · Whisper 11.84 s · el sonido empieza a 12.14 s → subtítulo correcto.
- Escena 5: 'mañana.' · subtítulo 13.80 s · Whisper 13.48 s · el sonido empieza a 13.78 s → subtítulo correcto.
- Escena 8: 'la' · subtítulo 20.38 s · Whisper 20.04 s · el sonido empieza a 20.35 s → subtítulo correcto.
- Escena 10: 'Y' · subtítulo 25.40 s · Whisper 25.04 s · el sonido empieza a 25.41 s → subtítulo correcto.
- Escena 12: 'Una:' · subtítulo 29.14 s · Whisper 28.72 s · el sonido empieza a 29.16 s → subtítulo correcto.
- Escena 21: 'en' · subtítulo 52.69 s · Whisper 52.38 s · el sonido empieza a 52.73 s → subtítulo correcto.
