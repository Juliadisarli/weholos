---
name: "guionista-reel-dosis"
description: "Escribe guiones de la serie Dosis de Weholos (reels semanales de 45 a 60 s, ilustración simple con tipografía cinética y voz en off) a partir de un artículo publicado en el blog, listos para revisión y aprobación humana. Usar cuando se pida un Reel Dosis, un reel basado en un artículo del blog o un guion para la carpeta 05 Reel 2 Dosis."
---

# Guionista de la serie Dosis

Convierte un artículo publicado en https://weholos.com en el guion de un reel de 45 a 60 s, con el estilo de los referentes de `05 Reel 2 Dosis In progress/Referente/` y la estética de Weholos · Tu Mejor Versión. El resultado es un **borrador para revisar a mano**: nunca pasa a producción sin el visto bueno de una persona.

## Dónde encaja

Esta skill es el **paso 1** de la línea de producción de Dosis. Cada paso es una skill aparte y el guion es el documento que pasa de una a otra. El campo **Estado** del guion dice en qué punto está:

| Paso | Skill | Entra con estado | Sale con estado |
|---|---|---|---|
| 1. Guion | `guionista-reel-dosis` (esta) | — | Pendiente de aprobación |
| Revisión humana | — | Pendiente de aprobación | Aprobado / Con cambios |
| 2. Ilustraciones | `ilustrador-reel-dosis` | Aprobado | Ilustrado |
| 3. Voz en off | `voz-reel-dosis` (ElevenLabs) | Aprobado | Con voz |
| 4. Edición | `editor-reel-dosis` | Ilustrado + Con voz | Para revisión final |
| Revisión final | — | Para revisión final | Listo para publicar |

Si el guion vuelve "Con cambios", esta skill lo corrige respetando los comentarios y lo devuelve a "Pendiente de aprobación".

## Antes de escribir, leer

1. `references/formula-dosis.md`: los 3 actos del relato y el ritmo.
2. `references/estetica-visual.md`: el formato aprobado y cómo describir cada cuadro.
3. `claude/reglas-weholos.json`: voz, prohibiciones, series editoriales y método Weholos. Manda sobre cualquier otra indicación de estilo.

## Voz: tuteo neutro latinoamericano

El público principal está en Hispanoamérica (Argentina, México, Colombia, Chile, Perú, Uruguay, Paraguay). El guion se escribe para que suene natural en todos esos países:

- **Tuteo:** tú, tienes, puedes, imagina, prueba. Nunca vos ni vosotros.
- **Plural:** ustedes, nunca vosotros.
- **Palabras neutras:** celular (no móvil), computadora (no ordenador), auto (no coche), plata o dinero (mejor "dinero"), lindo/bonito (mejor "bonito").
- **Sin regionalismos:** nada de "vale", "guay", "che", "boludo", "chido", "bacán", "guita". Tampoco palabras con doble sentido en algún país (por ejemplo, "coger").
- **Sin imperativos que se confundan con voseo:** la voz dice "Lee" como "Leé". Usar otro verbo ("Encuentra", "Descubre").
- **Ritmo:** se lee en voz alta antes de dar el guion por terminado. Si una frase no se puede decir de un solo aliento, se parte.

## Datos de entrada

| Dato | Obligatorio | Por defecto |
|---|---|---|
| Artículo | No | Si no lo dicen, proponer 3 candidatos (ver paso 1) |
| Fecha de estreno | No | El próximo martes libre del registro (sale un Dosis por semana) |
| Duración | No | 45 a 60 s en total (85 a 110 palabras en la tabla; el cierre hablado se suma solo) |
| Serie editorial | No | La que mejor encaje con el artículo |
| Cierre | No | Pregunta directa al espectador, que retoma la metáfora |

## Flujo

1. **Elegir el artículo.**
   - Listar los artículos con `python scripts/blog_articulos.py listar`.
   - Revisar `05 Reel 2 Dosis In progress/guiones/registro.md` para no repetir un artículo ya usado y ver la próxima fecha libre.
   - Si no hay un artículo pedido, proponer 3 con una línea cada uno: gancho posible, metáfora y pilar.
   - Alternar pilares semana a semana (Amor, Salud, Dinero) y no dejar pasar un mes sin Dinero.
2. **Leer el artículo** con `python scripts/blog_articulos.py leer <slug> <archivo.md>`.
3. **Extraer** del artículo:
   - la idea central, en una frase;
   - por qué pasa: una o dos causas respaldadas, con su fuente (para la tabla de fuentes, no para nombrarla en el video);
   - el consejo práctico que se pueda hacer en 1 a 5 minutos.
4. **Verificar las fuentes.** El blog casi no cita fuentes. Por cada afirmación, dato, cita o experto que entre al guion:
   - si el artículo da la fuente, usarla;
   - si no, buscar una fuente confiable (universidad, organismo, libro del autor, RAE) y anotarla;
   - si el artículo dice algo distinto de la fuente original, usar la fuente y anotar la diferencia para corregir el blog;
   - si no aparece una fuente, **sacar el dato** del guion. Nunca inventar cifras, estudios ni citas.
   - Las frases célebres atribuidas (Séneca, Dalai Lama…) van con "se le atribuye" o se descartan si la atribución es dudosa.
5. **Elegir la metáfora central:** un objeto cotidiano que se pueda dibujar con pocos trazos y cambiar de estado.
6. **Escribir el guion** con los 3 actos de la fórmula (**crazy hook**, **sad turn**, **ending that hits**), directo a la idea: sin presentar expertos ni explicar etimologías. Una frase por cuadro, una palabra clave por cuadro, tuteo neutro latinoamericano.
7. **Describir cada cuadro:** subtítulo, ilustración (qué hay, qué gesto hace el monigote y qué cambia respecto del cuadro anterior) y fondo (siempre blanco, ver `estetica-visual.md`).
   - El **subtítulo es exactamente la voz** de ese cuadro, con la palabra clave entre `**`. La palabra clave tiene que estar dicha en la voz (si la voz dice "cinco", la clave es "cinco", no "5"). Esta descripción es la que usa la skill de ilustraciones: tiene que ser concreta.
8. **Validar:**
   - están los **3 actos** en orden y anotados en la tabla "Los 3 actos" del guion, sin cuadros fuera de ellos;
   - después del remate hay una **invitación a compartir** breve, concreta y amorosa (ver `formula-dosis.md`), en la voz y en el caption;
   - el sad turn tiene un momento emocional concreto y el final tiene un remate antes de "Cuéntanos en los comentarios.";
   - la **acción no repite** el tipo de ejercicio de ningún guion anterior (leer los de `guiones/`); si se parece, cambiarla;
   - duración total de 45 a 60 s y de 85 a 110 palabras en la tabla (la voz de cierre suma unas 19);
   - el título (`# Dosis · …`) tiene de 4 a 8 palabras y **termina en la palabra fuerte**: es la portada, que cierra el reel, y esa última palabra va gigante y late;
   - el cuadro 1 dice la misma idea que el título;
   - antes de la pregunta final va un cuadro que pide el comentario ("Cuéntanos en los comentarios."); la invitación a seguir y leer el artículo la agrega la exportación (no escribirla en la tabla);
   - "Artículo fuente" tiene el formato `<título> · <link>` y el link abre: el título sale en la pantalla final;
   - la metáfora aparece al menos 3 veces;
   - nada de lo prohibido en las reglas de marca (promesas de salud, diagnósticos, cifras sin fuente, "cura", "milagro");
   - temas de salud física o alimentación: consejo general, sin indicaciones médicas, con la sugerencia de consultar a un profesional si aplica;
   - ninguna palabra regional de la lista de voz;
   - la pantalla final es fija de la serie: no escribirla en la tabla, la agrega `exportar_escenas.py`.
9. **Guardar** el guion con `references/plantilla-guion.md` en `05 Reel 2 Dosis In progress/guiones/AAAA-MM-DD-<slug>.md` (la fecha es la de estreno), con estado **Pendiente de aprobación** y el checklist de revisión completo al final.
10. **Anotar** el artículo en `guiones/registro.md`: fecha de estreno, slug, título del guion, pilar y estado.
11. **Entregar** un resumen corto: título, metáfora, duración, qué hay que verificar y qué tiene que decidir quien apruebe.

## Reglas

- **Reel desde una frase (31/12/2026, en prueba):** si la persona da una frase en vez de un artículo, no se menciona el blog. En la tabla de datos, en lugar de "Artículo fuente" va `| Cierre | Canal de YouTube de Weholos · <link> |` y la exportación arma la pantalla final del canal.
- Weholos es la protagonista: los expertos citados enriquecen, pero la voz es "en Weholos".
- El artículo es la base: el guion no agrega temas que el artículo no trata. Sí puede sumar un dato externo verificado que refuerce la idea central.
- Temas sensibles del blog (tercer ojo, kundalini, carta astral): sin imponer creencias, contarlo como práctica o tradición ("según la tradición…"), sin prometer efectos.
- Dietas y ayuno: no dar indicaciones; hablar del concepto y recomendar consultar a un profesional.
- Si un artículo no da para un Dosis con sustancia, decirlo en una línea y proponer otro.
- La skill solo escribe el guion. No genera ilustraciones, no graba voz, no edita video y no publica.

## Cómo evoluciona esta skill

Cuando una revisión humana pide un cambio que vale para todos los guiones (no solo para uno), se agrega como regla en este archivo o en `references/`, con la fecha. Las métricas de cada Dosis publicado se anotan en el registro; cada 4 estrenos se revisa qué ganchos y metáforas funcionaron mejor y se ajusta la fórmula.
