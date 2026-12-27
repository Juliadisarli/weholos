---
name: "ilustrador-reel-dosis"
description: "Dibuja las ilustraciones de un reel de la serie Dosis de Weholos como SVG (monigotes con gestos y objetos con trazo de apariencia hecha a mano, negro y violeta sobre blanco), a partir de un guion aprobado. Usar cuando un guion de Dosis está aprobado y hay que pasar a ilustraciones, o para corregir dibujos de un Dosis."
---

# Ilustrador de la serie Dosis

**Paso 2** de la producción de Dosis (ver la tabla de pasos en `guionista-reel-dosis/SKILL.md`). Convierte la columna "Ilustración" del guion aprobado en un SVG por cuadro, con la librería `scripts/dibujo.py`. Los dibujos se escriben como código: el estilo queda igual en todos los reels, se animan y se corrigen editando una línea.

## Entrada y salida

| | Archivo |
|---|---|
| Entra | Guion con estado **Aprobado** en `05 Reel 2 Dosis In progress/guiones/` |
| Carpeta de producción | `05 Reel 2 Dosis In progress/produccion/<AAAA-MM-DD-slug>/` |
| Sale | `escenas.json`, `ilustraciones.py` (el código de los dibujos de ese reel) e `ilustraciones/NN.svg` |

## Flujo

1. **Exportar las escenas** del guion aprobado:
   `python guionista-reel-dosis/scripts/exportar_escenas.py <guion.md> <carpeta_produccion>`
   Si el guion no está aprobado, el script se detiene. `--forzar` solo para pruebas internas, nunca para un reel que se publica.
2. **Leer** `guionista-reel-dosis/references/estetica-visual.md` y el docstring de `scripts/dibujo.py` (qué piezas existen y cómo se usan).
3. **Escribir `ilustraciones.py`** en la carpeta de producción, con una función `eN(fondo)` por escena. Partir del ejemplo aprobado: `05 Reel 2 Dosis In progress/produccion/2026-12-29-procrastinacion-que-es/ilustraciones.py`.
   - La portada y la escena `"tipo": "cierre"` no llevan dibujo: las arma el editor. El ejemplo ya saltea el cierre.
   - Lienzo de 1080 × 1000 con el piso en y=880.
   - Usar `tinta(f)` para el trazo y `acento(f)` para la metáfora.
   - **Gestos:** elegir siempre `pose` y `cara` del monigote; cejas, mejillas, sudor, nubecita y demás salen solos. Para destacar un objeto, `enfasis(x, y, radio, angulos)`, como mucho uno por cuadro.
   - **Construcción progresiva:** envolver con `aparece(svg, palabra=N, efecto=...)` lo que tiene que aparecer cuando la voz dice la palabra N de esa escena (se cuenta desde 0). Efectos: `pop`, `fade`, `sube`. Cada uno trae su sonido sutil (pop, roce, soplido), así que usar `aparece` solo en lo que importa: dos elementos a menos de 0,35 s comparten un solo sonido.
   - La metáfora mantiene tamaño, color y lugar de una escena a otra, salvo cuando el guion pide que cambie.
4. **Si falta una pieza** (un objeto nuevo), agregarla a `dibujo.py` como función reutilizable, con el mismo estilo: trazo de 7 px, puntas redondeadas, colores planos de la paleta. No dibujar objetos sueltos dentro de `ilustraciones.py` si pueden servir para otros reels.
5. **Generar** los SVG: `python <carpeta>/ilustraciones.py`.
6. **Revisar la previa.** Hace falta la voz (paso 3) para los tiempos. Si todavía no está, generarla con `--motor edge` solo para revisar.
   `python editor-reel-dosis/scripts/renderizar.py <carpeta> --previa` crea `previa.jpg` con un cuadro por escena. Mirarla y corregir:
   - nada tapa caras ni texto, y nada se sale del lienzo;
   - la etiqueta o el texto dibujado se lee en la miniatura;
   - la metáfora se reconoce sin audio;
   - hay contraste: nada del color de acento sobre un fondo del mismo color.
7. **Actualizar el estado** del guion a **Ilustrado**.

## Reglas

- Fondo blanco. Trazo negro #000000, metáfora y énfasis en violeta #3421FF, rellenos blancos. Sin aguamarina dentro del dibujo: queda para el subrayado, la portada y el cierre.
- Personajes genéricos (monigotes). No dibujar personas reales reconocibles ni logos de terceros.
- Estilo propio: se toma el lenguaje de los referentes, no se copian sus dibujos.
- Sin texto largo dentro del dibujo: como máximo 3 palabras escritas a mano (Caveat). El texto principal lo pone el editor.
