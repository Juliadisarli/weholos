# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 49.9 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 118 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 116/118 (98%) |
| Desfase promedio | 84 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 320 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Envíale, Weholos

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 7: 'Y' · subtítulo 16.32 s · Whisper 15.76 s · el sonido empieza a 16.34 s → subtítulo correcto.
- Escena 9: 'un' · subtítulo 24.24 s · Whisper 23.98 s · el sonido empieza a 24.22 s → subtítulo correcto.
- Escena 11: 'Una' · subtítulo 28.40 s · Whisper 28.04 s · el sonido empieza a 28.42 s → subtítulo correcto.
- Escena 12: 'repítelo.' · subtítulo 31.36 s · Whisper 31.04 s · el sonido empieza a 31.33 s → subtítulo correcto.
- Escena 14: 'todo' · subtítulo 37.88 s · Whisper 37.62 s · el sonido empieza a 37.79 s → subtítulo correcto.

## Errores

- Escena 6: 'ya' aparece a 14.96 s pero se oye a 14.64 s (desfase 0.32 s).
- Escena 13: 'no' aparece a 35.12 s pero se oye a 34.73 s (desfase 0.39 s).
- Escena 14: 'esto.' aparece a 39.64 s pero se oye a 39.38 s (desfase 0.26 s).

## Segunda escucha
Whisper "medium" (31/12/2026): "ya" 0 ms, "no" 80 ms y "esto" 120 ms, todas dentro de la tolerancia de 250 ms. El resultado automático de arriba no se modificó.
