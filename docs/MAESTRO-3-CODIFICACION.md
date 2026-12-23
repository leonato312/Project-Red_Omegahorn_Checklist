# Maestro 3 · Codificación

Cómo se construye la página y las herramientas. Hermanos:
`MAESTRO-1-CHECKLIST.md` (qué se cataloga) y `MAESTRO-2-INVESTIGACION.md`
(de dónde salen los datos).

---

## 1. Un archivo, sin dependencias

`index.html` es HTML5 + CSS3 + JavaScript sin frameworks, sin build y sin
dependencias. Se abre con doble clic y funciona igual en local que publicado.

**Por qué así:** la checklist necesita saber qué piezas trae cada producto. Si las
tarjetas fueran HTML a mano esa relación viviría en la cabeza de quien las escribió
y se rompería a la tercera wave. Declarada como dato, marcar un producto actualiza
la checklist sola y **no puede desincronizarse**.

**El coste, que hay que asumir a conciencia:** un error de sintaxis deja la página
en blanco, porque todo se genera en tiempo de ejecución. De ahí que el repositorio
sea Git **desde antes de escribir la primera entrada**.

---

## 2. Modelo de datos

### 2.0 Los nombres son contrato, no estilo

Las herramientas leen el `index.html` con expresiones regulares, así que **los
identificadores de los tres arrays son parte de la especificación**:

| Identificador | Qué lleva |
|---|---|
| `PIEZAS_CATALOG` | las piezas — lo que se colecciona |
| `PRODUCTS` | los productos — lo que se compra |
| `COMPONENTES` | lo que trae una caja y no es pieza de checklist |

Llamar al catálogo `PIEZAS` en vez de `PIEZAS_CATALOG` no rompe la página —el
navegador ni se entera— pero deja a `audit.py` sin encontrarlo, y entonces
**cada `contains` del repositorio sale como referencia huérfana**: un fallo de
una línea disfrazado de catálogo roto entero. Por eso `audit.py` avisa aparte
cuando no lo encuentra, en lugar de escupir una ALTO por pieza.

**Una relación, no dos.** Un producto declara en `contains` **todas** las piezas
que entrega, sean gimmick, protagonista, dispositivo o arma. La tentación de
sacar las figuras a un campo aparte —`figuras`— aparece en cuanto la serie tiene
riders y gimmick a la vez, y sale cara: son dos índices inversos, dos conjuntos
de «conseguido» y dos reglas de cobertura que acaban sin coincidir. La categoría
ya vive en la pieza; el producto solo dice qué entrega.

**Salvo Gimmicks, que es estricta (Maestro 1 §3.2).** La función que deriva en
qué categorías se dibuja una tarjeta suma las categorías de todo lo que
`contains` declara, y **luego retira `gimmick` si hay alguna otra**: esa
categoría se reserva a lo que entrega *solo* gimmick.

```js
function categoriasDe(p){
  const cats = new Set();
  (p.contains||[]).forEach(pid => cats.add(PIEZAS_BY_ID[pid]?.categoria));
  if(cats.has("gimmick") && cats.size > 1) cats.delete("gimmick");
  return cats;
}
```

**Y por eso "dónde se pinta" y "si se puede marcar" son funciones distintas.**
Si `esInteractivo` mirara `categoriasDe(p)`, un driver que entrega un gimmick
de regalo perdería su selector de estado en cuanto la regla de arriba lo saca
de Gimmicks — y esa pieza dejaría de poder conseguirse nunca. La
interactividad se decide sobre el `contains` crudo, sin el filtro:

```js
const entregaGimmick = p => (p.contains||[]).some(
  pid => PIEZAS_BY_ID[pid]?.categoria === "gimmick");
```

### 2.1 Producto — lo que se compra

```js
{ id:"dx-set-01",            // <procedencia>-<producto>, minúsculas
  title:"DX RIDER SET 01",   // el nombre de la CAJA
  procedencia:"dx",          // clave del registro común
  entrega:"garantizada",     // garantizada (por defecto, incl. display box) |
                              // incierta (tirada suelta genuina) | identificada
  date:"2026-09-05",         // fecha de ENTREGA, no de reserva
  dateExact:true,            // false -> solo se sabe el mes; ancla al día 15
  price:2200,                // o null
  priceRef:false,            // true -> es conversión de divisa; se muestra con ≈
  priceLabel:"Premio",       // opcional: lo que no es un precio
  exclusiva:false,           // canal exclusivo, aparte de la fecha
  alsoIn:["taf"],            // opcional: producto que pertenece a dos categorías
  reemplaza:["dx-driver"],   // opcional: productos que trae dentro
  serieAjena:null,           // "Zeztz" -> se muestra entre paréntesis
  img:"…-thumb.webp",
  gallery:["….webp"],
  contains:["gochizo-8"] }   // piezas que entrega
```

**`date` es la única fuente de verdad temporal** y es la fecha de **entrega**. Un
producto que se entrega en marzo de 2027 no pertenece al periodo en que abrió su
reserva. El mes se deriva al cargar; guardarlos por separado los deja
desincronizarse tarde o temprano.

**`exclusiva` va aparte de la fecha** a propósito: son dos hechos distintos, y
fundirlos obliga a deshacerlo el día que un producto de tienda salga con reserva.

**`priceLabel`** cubre lo que no es un precio. Si `price` es `null`, sustituye al
texto por defecto — un premio de campaña no es un precio pendiente, es que no lo
tendrá nunca. El hueco por defecto es **`N/R`**, no "por confirmar": no se promete
una confirmación que quizá no llegue.

### 2.2 Pieza — lo que se colecciona

```js
{ id:"kuuga-gochizo-kiraclear",
  name:"Kuuga Gochizo (KiraClear)",
  categoria:"gimmick",     // una de las 7
  procedencia:"sg",        // heredada del producto que la trae
  subtipo:"legend",        // A QUIÉN representa
  acabado:"kiraclear",     // CÓMO está acabada
  meaning:"…" }            // opcional: pista en el panel
```

**`subtipo` y `acabado` son campos separados.** Una pieza puede ser las dos cosas y
un solo campo no puede con ambas.

**No existe `variants`.** Cada acabado es su propia entrada. Eso elimina la
normalización `@variante` en las referencias —una de las reglas más propensas a
error del sistema antiguo— y la distinción «misma pieza reeditada vs. pieza
propia».

### 2.3 Registro de procedencias — compartido entre repositorios

```js
PROCEDENCIAS = {
  taf:      { label:"TAF" },
  revolve:  { label:"Revolve Change" },
  terceros: { label:"Terceros" },
  …
}
```

`id` sin espacios (hace de clase CSS), `label` con ellos. El motor no acepta una
procedencia que no esté en el registro.

**El registro es abierto y no fusiona líneas.** Cada línea comercial es su propia
procedencia; no hay mecanismo de alias ni de renombrado. Ante la duda, dos
procedencias — separarlas de más solo cuesta una fila, unirlas de más rompe dos
contadores.

⚠️ **No existe capa de canal, ni en el registro ni en el árbol.** `PROCEDENCIA`
cuelga **directa** de `CATEGORIA` (Nivel 1 → Nivel 2), sin ningún envoltorio
intermedio agrupando varias procedencias. `Terceros` **no** es una capa que
envuelve a Blokees/LDCX: es **una procedencia más**, al mismo nivel que `TAF` o
`DX`; el fabricante concreto es el **Nivel 3 · divisor de texto** dentro de
ella (§4.1). Con eso ya queda separado de las líneas del fabricante sin
necesitar una capa aparte.

---

## 3. Estado y persistencia

**Solo se persiste `{products:{id:estado}, ui:{…}}`.** Las checklists **nunca se
guardan: se derivan en cada render.** Progreso, cobertura, qué pieza falta — todo
es cálculo. Esa es la razón de que no puedan mentir.

Al cargar se **descartan ids que ya no existen**, para que renombrar un producto no
deje basura invisible engordando el guardado.

**Clave propia por serie:** `<serie>-catalog-v1`. Si dos catálogos comparten
dominio y clave, se pisan lo que el visitante tenga marcado.

**Tres estados:** Pendiente / Reservado / Obtenido. Solo *Obtenido* cuenta.
*Reservado* existe porque hace falta ver qué ya se pidió de una wave futura.

---

## 4. Cobertura

**Transitiva.** Un set que trae dentro otro producto lo declara, y las cadenas se
recorren solas: basta declarar lo que se absorbe directamente. Cuando salga un set
nuevo se toca un sitio en vez de editar todo lo que deja obsoleto.

El producto cubierto **no** pasa a Obtenido —no lo tienes, lo tienes *dentro de
otra caja*—: se atenúa y avisa de en qué caja viene.

**Productos puente.** Un producto que pertenece de verdad a dos categorías se
dibuja en ambas siendo **uno solo**, con estado compartido. Sin esto habría que
duplicar la entrada y las copias se desincronizarían.

> ⚠️ **Los productos con `entrega:"incierta"` quedan fuera de la deducción de
> cobertura, en los dos sentidos.** Su contenido son piezas **posibles**, no
> garantizadas. Sin esta salvedad la auditoría da falsos ALTO en cadena.

**La cobertura se lee de `reemplaza`, no de `contains`.** Son dos mecanismos: uno
absorbe **productos**, el otro entrega **piezas**. Un narikiri usa los dos.

---

## 5. El índice inverso — el corazón de la enciclopedia

Se construye al cargar, derivado del catálogo. **No se mantiene a mano.**

```js
const FUENTES = {};              // pieza -> [productos que la traen]
PRODUCTS.forEach(p =>
  p.contains.forEach(ref =>
    (FUENTES[ref] = FUENTES[ref] || []).push(p)));
```

⚠️ **Se muestran TODOS los productos, no el primero.** El sistema antiguo leía
siempre `[0]`, así que una pieza disponible en cuatro productos solo enseñaba uno.
Para una enciclopedia que promete decir *dónde conseguirlo*, eso es la mitad del
trabajo sin hacer.

Cada fila de las categorías 1–5 muestra su(s) origen(es), la fecha y el precio
—`N/R` si no consta—. Disponibilidad y estado de conservación quedan fuera.

---

## 6. Render — dos superficies

**Solo Gimmicks es interactivo.** Las otras seis categorías son catálogo de
consulta: imagen, fecha, precio, sin checkbox y sin estado persistido.

### 6.1 Catálogo central

```
categoría → procedencia [divisor de texto, sin acordeón] → tarjetas
```

- Sin capa de canal: la procedencia cuelga directo de la categoría.
- Orden **nuevo → viejo** por fecha de entrega.
- Ninguna tarjeta lleva checkbox, salvo dentro de **Gimmicks**, donde el producto
  sí se marca (es de ahí de donde sale el estado que alimenta la barra lateral).
- **Terceros** es una procedencia más; el fabricante concreto (Blokees, LDCX…) es
  el divisor de texto dentro.
- **Extras sin barra de progreso** y sin checkbox: pura lista.
- La **caja de nuevos lanzamientos** solo se dibuja si el repositorio está cerrado.

### 6.2 Barra lateral — checklist de Gimmicks

```
subtipo/acabado [acordeón] → procedencia [contador + barra] → piezas
```

**Orden invertido respecto al catálogo central**, a propósito (Maestro 1 §5.1):
aquí la pregunta es *«¿qué Legend me falta?»*, no *«¿qué hay en DX?»*.

- **Cerrada, la sección no esconde su resumen:** nombre, contador y barra quedan
  **fuera** del bloque plegable.
- Una checklist **por combinación subtipo/acabado × procedencia**, con contador
  propio. Sin contador global agregado más allá del total de Gimmicks.
- Cada pieza enlaza a **todos** los productos que la entregan (§5, índice
  inverso), marcados en el catálogo central bajo Gimmicks.

### 6.3 Estrategia de imágenes tras aplanar

Antes, el acordeón de meses mantenía el DOM pequeño y **por eso las portadas no
llevaban carga diferida**: dentro de un bloque cerrado el navegador las da por
fuera de pantalla y no las pide hasta que hay scroll, así que aparecían vacías.

Con las dos superficies el problema se reparte por diseño, no por técnica:

**La barra lateral es texto.** Nombre de la pieza, su origen, fecha, precio.
**Ninguna imagen vive en una fila de checklist**, solo enlaces a las tarjetas del
catálogo central. Con eso el panel de Gimmicks aguanta cientos de piezas sin
competir por imágenes.

**El catálogo central sí lleva imagen por tarjeta**, porque ahí es donde vive:
por eso su nivel 3 es un divisor de texto y no un acordeón — evita que miles de
tarjetas con foto se carguen todas a la vez, sin depender de esconder la imagen.

Reglas que se conservan:
- **Sin carga diferida en lo que esté dentro de un bloque plegado.**
- Las fotos de galería **sí** se difieren de verdad: se crean sin origen y se
  rellena al abrirlas. La carga diferida a secas hace que el navegador tire de las
  cercanas y el ahorro se evapora.
- **Ninguna miniatura apunta al archivo grande.** Una tira de miniaturas pequeñas
  sirviendo el archivo de 1600 px son megas para pintar cuadraditos.

---

## 7. Paleta por serie

Cada serie lleva su paleta, derivada de su identidad visual.

1. **Los dos tonos fuertes se reservan al gimmick principal.** Si todo grita igual,
   se pierde cuál importa.
2. **El color distingue CATEGORÍA, no procedencia.** Con 7 categorías y hasta
   veinte procedencias colgando directas de cada una hay mucha más superficie
   que colorear que
   antes; colorear procedencias convierte la página en ruido.
3. Un color por categoría, repetido en **todos** los sitios donde esa categoría
   aparece.
4. Debe funcionar en claro y en oscuro.

Se declaran como variables en la raíz del CSS, con una clase por categoría.

---

## 8. Herramientas

### 8.1 El corte: motor contra dato de serie

> **El script es motor y no contiene ni un dato de serie.**

```
tools/      idéntico en todos, clonado de DG, NO se edita en su sitio
serie.py    lo único propio del repositorio
```

`serie.py` concentra: el mapa categoría→carpeta, los productos de imagen suelta, el
nombre y franquicia, la clave de estado, el estado abierto/cerrado y las
procedencias que la serie usa del registro común.

**Si una serie necesita algo que el motor no da, se añade un script propio junto al
clonado — nunca se modifica el clonado.** En cuanto se edita un heredado vuelve la
deriva, y la auditoría lo detecta por hash.

### 8.2 El juego

| Script | Escribe | Qué hace |
|---|---|---|
| `audit.py` | no | cruza el HTML con el disco |
| `audit_maestro.py` | no | orden de la arquitectura + integridad de migración |
| `check_urls.py` | no | pide las rutas al servidor, distinguiendo mayúsculas |
| `plan.py` | no | muestra qué portada y galería saldrían |
| `build_all.py` | **sí** | genera los WebP y repunta las rutas |
| `crop_sheet.py` | **sí** | corta hojas de despiece en paneles por personaje |

**Los de solo lectura se corren siempre antes.** Todos salen con código de error si
hay incidencias ALTO, para poder encadenarlos.

**Dependencia única:** Pillow. Rutas deducidas de la ubicación del script.

### 8.3 Reglas de las herramientas

**`build_all` no borra nunca.** Es decisión deliberada y buena, pero tiene
consecuencia: ⚠️ **cambiar qué archivo es la portada deja derivados huérfanos** —en
un caso real, 105 archivos que se habrían publicado sin que nada los referenciara—.
→ *Después de tocar la portada, borrar los derivados sin origen y volver a
auditar.* Los caza `audit.py` en MEDIO.

**Nunca amplía:** la escala es `min(1, lado/max(w,h))`. Si los originales son de
1500 px, las galerías quedan por debajo de los 1600 nominales. **No es un fallo:
no hay más resolución publicada.**

**Reintentos solo para 5xx.** Un servidor de páginas estáticas devuelve errores
temporales esporádicos con mil peticiones seguidas; darlos por rotos llena el
informe de falsos positivos. **El 404 no se reintenta: ese es real.** El informe
cuenta los reintentos.

⚠️ **Todo generador que filtre por una lista blanca necesita una aserción que
compruebe que no se ha dejado nada fuera.** En un caso real, 84 piezas no llegaron
al HTML porque no estaban en la tabla de grupos declarados, mientras los productos
sí las referenciaban. **Debe reventar antes de escribir.**

### 8.4 Derivados

| Archivo | Lado máx. | Calidad | Para qué |
|---|---|---|---|
| `<nombre>.webp` | 1600 px | 80 | galería |
| `<nombre>-thumb.webp` | 700 px | 82 | portada |

**Numeración: `00` es la caja, las fotos del producto van desde `01`.** Con eso el
orden del archivo es el orden de la galería y **la portada es el número más bajo**
— sin nombre especial que reconocer ni mayúsculas que comparar.

El `00` puede no existir y no es un fallo: la auditoría cuenta huecos **desde el
01**. La excepción (`serie.py → PORTADA_01`) hace que la portada salte el `00` en
cajas sorpresa, shokugan de despiece y model kits de varias piezas.

Los originales no se tocan ni se suben. **Git no es su copia de seguridad:** están
ignorados a propósito y viven en el repositorio espejo `*_ORIGINALES`.

---

## 9. Flujo de construcción

El catálogo **no se escribe a mano: se genera.**

```
investigar → generar los arrays del catálogo → inyectar en index.html
```

La inyección sustituye el array entero y es **idempotente**: se puede correr las
veces que haga falta.

> **Solo se inyectan los arrays de datos.** Mantener también la configuración desde
> el generador obliga a llevar dos copias del mismo texto, y eso ya se
> desincronizó una vez.

---

## 10. Publicación

```
se sube          index.html + los .webp + tools/
se queda local   originales + xlsx  → repositorio espejo
```

El `.gitignore` filtra por patrón, así vale para lo que se añada meses después.

**Cosas que se parecen a un fallo y no lo son:**
- Tras un push que renombra rutas, el sitio tarda uno o dos minutos en
  reconstruirse: **un 404 justo después de subir no es un fallo**.
- Un repositorio recién creado **no sirve nada** hasta activar las páginas a mano.
  Da **404 con el push correcto**, que se parece demasiado a un fallo de rutas. Se
  distingue en un segundo pidiendo la URL de otra serie: si esa responde y esta no,
  es el ajuste.
- La rama por defecto local puede no ser la que sirve el hosting. Renombrarla
  **antes del primer push** o la URL no encajará con el patrón de las demás.

⚠️ **Renombrar un repositorio rompe la web publicada.** La redirección automática
existe para la URL del repositorio, **no para la del sitio**: la dirección vieja
pasa a dar 404. Si se ha compartido, no se renombra.

**Y esto manda sobre la convención de nombres.** Al migrar una serie anterior a
estos documentos, el nombre canónico `Franquicia_Serie_Checklist` y la clave
`serie-catalog-v1` son **el objetivo para lo que nace, no una corrección
retroactiva**. Un repositorio ya publicado conserva el nombre que tenga: la
convención no vale una URL rota.

Con `CLAVE_ESTADO` es peor todavía, porque el daño es invisible. Cambiarla no da
404: la página carga perfecta y **el visitante se encuentra la checklist en
blanco**, con todo lo que llevaba marcado aún en su navegador bajo la clave vieja
y sin forma de recuperarlo. Una clave publicada **no se toca nunca**, ni siquiera
para hacerla encajar con el patrón.

Cuando una serie migrada se aparte del nombre canónico, se anota la excepción en
su `serie.py`, junto al valor y con el motivo. El caso real: **Myth** se quedó con
`Kamen_Rider_MY-TH_Checklist` y `krmyth-catalog-v1`.

---

## 11. Cómo verificar de verdad

Correr `audit.py`, `audit_maestro.py` y `check_urls.py`, y después **ejecutar la
lógica, no leerla**: marcar una caja en el navegador, recargar y comprobar que la
checklist siga diciendo lo mismo. Los fallos de esta clase no se ven leyendo.

- **Las transiciones CSS no avanzan en una pestaña en segundo plano.** Si un
  acordeón parece no abrirse, descarta eso antes de buscar el fallo en tu CSS.
- **El almacenamiento local está deshabilitado en vistas previas embebidas.** La
  persistencia hay que probarla en el archivo o en el sitio publicado.
- **Medir, no contar filas.** Que un elemento de la cabecera se caiga de línea se ve
  **comparando posiciones verticales**, no contando cuántas filas parece haber. Y
  cualquier límite escrito en un documento describe los rótulos de *una* serie:
  mídelo con los tuyos.

---

## 12. Trampas que costaron horas

1. **Mayúsculas en las rutas.** El sistema local resuelve sin distinguirlas y el
   servidor no: una mayúscula mal puesta funciona en tu equipo y da 404 publicada.
   Es el fallo más traicionero, y para eso existe `check_urls.py`.
2. ⚠️ **Ningún nombre de carpeta termina en punto.** El sistema local se lo come en
   silencio; la ruta resuelve en local y da 404 publicada.
3. **Nada de servir imágenes desde un disco en la nube.** Límites de peticiones, y
   funcionan solo para quien tiene sesión. Van junto al HTML, con **rutas
   relativas**.
4. **Una auditoría con falsos positivos es peor que ninguna.** Una versión contaba
   los derivados como fotos y avisaba de huecos inexistentes: 74 avisos de los que
   70 eran ruido, y así no la lee nadie. **Cuando la auditoría avisa, la primera
   pregunta es si el aviso es cierto.**
5. **Deducir a ojo qué set absorbe a cuál falla.** Falló dos veces seguidas. Por eso
   la auditoría **deduce** la cobertura comparando contenidos y avisa en los dos
   sentidos.
6. **Reemplazos masivos sin comprobar los bordes.** Verificar siempre el resultado,
   no la intención.
7. **Un `.md` que aparece en el proyecto es contexto, no un encargo.** Leer,
   confirmar en corto, esperar.
8. **Antes de declarar que algo sobra, buscar si el sistema ya resolvió ese caso.**
   Se marcó como error una carpeta duplicada que era un producto puente legítimo.
9. **Una categoría que no entiendo no es una categoría equivocada.** La
   categorización del usuario manda sobre lo que parezca en la foto.
