---
name: "curador-reels-podcast"
description: "Arma reels de 60 a 90 s combinando fragmentos de subtítulos (.srt) de varios episodios del podcast, con número de reel, título descriptivo, invitados y tiempos exactos. Usar cuando se pidan reels a partir de los subtítulos o de un tema del podcast."
---

# Curador de reels del podcast

Toma los subtítulos de los episodios y arma reels que combinan fragmentos de **al menos dos invitados**. Cada fragmento sale con su minuto exacto para que el editor lo corte.

Escribí en español rioplatense. Nunca inventes diálogo: todo texto sale del `.srt`.

## Datos de entrada

| Dato | Obligatorio | Por defecto |
|---|---|---|
| Carpeta de subtítulos | Sí | archivos `NN-Nombre.srt` |
| Tema | Sí | — |
| Invitados mínimos por reel | No | 2 |
| Duración del reel | No | 60 a 90 s |
| Cantidad de reels | No | 3 |
| Temas excluidos | No | los de `08 Subtitulos/references/temas.md` |
| Consentimiento por invitado | Sí, antes de listar un reel como publicable | ver tabla de permisos abajo |

**Permisos.** Antes de dar un reel por publicable, revisá el registro de permisos. Si falta algún invitado o su estado no es "confirmado", el reel va como "pendiente".

## Datos de salida

Un archivo `listado-reels-<tema>.md` en la carpeta de subtítulos, con la plantilla de `08 Subtitulos/references/formato-salida.md`. Por cada reel:

- Título: `Reel N · <tema descriptivo> (<invitados>)`.
- Nota de edición en cursiva: gancho, invitados, fundidos necesarios y riesgos.
- Tabla: `#`, episodio, inicio, fin, duración del fragmento y diálogo.
- Duración total y cantidad de invitados.
- Estado de permisos.

Al final del archivo: lista de temas excluidos con su razón y pendientes.

## Flujo

1. **Leer** los `.srt` con `scripts/srt_a_tiempos.py <carpeta>` para ver los bloques y sus tiempos.
2. **Buscar** fragmentos con las palabras clave del tema (`08 Subtitulos/references/temas.md`).
3. **Elegir** un gancho, de dos a cinco fragmentos de desarrollo y un cierre. Cada reel tiene al menos dos invitados distintos.
4. **Confirmar el hablante** de cada fragmento. Los `.srt` no traen nombres: si un bloque puede ser de la entrevistadora, va marcado como "verificar hablante" y se decide antes de publicar.
5. **Validar:**
   - duración total entre 60 y 90 s;
   - cada fragmento se entiende solo, o tiene nota de fundido;
   - sin promesas de salud, diagnósticos ni temas excluidos;
   - testimonios sensibles marcados para revisión.
6. **Escribir** el listado con el formato de salida.
7. **Verificar** con `scripts/verificar_listado.py <listado.md> <carpeta>`. Tiene que salir "N/N filas verificadas" y código 0. Si una fila falla, corregirla antes de entregar.

## Registro de permisos

| Invitado | Consentimiento de uso | Colaboración en publicaciones | Estado |
|---|---|---|---|
| Fio Vitelli | Sí | Sí | publicable |
| Federico | Sí | Sí | publicable |
| Ana | Sí | Sí | publicable |
| Marian | Sí | Sí | publicable |
| Ivan | Sí | Sí | publicable |
| Johanna | Sí | Sí | publicable |
| Ain | Sí | Sí | publicable |
| Andres | Sí | Sí | publicable |
| Barbie | Sí | Sí | publicable |
| Cata | Sí | Sí | publicable (testimonio sensible: revisar el encuadre) |
| Luis Acosta | Sí | Sí | publicable |
| Pablo | Sí | Sí | publicable |
| Pata | Sí | Sí | publicable |

Fuente: confirmación de la curadora, con consentimiento de uso y colaboración en las publicaciones. Actualizar la tabla si cambia alguno.

## Reglas

- Citas textuales y atribuidas al invitado. Nada reescrito como si fuera suyo.
- Sin promesas de salud. Los consejos generales van como experiencia del invitado ("según cuenta…").
- Un testimonio personal sensible (trastornos alimentarios, duelo, violencia, salud mental en primera persona) requiere revisión humana y un encuadre que no dé consejos.
- No crear posts ni publicar: la skill solo produce el listado.
