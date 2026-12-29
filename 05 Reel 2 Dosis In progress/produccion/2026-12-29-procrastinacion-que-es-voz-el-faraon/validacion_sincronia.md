# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · W1hAcdh0RNsPYUA7fkJh · 53.4 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 125 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 122/125 (98%) |
| Desfase promedio | 87 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 340 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

cinco, cinco, Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 10: 'con' · subtítulo 14.72 s · Whisper 14.42 s · el sonido empieza a 14.67 s → subtítulo correcto.
- Escena 15: 'la' · subtítulo 27.48 s · Whisper 26.96 s · el sonido empieza a 27.47 s → subtítulo correcto.
- Escena 19: 'empezar' · subtítulo 38.68 s · Whisper 38.30 s · el sonido empieza a 38.60 s → subtítulo correcto.
- Escena 19: 'es' · subtítulo 39.36 s · Whisper 39.02 s · el sonido empieza a 39.34 s → subtítulo correcto.
- Escena 23: 'con' · subtítulo 50.88 s · Whisper 50.42 s · el sonido empieza a 50.88 s → subtítulo correcto.

## Errores

- Escena 1: 'no' aparece a 1.36 s pero se oye a 1.02 s (desfase 0.34 s).
- Escena 6: 'como' aparece a 3.88 s pero se oye a 3.62 s (desfase 0.26 s).
- Escena 12: 'tienta' aparece a 21.20 s pero se oye a 20.88 s (desfase 0.32 s).
- Escena 15: 'no' aparece a 28.24 s pero se oye a 27.96 s (desfase 0.28 s).
- Escena 23: 'blog' aparece a 48.72 s pero se oye a 48.18 s (desfase 0.54 s).
