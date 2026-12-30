# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 49.6 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 119 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 117/119 (98%) |
| Desfase promedio | 81 ms |
| Desfase p95 | 180 ms |
| Desfase máximo | 320 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

aguanto, Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 1: 'todas' · subtítulo 1.20 s · Whisper 0.94 s · el sonido empieza a 1.22 s → subtítulo correcto.
- Escena 16: 'con' · subtítulo 47.08 s · Whisper 46.62 s · el sonido empieza a 47.05 s → subtítulo correcto.

## Errores

- Escena 1: 'las' aparece a 1.68 s pero se oye a 1.22 s (desfase 0.46 s).
- Escena 13: 'esto.' aparece a 37.16 s pero se oye a 36.90 s (desfase 0.26 s).
- Escena 16: 'blog' aparece a 44.96 s pero se oye a 44.64 s (desfase 0.32 s).

## Segunda escucha (30/12/2026)

El control automático (Whisper "small") marcó tres palabras. Con Whisper "medium" quedan dentro de la tolerancia: "las" a 0,04 s, "esto" a 0,12 s y "blog" a 0,10 s. El resultado automático de arriba se deja como salió.
