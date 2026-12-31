# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 44.5 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 107 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 106/107 (99%) |
| Desfase promedio | 78 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 300 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Weholos

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 5: 'pasan' · subtítulo 11.12 s · Whisper 10.60 s · el sonido empieza a 11.14 s → subtítulo correcto.
- Escena 11: 'ponle' · subtítulo 26.88 s · Whisper 26.62 s · el sonido empieza a 26.89 s → subtítulo correcto.
- Escena 12: 'El' · subtítulo 28.96 s · Whisper 28.46 s · el sonido empieza a 29.03 s → subtítulo correcto.
- Escena 12: 'cuando' · subtítulo 30.24 s · Whisper 29.92 s · el sonido empieza a 30.25 s → subtítulo correcto.

## Errores

- Escena 10: 'no' aparece a 23.52 s pero se oye a 23.26 s (desfase 0.26 s).
- Escena 10: 'antes.' aparece a 24.24 s pero se oye a 23.94 s (desfase 0.30 s).

## Segunda escucha
Whisper "medium" (31/12/2026): "no" 120 ms y "antes" 180 ms, dentro de la tolerancia de 250 ms (las escenas anteriores a la 16 no cambiaron). El resultado automático de arriba no se modificó.
