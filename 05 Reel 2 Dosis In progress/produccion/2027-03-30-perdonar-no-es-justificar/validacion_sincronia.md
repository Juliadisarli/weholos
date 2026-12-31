# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 53.2 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 124 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 122/124 (98%) |
| Desfase promedio | 85 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 260 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Envíale, Weholos

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 3: 'Alguien' · subtítulo 5.84 s · Whisper 5.58 s · el sonido empieza a 5.89 s → subtítulo correcto.
- Escena 7: 'eres' · subtítulo 19.20 s · Whisper 18.84 s · el sonido empieza a 19.23 s → subtítulo correcto.
- Escena 11: 'Hoy' · subtítulo 28.64 s · Whisper 27.66 s · el sonido empieza a 28.67 s → subtítulo correcto.
- Escena 12: 'Después,' · subtítulo 31.92 s · Whisper 32.36 s · el sonido empieza a 31.93 s → subtítulo correcto.
- Escena 13: 'no' · subtítulo 35.44 s · Whisper 35.18 s · el sonido empieza a 35.39 s → subtítulo correcto.
- Escena 13: 'sí.' · subtítulo 37.68 s · Whisper 37.30 s · el sonido empieza a 37.60 s → subtítulo correcto.

## Errores

- Escena 14: 'esto.' aparece a 42.00 s pero se oye a 41.74 s (desfase 0.26 s).

## Segunda escucha
Whisper "medium" (31/12/2026): "esto" 120 ms, dentro de la tolerancia de 250 ms. El resultado automático de arriba no se modificó.
