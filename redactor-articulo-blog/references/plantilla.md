# Plantilla del artículo

Modelo: https://weholos.com/ikigai/

## Orden fijo

| # | Bloque en la página | Campo del JSON |
|---|---|---|
| 0 | Título de la entrada: "Tema + beneficio" | `titulo` |
| 0b | Imagen destacada (no se ve dentro del texto) | `imagenes.destacada` |
| 1 | H2 "[Tema] ¿Qué es?" y definición | `titulo_que_es`, `que_es` |
| 2 | Imagen explicativa (esquema o diagrama) | `imagenes.explicativa` |
| 3 | Por qué importa | `por_que_importa` |
| 4 | H3 "Orígenes" y un párrafo | `origenes` |
| 4b | Test de autodiagnóstico, solo si lo piden | `test` |
| 5 | H3 "¿Cómo ...?" y 5 o 6 pasos numerados | `titulo_como`, `pasos` |
| 6 | H3 "Resultados Esperados & Beneficios" y 5 a 7 ítems | `beneficios` |
| 7 | Imagen inspiracional con epígrafe | `imagenes.inspiracional`, `tema` |
| 8 | Cierre con invitación a actuar, sin título | `cierre` |
| 9 | H3 "Fuentes" | `fuentes` |

El script agrega los títulos fijos, el epígrafe y el formato (centrado, letra mediana y fina, viñetas y negritas).

## Extensión de cada texto

| Texto | Palabras |
|---|---|
| `que_es`, `por_que_importa`, `origenes`, `cierre` | 50 a 80 cada uno |
| Cada paso | 30 a 50 |
| Cada beneficio | 20 a 30 |
| Total | 550 a 900 |

## JSON de ejemplo (recortado)

```json
{
  "titulo": "Descubre Tu Propio Ikigai: Vida Plena y Significativa",
  "slug": "ikigai",
  "tema": "tu Ikigai",
  "categorias": ["MENTE", "ESPIRITU"],
  "titulo_que_es": "Ikigai ¿Qué es?",
  "que_es": "El Ikigai es un concepto japonés que se traduce como «razón de ser»...",
  "por_que_importa": "El Ikigai es más que un objetivo...",
  "origenes": "El término «Ikigai» proviene de la cultura japonesa...",
  "titulo_como": "¿Cómo crear tu propio Ikigai?",
  "pasos": [{"nombre": "Reflexiona sobre tus pasiones", "texto": "Tómate el tiempo para..."}],
  "beneficios": [{"nombre": "Claridad y propósito", "texto": "Obtendrás una dirección..."}],
  "cierre": "Descubrir tu Ikigai es un viaje... Comienza hoy.",
  "imagenes": {
    "destacada":     {"que_mostrar": "...", "alt": "..."},
    "explicativa":   {"que_mostrar": "Diagrama de cuatro círculos...", "alt": "...", "archivo": "explicativa.jpg"},
    "inspiracional": {"que_mostrar": "Persona meditando al aire libre...", "alt": "..."}
  },
  "fuentes": [{"titulo": "Autor o sitio: título", "url": "https://..."}]
}
```

`archivo` (nombre de la foto puesta en la carpeta del artículo) es opcional y solo se usa en la vista previa. `url` (la imagen ya subida a WordPress) es opcional y va al bloque final.
