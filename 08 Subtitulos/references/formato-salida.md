# Formato del listado de reels

Archivo: `listado-reels-<tema>.md` en la carpeta de subtítulos.

## Encabezado

    # Listado de reels · <tema> (podcast)

    Fuente: <carpeta de subtítulos>. Tiempos exactos del `.srt`: inicio y fin de cada bloque. Duración de cada reel entre 1:00 y 1:30.

## Por cada reel

    ## Reel N · <tema descriptivo> (<invitado 1>, <invitado 2>)

    _Gancho: <qué engancha>. Invitados: <nombres>. Fundidos: <dónde>. Riesgos: <si hay>. Permisos: <publicable | pendiente: quién>._

    | # | Episodio | Inicio | Fin | Seg | Diálogo |
    |---|---|---|---|---|---|
    | 1 | 01-Nombre | 00:02:57,610 | 00:03:04,684 | 7.1 | texto exacto del .srt |

    **Duración total aprox.: N s**

Notas:
- `Episodio` es el nombre del archivo sin `.srt`, para que el verificador lo encuentre.
- `Inicio` y `Fin` son el primer bloque y el último bloque del fragmento.
- `Diálogo` se copia tal cual, uniendo los bloques con un espacio.

## Cierre

    ## Excluido a propósito
    - <tema o cita>: <razón>

    ## Pendiente antes de publicar
    - <tarea>
