# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 48.0 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 118 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 115/118 (97%) |
| Desfase promedio | 82 ms |
| Desfase p95 | 220 ms |
| Desfase máximo | 320 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

vez, tú., Weholos

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 3: 'y' · subtítulo 6.64 s · Whisper 6.36 s · el sonido empieza a 6.68 s → subtítulo correcto.
- Escena 7: 'y' · subtítulo 17.36 s · Whisper 17.10 s · el sonido empieza a 17.37 s → subtítulo correcto.
- Escena 12: 'guarda' · subtítulo 32.08 s · Whisper 31.60 s · el sonido empieza a 32.06 s → subtítulo correcto.

## Errores

- Escena 1: 'no' aparece a 0.88 s pero se oye a 0.62 s (desfase 0.26 s).
- Escena 6: 'antes.' aparece a 15.76 s pero se oye a 15.44 s (desfase 0.32 s).
- Escena 11: 'vez,' aparece a 27.48 s pero se oye a 27.76 s (desfase 0.28 s).
- Escena 12: 'no' aparece a 30.72 s pero se oye a 30.24 s (desfase 0.48 s).
- Escena 13: 'esto.' aparece a 37.32 s pero se oye a 37.06 s (desfase 0.26 s).

## Segunda escucha
Whisper "medium" (31/12/2026): "no" (cuadro 1) 0 ms, "antes" 200 ms, "vez" 20 ms, "no" (cuadro 12) 100 ms y "esto" 120 ms, todas dentro de la tolerancia de 250 ms. El resultado automático de arriba no se modificó.
