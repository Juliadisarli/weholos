# Validación de sincronía voz ↔ subtítulos

Voz: elevenlabs · 8mBRP99B2Ng2QwsJMFQl · 50.0 s

| Control | Resultado |
|---|---|
| Palabras en subtítulos | 117 |
| Subtítulo = voz del guion | sí |
| Palabras que Whisper reconoce en el audio | 116/117 (99%) |
| Desfase promedio | 80 ms |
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

- Escena 10: 'Es' · subtítulo 27.44 s · Whisper 27.04 s · el sonido empieza a 27.50 s → subtítulo correcto.
- Escena 15: 'con' · subtítulo 47.60 s · Whisper 47.16 s · el sonido empieza a 47.58 s → subtítulo correcto.

## Errores

- Escena 9: 'responsable' aparece a 25.44 s pero se oye a 25.18 s (desfase 0.26 s).
- Escena 11: 'no' aparece a 31.76 s pero se oye a 31.20 s (desfase 0.56 s).

## Segunda escucha (30/12/2026)

El control automático (Whisper "small") marcó dos palabras. Con Whisper "medium" quedan dentro de la tolerancia: "responsable" (escena 9) a 0,14 s y "no" (escena 11) a 0,12 s. El resultado automático de arriba se deja como salió.
