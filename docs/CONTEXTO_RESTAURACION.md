# Contexto para retomar el trabajo tras formatear (2026-12-23)

Si lees esto en una laptop recién formateada: solo necesitas clonar los repos y leer esto.

## Repos (todos en GitHub, usuario leonato312)

| Carpeta local sugerida | Repo | Archivo de contexto |
|---|---|---|
| `Kamen-Rider_Myth_Checklist` | Kamen_Rider_MY-TH_Checklist | `Myth.md` |
| `Project Red_Omegahorn` | Project-Red_Omegahorn_Checklist | `Omegahorn.md` |
| `Project Red_Gavan Infinity` | Project-Red_Gavan-Infinity_Checklist | `Gavan-Infinity.md` |
| `Kamen Rider_Zeztz` | Kamen_Rider_Zeztz_Checklist | `Zeztz.md` |
| `Kamen Rider_Gavv` | Kamen_Rider_Gavv_Checklist | `Gavv.md` |

Cada repo trae su `tools/` (audit, check_urls, plan, build_all) y su `.md` con las reglas y pendientes de esa serie.
En `docs/` de este repo (Myth) están los MAESTRO 1-3 (checklist, investigacion, codificacion), `modelo-datos.md` y `serie.ejemplo.py`.

## Que NO esta en GitHub (hay que respaldarlo aparte)

- `FICHA/` y los originales jpg/png de cada repo: estan en `.gitignore` a proposito.
- `Book1.xlsx` y `Pendiente_de_cotizar.xlsx` (compras personales, Don Godzi / Themo / INAT): privados, no se suben a repos publicos.
- El chat de WhatsApp con Don Godzi Store.
- Los `.webp` si si estan en git; lo perdido seria solo los originales.

## Estado al 2026-12-23

- Myth: 156 productos. Ultimo contenido agregado: DX Rider Eggs Set 03, DX X-Rise Slasher, DX MY-TH Driver & X-Rise Slasher Set, TAF MY-TH Dragon Rising, TAF Valz, Rider Hero Series MY-TH Dragon Rising, DX Rider Eggs Tom and Jerry (fecha fijada por el usuario: 2026-12-12), SO-DO Kei y SO-DO MY-TH Dragon Rising (EGZ2).
- Nombre: se mantiene "X-RISE SLASHER" (Bandai en ingles lo escribe "X RISE THRASHER"; decision del usuario).
- Omegahorn, Gavan Infinity, Zeztz, Gavv: sin cambios en esta ronda (Omegahorn ya cubria todo lo oficial de oct-dic).

## Pendiente (sin foto oficial = no entra)

- DX Rider Eggs Random Box 03 (26-dic, 770 yenes) y GP Rider Eggs 03: esperar fotos oficiales.
- Exclusivas de tienda (RHS heavy-paint, Kamen Rider Store 12/26, HAWKINS Mach Aisle, Shimamura/Happy Bag), Ichiban Kuji MY-TH y Zeztz (11/27): sin foto o sin decidir.
- Omegahorn: Machiboke PROJECT R.E.D. (nov) y HG PROJECT R.E.D. (dic, semana 4): solo hay foto de un revendedor; CG EgolGear 01; precios y fechas de los trajes de Ropa.
- Filtraciones de Crane Joe (nuevo Rival Rider, Zodiac Set 03, Rider Eggs Set 04-08, TAF Rival) NO son oficiales: no agregar hasta que Bandai los publique.

## Metodo (resumen)

1. Calendario oficial: `https://toy.bandai.co.jp/ja/calendar/?cy=AAAA&cm=MM` y fichas `/ja/series/rider/item/01_NNNNN/`. Hobby Search (1999.co.jp) bloquea scripts: abrirlo en el navegador. Candy: `bandaicandy.hateblo.jp`. Gasha: Crane Joe (no oficial) para cruzar.
2. Convencion de carpetas Myth: `<CATEGORIA>/<PROCEDENCIA>/<PRODUCTO>/` con `00` (caja), `NN.webp` a 1600 px y `00-thumb.webp` a 700 px. Nombres de carpeta sin punto final (dan 404 en Pages).
3. Reglas del usuario: sin foto oficial no entra; precios con impuestos; nombres iguales al checklist; Ropa/Extras al final; un producto por diseño/color/talla; Premium Bandai con mes y `dateExact:false`; fecha desconocida `2099-12-31`.
4. Antes de subir: `PYTHONIOENCODING=utf-8 python tools/audit.py`, `tools/check_urls.py`, `tools/audit_maestro.py`, y abrir el sitio con `python -m http.server` para revisar imagenes rotas y consola.
5. No cambiar las claves de localStorage (`myth-catalog-v1`, `omegahorn-catalog-v1`) ni renombrar repos. Push solo cuando el usuario lo pida.
6. Requisitos: Python 3 con Pillow (conversion a webp) y openpyxl (solo para los Excel personales).
