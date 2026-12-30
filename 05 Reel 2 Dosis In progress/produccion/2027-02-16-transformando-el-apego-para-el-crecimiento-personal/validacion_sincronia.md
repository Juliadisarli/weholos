# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 49.1 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 112 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 111/112 (99%) |
| Desfase promedio | 78 ms |
| Desfase p95 | 200 ms |
| Desfase máximo | 300 ms |
| Tolerancia | 250 ms |

**Resultado: CON ERRORES**

Whisper mide con una precisión de ±0,1 s, así que desfases menores a 150 ms son imperceptibles.

## Palabras que Whisper no reconoció igual

Suelen ser nombres propios o palabras extranjeras: escuchar si se entienden.

Weholos.

## Desempates por sonido

Whisper no coincidía, pero la medición del audio confirma el tiempo del subtítulo:

- Escena 15: 'con' · subtítulo 46.64 s · Whisper 46.20 s · el sonido empieza a 46.61 s → subtítulo correcto.

## Errores

- Escena 3: 'mensaje' aparece a 6.60 s pero se oye a 6.34 s (desfase 0.26 s).
- Escena 10: 'una' aparece a 28.32 s pero se oye a 28.06 s (desfase 0.26 s).
- Escena 14: 'fuerte?' aparece a 40.32 s pero se oye a 40.02 s (desfase 0.30 s).
- Escena 15: 'blog' aparece a 44.56 s pero se oye a 44.82 s (desfase 0.26 s).

## Segunda escucha (30/12/2026)

El control automático (Whisper "small") marcó cuatro palabras. Con Whisper "medium" quedan dentro de la tolerancia: "mensaje" a 0,16 s, "una" a 0,02 s, "fuerte" a 0,02 s y "blog" a 0,10 s. El resultado automático de arriba se deja como salió.
