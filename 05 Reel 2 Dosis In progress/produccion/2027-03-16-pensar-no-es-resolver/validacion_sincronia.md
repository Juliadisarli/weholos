# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 49.7 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 117 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 115/117 (98%) |
| Desfase promedio | 85 ms |
| Desfase p95 | 220 ms |
| Desfase máximo | 280 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Nombra, Weholos

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 6: 'y' · subtítulo 12.00 s · Whisper 11.62 s · el sonido empieza a 12.00 s → subtítulo correcto.
- Escena 12: 'elige' · subtítulo 28.64 s · Whisper 28.28 s · el sonido empieza a 28.68 s → subtítulo correcto.

## Errores

- Escena 14: 'esto.' aparece a 38.48 s pero se oye a 38.20 s (desfase 0.28 s).

## Segunda escucha y ajuste
31/12/2026. Whisper "medium": "esto" 140 ms, dentro de la tolerancia. El "A" del cuadro 2 aparecía 0,6 s antes de oírse: se corrigió su tiempo en voz/tiempos.json (1.92 -> 2.50 s). Si se vuelve a grabar la voz, revisar esta validación.
