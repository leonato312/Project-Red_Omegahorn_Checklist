# Maestro 1 · Checklist y arquitectura

Documento base de **DG**. Define **qué se cataloga y cómo se ordena**, para
cualquier marca y cualquier temporada.

Sus hermanos: `MAESTRO-2-INVESTIGACION.md` (de dónde salen los datos) y
`MAESTRO-3-CODIFICACION.md` (cómo se construye).

---

## 0. Cómo se usa

**Este documento no se copia a los repositorios.** Cada serie lo hereda y escribe
**solo su propio `.md`**, que recoge **únicamente lo que queda fuera del alcance
de los maestros**.

> **Regla que lo mantiene sano:** si algo del `.md` de una serie vale también para
> otra, está en el sitio equivocado — **sube al maestro**.

El `.md` de una serie es, en lo esencial, **el cuestionario del §10 respondido**,
más las excepciones reales. Nada más. Montar una serie nueva debe ser rellenar
huecos, no diseñar: **todo lo que haya que volver a decidir por serie es un fallo
de este documento.**

---

## 1. Para qué existe la página

**El propósito es uno solo: saber cuántos gimmicks hay y en qué productos vienen.**
Todo lo demás que la página muestra —protagonistas, dispositivos, mechas, armas—
es **catálogo de consulta**, no un segundo objetivo.

Esto se decidió tres veces, dos de ellas en direcciones opuestas, y vale la
pena dejar escrito el porqué de las tres. (1) Al escalar el sistema de una
serie a cinco, el alcance se fue estirando hasta convertir cada categoría en
su propio sub-sistema con reglas propias, y eso diluyó el proyecto. (2) La
corrección probó ir al otro extremo: un solo motor (`PIEZAS_CATALOG` +
`piezaEstado`) sirviendo por igual a las 7 categorías, todas marcables. (3) Se
probó en un repositorio real y se revirtió: nadie va a "completar su colección
de Drivers" como objetivo — es un dato de consulta, no un coleccionable — y
darle pestaña, contador y fila propia en la barra lateral no añadía valor,
solo **volvía engorrosos el panel y el catálogo**. El motor unificado del
punto (2) fue la parte que sí valía la pena conservar: no hay que mantener dos
mecanismos de marcado, solo hay que **restringir a qué categoría se le aplica**.

**Dos superficies, con responsabilidades distintas:**

| | **Catálogo central** | **Barra lateral** |
|---|---|---|
| Cubre | las 7 categorías | solo **Gimmicks** |
| Es | referencia histórica | checklist interactiva |
| Muestra | imagen, fecha, precio | progreso y qué falta |
| Se marca | **nada** | los productos que entregan gimmick |
| Responde | *¿cuándo salió, qué costaba?* | *¿qué me falta y dónde lo consigo?* |

**No es una tienda.** No maneja disponibilidad ni estado de conservación. **No
somos un retailer: somos una enciclopedia de productos.** De ahí que se **estime
y no se precise** (§9).

---

## 2. El principio raíz: hay DOS objetos

Todo lo demás se deduce de aquí, y confundirlos es el error más caro del sistema.

| | **PRODUCTO** | **PIEZA** |
|---|---|---|
| Qué es | lo que **compras** | lo que **coleccionas** |
| Ejemplo | una caja, un set, una figura | un gimmick suelto |
| Tiene | fecha, precio, procedencia, foto | nombre, subtipo, acabado |
| Se marca | **sí, pero solo en Gimmicks** | **nunca** — se deriva |

Un producto **entrega** piezas: un set entrega las que declara; una caja completa
entrega todo su contenido; una figura se entrega a sí misma.

**La regla de oro:** solo se persiste el estado de los **productos que entregan
gimmick**. Las piezas se **derivan** en cada render. Por eso no pueden mentir ni
desincronizarse.

> Fuera de Gimmicks, un producto sigue teniendo ficha —imagen, fecha, precio— pero
> **no se marca**. Es dato de consulta, no de colección.
>
> El motor que decide esto (`piezaEstado`, `esInteractivo`) **no distingue
> categorías por dentro** — funcionaría igual si se le pidiera marcar
> Protagonistas. La restricción es una decisión de producto, no una limitación
> técnica: se probó ampliar el marcado a las 7 categorías y se revirtió porque
> no aportaba nada marcar una colección que nadie se propone completar como
> tal, y sí volvía más engorrosos el panel y el catálogo (§1).

### 2.1 Cómo entrega un producto

| `entrega` | Qué es | Ejemplo |
|---|---|---|
| **`garantizada`** | trae **todo** lo que declara | set, y **la caja/display box sellada completa** |
| **`incierta`** | trae una pieza suelta y **no se sabe cuál** | tirada individual de gashapon, blind pack suelto |
| **`identificada`** | trae una sola pieza y **la caja dice cuál** | shokugan de despiece numerado por fuera |

**El caso por defecto cambió.** En Occidente lo que se compra y se cataloga es la
**caja completa sellada** (*display box* / *case*), que **garantiza todos sus
contenidos** — no la tirada individual de una máquina o de un estante. Por eso una
`DX RANDOM BOX` se declara **`garantizada`** salvo que el producto real sea la
tirada suelta.

- **`garantizada`** — la tarjeta dice «incluye: …», borde continuo. Marcar el
  producto da **todas** sus piezas. Participa en la deducción de cobertura con
  normalidad.
- **`incierta`** — queda **reservada al caso genuino**: una pieza suelta comprada
  individualmente sin garantía de cuál toca. ⚠️ **Excluida de la deducción de
  cobertura, en los dos sentidos**: no cubre a otro producto ni la cubre un set
  que traiga todas.
- **`identificada`** — parece azar y no lo es. **Se parte en N productos**, uno
  por pieza, cada uno `garantizada`.

**Nota de nomenclatura:** que un set se llame *«Capsem Set»* no lo convierte en una
categoría llamada así. La categoría sigue siendo `<LÍNEA> SETS` (§5.4); el nombre
del gimmick vive en el título del producto y en las piezas.

### 2.2 Ejemplo trabajado · set, narikiri y display box

```js
// 1 · SET DE LISTADO FIJO
{ id:"dx-eggs-set-01", title:"DX RIDE EGGS SET 01",
  procedencia:"dx", entrega:"garantizada",
  contains:["ride-eggs-1","ride-eggs-2","ride-eggs-3"] }

// 2 · NARIKIRI — set grande que además ABSORBE otros productos
{ id:"dx-narikiri-set", title:"DX NARIKIRI SET",
  procedencia:"dx", entrega:"garantizada",
  contains:["ride-eggs-1","ride-eggs-7"],
  reemplaza:["dx-driver","dx-edge"] }

// 3 · DISPLAY BOX — caja sellada, entrega TODO su contenido
{ id:"dx-random-box-02", title:"DX RANDOM BOX 02",
  procedencia:"dx", entrega:"garantizada",
  contains:["ride-eggs-4","ride-eggs-5","ride-eggs-6",
            "ride-eggs-8","ride-eggs-9"] }
```

Los tres se comportan igual porque los tres garantizan lo que declaran: entran en
la cobertura, la tarjeta dice «incluye», marcar el producto da todo.

**Lo propio del narikiri es `reemplaza`, no `contains`.** Un set deluxe trae
dentro **productos enteros** —el cinturón, el arma— que también se venden sueltos.
Eso no son piezas del gimmick: son otros productos del catálogo.

- Se declara **en el que absorbe**, y la cobertura es **transitiva**: basta
  declarar lo que se absorbe directamente y las cadenas se recorren solas.
- **El producto absorbido NO pasa a Obtenido.** Se atenúa y avisa de en qué caja
  viene.
- **El narikiri no redeclara** lo que ya cubre. Contarlo dos veces sería mentir.

> ⚠️ **«Cubierto» significa dos cosas distintas según dónde se mire:** en la
> tarjeta del producto es *no necesitas comprarlo*; en la checklist es *lo
> tienes*, y se marca en verde. Misma información, dos preguntas.

### 2.3 El caso genuino de `incierta`

Reservado a lo que de verdad no se puede predecir: una máquina de cápsulas donde
se compra **una** tirada, un blind pack vendido suelto sin caja completa.

**Convención de marcado:** el producto se marca como un todo — Pendiente /
Reservado / Obtenido — y al marcarlo se asume que se obtuvo **una** de sus piezas
posibles, sin poder decir cuál. No se implementan checks individuales por pieza
sorpresa: preguntar al usuario cuál le tocó convierte cada caja en un formulario.

---

## 3. Las 7 categorías

Fijas para toda marca. Se **omite entera** la que la serie no tenga.

| # | Categoría | Rótulo por serie | Interactiva |
|---|---|---|---|
| 1 | **Protagonistas** | Riders · Gavans · Hunters | no — catálogo |
| 2 | **Dispositivos** | Drivers · Changer | no — catálogo |
| 3 | **Mechas** | Gavarions · Kakuzyus | no — catálogo |
| 4 | **Armas** | — | no — catálogo |
| 5 | **Gimmicks** | Eggs · Gochizo · Capsem | ✅ **sí — checklist** |
| 6 | **Apariciones** | Collabs | no — catálogo |
| 7 | **Extras** | — | no — catálogo |

**El renombrado es solo rótulo.** En el dato la categoría 3 se llama `mecha`, diga
lo que diga en pantalla.

**Solo Gimmicks se marca.** Las otras seis existen para que la enciclopedia sea
completa —se puede ver qué protagonistas hay, en qué líneas, con su fecha y
precio— pero **no llevan estado ni barra de progreso**. Es la simplificación que
sigue del §1: el proyecto nunca fue un inventario de todo, es un rastreador de
gimmicks con un catálogo alrededor.

**Esto se probó de las dos formas y se decidió con las dos en producción.**
Ampliar el marcado a las 7 categorías es técnicamente barato —el motor
(`PIEZAS_CATALOG` + `piezaEstado`, §2) no distingue categorías por dentro—,
pero el resultado real, con visitantes usándolo, fue una barra lateral con una
pestaña de "Drivers 0/6" que nadie iba a completar como coleccionable, y un
catálogo con selectores de estado en tarjetas que solo se consultan. Añadía
superficie sin añadir una pregunta que alguien fuera a hacerse. **Si el motor
unificado vuelve a tentar la idea de "ya que está, marquemos todo": la
respuesta ya se probó, y fue que no.**

**Categoría 5 vive en las dos superficies.** En el catálogo central aparecen sus
**productos** (sets, cajas, promocionales), con imagen, fecha y precio, **y se
marcan ahí**. En la barra lateral aparecen sus **piezas**, derivadas de esos
productos.

### 3.1 Categoría 7 · Extras

Recoge **todo lo que no pertenece a las otras seis**. No es papelera: hay producto
que se vende bien —los peluches— y para el que no existe lista enumerable, ni del
propio fabricante.

**El criterio de reparto es «¿se puede saber cuántos hay?», no «qué representa».**

| Producto | Va a | Por qué |
|---|---|---|
| Model kit de tercero de un protagonista | 1 · Protagonistas | línea numerada, enumerable |
| **Peluche de un protagonista** | **7 · Extras** | no hay lista cerrada |
| Llavero, papelería, badges | 7 · Extras | ídem |

---

### 3.2 Gimmicks es la categoría estricta: solo lo que entrega EXCLUSIVAMENTE gimmick

Las demás categorías se derivan de `contains` sin más: un producto entrega
piezas de dos categorías, su tarjeta aparece en las dos (§4). **Gimmicks es la
única excepción a esa regla.**

> **La categoría 5 se reserva a sets, cajas o promocionales cuyo contenido sea
> exclusivamente gimmick.** Un producto que además entrega un dispositivo, un
> arma o una figura **no se duplica en Gimmicks** — vive solo en su categoría
> propia, porque esa es su identidad real. El gimmick que trae de propina ya
> se ve en su desplegable de contenidos (§4 del catálogo).

| Producto | Entrega | Categoría de su tarjeta |
|---|---|---|
| Set que solo trae piezas de gimmick | gimmick | **5 · Gimmicks** |
| Driver que además trae un gimmick de regalo | dispositivo + gimmick | **2 · Dispositivos**, no en Gimmicks |
| Arma que además trae un gimmick de regalo | arma + gimmick | **4 · Armas**, no en Gimmicks |
| Figura que además trae un gimmick de regalo | protagonista + gimmick | **1 · Protagonistas**, no en Gimmicks |

**La única excepción es un producto declarado por `alsoIn`, no por `contains`
mixto.** Un producto que sea de verdad figura *y* gimmick a la vez —el caso
del Ridewatter Eggs, TAF y gimmick al mismo tiempo— se declara con `contains`
puramente de gimmick y **`alsoIn` apuntando a la otra procedencia**. Como esa
categoría extra no sale de `contains`, la regla de arriba no lo toca: sigue
apareciendo en las dos.

**Por qué existe la regla:** sin ella, cualquier arma o driver que traiga un
gimmick de regalo se duplicaría en Gimmicks, y esa categoría dejaría de ser
"el coleccionable" para ser "todo lo que alguna vez trajo una pieza". El
gimmick sigue siendo perfectamente localizable —la pieza entregada aparece en
la barra lateral con su vía apuntando a la tarjeta real, esté donde esté—;
lo único que cambia es dónde vive la tarjeta.

⚠️ **No afecta a si el producto se puede marcar.** Un driver que ya no
aparece en Gimmicks sigue entregando su pieza y sigue necesitando su selector
de estado — si no, esa pieza nunca podría conseguirse. *Dónde se pinta la
tarjeta* (`categoriasDe`) y *si hay algo que marcar* (`esInteractivo`) son
preguntas distintas (Maestro 3 §2.1): la primera mira `contains`, la segunda
mira si alguna pieza de esa lista es de categoría `gimmick`, sin pasar por
`categoriasDe`. Guardarlas separadas es lo que evita que restringir el
marcado a Gimmicks (§1, §3) rompa el caso del driver con gimmick de regalo.

---

## 4. El catálogo central: tres niveles

```
CATEGORÍA        qué representa           7 valores fijos, sin estado
  └─ PROCEDENCIA   línea comercial directa   registro compartido
       └─ DIVISOR    solo texto, sin acordeón  lo define la serie
```

Sin capa de canal intermedia: la procedencia cuelga directo de la categoría.
`Terceros` es una procedencia más, al mismo nivel que `TAF` o `SHF` — no una capa
que las envuelva. El fabricante concreto (Blokees, LDCX, Keepley) es el **divisor
de texto** dentro de `Terceros`.

```
1 · PROTAGONISTAS
  ▸ TAF            [tarjetas, imagen · fecha · precio]
  ▸ S.H.Figuarts   [tarjetas]
  ▸ SO-DO          [tarjetas, recortadas por personaje — ver §4.4]
  ▸ Terceros
      Blokees   ·  [tarjetas]
      LDCX      ·  [tarjetas]
```

### 4.1 Procedencia — registro abierto

**Cada línea comercial es su propia procedencia.** No se fusionan, no se
normalizan contra una lista «conocida», y **no se intenta emparentar unas con
otras** — el caso que lo prueba es *Revolve Change* en Geats: coproducción
Toei/Bandai, ni rebrand ni variante de TAF, línea propia.

Ante la duda, **dos procedencias**: separar de más cuesta una fila, unir de más
rompe la cuenta de quien colecciona solo una línea.

```js
PROCEDENCIAS = {
  taf:     { label:"TAF" },
  revolve: { label:"Revolve Change" },
  dx:      { label:"DX" },
  …
}
```

`id` sin espacios (hace de clase CSS), `label` con ellos.

### 4.2 Regla de admisión

> Entra toda línea **identificable y enumerable**. El eje **no es el prestigio de
> la marca**: es si se puede saber qué piezas la componen.

Lo que no se puede enumerar no es coleccionable → Extras.

### 4.3 Nomenclatura de las categorías de producto

> **Una categoría se llama `<LÍNEA> <TIPO DE PRODUCTO>`, y el tipo es el mismo en
> todas las series.** El gimmick cambia cada año; el tipo de caja no.

| Se dice | No se dice |
|---|---|
| `SG RANDOM BOX` | `SG CAPSEM`, `SG EGGS`, `SG EGOLGEAR` |
| `GP RANDOM BOX` | `GP CAPSEM` |

Tres razones, y la tercera muerde: **se comparan series**; **el gimmick ya está en
la pieza**; y **el nombre no puede mentir sobre qué tipo de compra es** — `SG
CAPSEM` no dice que su contenido sea garantizado, `SG RANDOM BOX` sí lo sugiere y
es lo que orienta al lector antes de leer el detalle.

**Excepción:** las líneas con nombre propio se lo quedan (`SG SO-DO`,
`SG MINIPLA`, `SG YU-DO`, `SG MODEL KITS`).

### 4.4 Recorte fotográfico obligatorio

**Toda línea de despiece** —SO-DO, YU-DO, MiniPla, model kits de varias piezas
bajo una misma impresión de caja— muestra **un recorte aislado del
personaje o mecha**, nunca la foto de la hoja completa con todos los contenidos
juntos.

Es la separación por personaje ya decidida: si cada personaje es su propia
entrada, cada entrada necesita su propia cara. Se ejecuta con `crop_sheet.py`
(Maestro 3 §8).

### 4.5 Promocionales de Gimmicks: una sola foto

La procedencia `promo` dentro de Gimmicks se restringe a **una única foto de
banner** publicitario por producto — el que anuncia el método de obtención
(revista, campaña, tienda). No lleva galería.

### 4.6 El desplegable «Incluye» es tan estricto como §3.2: solo gimmick

Toda tarjeta con más de una pieza en `contains` puede llevar un desplegable
que dice qué trae. **Solo lista piezas de categoría `gimmick`.**

> **No relista lo que el producto YA ES.** Una figura TAF que trae un gimmick
> de regalo entrega dos cosas en `contains` —el gimmick y la pieza que
> representa a la propia figura—, pero el desplegable existe para avisar «esto
> además te da un gimmick», no para decir que una TAF contiene un rider: eso ya
> lo dice la tarjeta entera. Listar el producto dentro de sí mismo no informa
> de nada y solo infla el contador.

| Producto | `contains` | Desplegable |
|---|---|---|
| Set puro de gimmick | 3 piezas gimmick | «Incluye 3» |
| Figura con gimmick de regalo | 1 gimmick + 1 pieza de la propia figura | «Incluye 1» — solo el gimmick |
| Figura sin gimmick de regalo | 1 pieza de la propia figura | **sin desplegable** |

**`contains` puede llevar piezas de otras categorías por motivos ajenos al
desplegable** —típicamente, un set que absorbe otro producto (`reemplaza`)
declara ahí también la pieza que ese producto entrega, para que la cobertura
se pueda auditar comparando contenidos (Maestro 3 §4). El desplegable las
ignora igual: es el mismo criterio de abajo aplicado a qué se lista, no solo
a dónde se pinta la tarjeta.

Es el mismo criterio que §3.2 aplica a dónde se pinta la tarjeta, aplicado
ahora a qué se lista dentro de ella: **Gimmicks, en cualquiera de sus dos
formas, es la categoría que no se diluye con lo demás.**

---

## 5. La barra lateral: checklist de Gimmicks

Unico panel interactivo del sistema. Todo lo demas es catalogo de consulta.

```
┌ GIMMICKS ──────────────────────────────  128 / 240
│
│ ▾ Legend
│    DX   ▓▓▓▓░░░░  12/20
│    SG   ▓▓░░░░░░   4/15
│ ▾ KiraClear
│    DX   ▓▓▓▓▓▓░░  18/22
│ ▾ Regular
│    DX   ▓▓▓▓▓░░░  40/60
│    SG   ▓▓░░░░░░  10/30
│    GP   ▓░░░░░░░   3/18
```

### 5.1 Agrupación bidimensional — orden invertido respecto al catálogo

**Dentro de la barra lateral**, la pieza se agrupa **primero por subtipo/acabado**
(Regular, Legend, KiraClear, Sound…) y **dentro, por procedencia** (DX, SG, GP,
Promocional).

Es el orden contrario al catalogo central (procedencia → divisor), y es correcto:
son dos preguntas distintas. El catalogo responde *«si¿que hay en TAF?»*; la barra
lateral responde *«que Legend me faltan, sea cual sea su linea?»* — que es
justamente la pregunta que abrio este proyecto.

**No es el error de Zeztz.** Zeztz mezclaba canal de gimmick y linea de figura
**dentro de una sola lista, en un solo sistema**. Aqui son **dos registros
distintos, en dos superficies distintas**: la procedencia de Gimmicks (`DX`, `SG`,
`GP`, `Promocional`) nunca se mezcla con la procedencia de Protagonistas (`TAF`,
`SHF`, `SO-DO`) porque viven en subsistemas separados que no comparten lista.


### 5.2 El gimmick se declara por serie

**No se define por criterio abstracto.** Es información pública y de fácil
acceso; se investiga o se consulta al colaborador.

**Puede haber más de uno, con jerarquía masivo / menor**, cada uno con contador
propio. Y **puede no haber ninguno** — en ese caso la categoría 5 se omite entera,
y con ella la barra lateral.

| Serie | Masivo | Menor |
|---|---|---|
| ejemplo A | cartas | — |
| ejemplo B | Gochizo | Legend |
| ejemplo C | Ride Eggs | Bone Buckles |

**Nomenclatura de los dos huecos, para el maestro y para `serie.py`.** Este
documento y la plantilla de serie **nunca** nombran el gimmick con el sustantivo
de una serie concreta — eso sería colar «Eggs» como si fuera universal, el
mismo error que ya se corrigió en otros sitios de este documento. Los dos
huecos de la jerarquía se llaman siempre, en genérico:

- **Gimmick 1** — el masivo. Siempre existe si la categoría 5 existe.
- **Gimmick 2** — el menor. Opcional; no todas las series lo tienen.

`serie.py` traduce esos dos huecos genéricos a los nombres reales de la serie,
igual que `ROTULOS` traduce las 7 categorías:

```python
GIMMICKS = {
    'gimmick1': 'Eggs',      # masivo — Ride/Seed Eggs, DX y SG
    'gimmick2': 'Buckles',   # menor  — Bone Buckles
}
```

Para Myth: **Gimmick 1 = Eggs, Gimmick 2 = Buckles.** Una serie sin menor
declara solo `gimmick1`.

**El título de la categoría 5 en el catálogo central se compone de los dos.**
No es el nombre del masivo con el menor escondido dentro: es *Eggs & Buckles*,
porque la sección entera es de las dos colecciones, no solo de la principal.

```js
const ROTULOS = {
  …
  gimmick: GIMMICKS.gimmick2
    ? `${GIMMICKS.gimmick1} & ${GIMMICKS.gimmick2}`
    : GIMMICKS.gimmick1,
  …
};
```

Sin `gimmick2`, el título es solo `gimmick1` — no queda un «&» colgando.

### 5.3 Casos de borde

| Caso | Dónde va | Regla |
|---|---|---|
| Gimmick exclusivo dentro de una figura, **numerado en la línea** | Gimmicks, esa procedencia | enumerable |
| Accesorio único de una figura, sin línea ni número | no entra | no enumerable |
| Objeto con forma de gimmick (cubo de palomitas) | no entra | no pertenece a ninguna línea numerada |
| Hebilla de una línea coleccionable | Gimmicks | hay línea enumerable |
| Hebilla de recambio sin línea | Dispositivos (catálogo, sin marcar) | es parte del dispositivo |

### 5.4 Cartas

Si el gimmick declarado **es una carta**, la carta **es gimmick**. Filtro
obligatorio — el eje **no** es "promocional vs. tienda": una carta es gimmick si
**pertenece a la línea numerada** del gimmick **o** **el dispositivo la lee**. Si
no cumple ninguno → carta conmemorativa → Extras.

### 5.5 ⛔ El TCG queda fuera del catálogo

Las líneas de **trading card game** de la franquicia son miles de cartas por
serie. No entran **ni siquiera en Extras**: colección paralela, no merchandising
de la serie. Es la única exclusión total del sistema.

### 5.6 Hipervínculos hacia el producto

Cada pieza enlaza a **todos** los productos que la entregan —no solo el primero—,
ordenados nuevo → viejo. Es el índice inverso (Maestro 3 §5): de la lista de
gimmicks se salta directo a dónde se consigue cada uno, que es la mitad del valor
de la enciclopedia.

Con varias vías, se distingue **si esa vía la garantiza o es de azar** (§2.1):
«esta pieza sale en un set de tres» y «esta pieza es la tirada suelta de una
máquina» son dos situaciones distintas para quien va a comprarla.

---

## 6. Pertenencia cruzada y Apariciones

**Figuras de personajes ajenos a la serie** → al repositorio **de su serie**. Es
lo que hace que cada repo sea de los fans de una serie concreta.

**Piezas de gimmick temáticas de un personaje ajeno** (los "Legend") → **se
quedan**: son parte del gimmick de esta serie.

**Colaboraciones** → aparecen en **ambos** repositorios, con la serie **entre
paréntesis**. Duplicar sale más barato que decidir un dueño único.

**Líneas retro** → al repositorio de la **serie retratada**, no al del año de
salida.

### 6.1 Categoría 6 · Apariciones

Sección **espejo**, catálogo puro, sin estado: recoge lo que vive principalmente
en *otro* repositorio pero presenta a un personaje de *este*.

- **Una entrada por PRODUCTO**, no por pieza, nombrando las piezas que tocan.
- **Solo si la serie homenajeada no es la de casa.**
- **Solo si existe el repositorio de destino.** Si no, la pieza vive en su serie
  con subtipo `crossover` y no genera Aparición.
- **Nunca se cierra.** Un repositorio terminado sigue recibiendo apariciones años
  después — no es reapertura, es funcionamiento normal.

---

## 7. Estado del repositorio

Estado **declarado a mano**, nunca deducido.

| Estado | Caja de nuevos lanzamientos |
|---|---|
| **Abierto** — en construcción o emisión | no se dibuja |
| **Cerrado** — dado por terminado | **activa**: todo lo posterior entra ahí |

**Cerrado no significa inmutable:** sigue recibiendo waves, correcciones y
apariciones.

---

## 8. Política de datos

> **Se estima, no se precisa.** No somos un retailer, somos una enciclopedia.

Aplica a **todo producto**, esté o no en Gimmicks: el catálogo central también
enseña fecha y precio.

| Dato | Regla |
|---|---|
| **Nombres** | de la **caja del producto**. No se estima |
| **Fechas** | cualquier fuente vale, foro incluido. Solo sitúan la antigüedad |
| **Precios** | vale conversión de divisa; si no consta, **`N/R`** |
| **Piezas** | ⚠️ **nunca se inventan** |

**Estimar no es inventar:** una fecha aproximada **sitúa** el producto; una pieza
inventada **corrompe el contador**. Si un producto trae una pieza que ninguna
fuente identifica, se declara **sin contenido**.

**Un dato aproximado se publica marcado como aproximado:**

- `dateExact:false` → fecha de la que solo se sabe el mes. Ancla al día 15, la
  tarjeta muestra **N/D**.
- `priceRef:true` → precio convertido de otra divisa. Se muestra con **«≈»**.
- **Un precio publicado siempre gana a una conversión.**

### 8.1 Cuando la fuente oficial se contradice

> **La página del gimmick cataloga DISEÑOS; la ficha del producto cataloga lo que
> hay EN LA CAJA. Cuando discrepan, manda la ficha.**

### 8.2 Ids y rótulos divergen a propósito

- **slug del fabricante como `id`** → evita que dos personas escriban `deno` y
  `den-o`.
- **nombre estándar como rótulo** → evita que el panel parezca traducción
  automática.

---

## 9. Cuestionario para una serie nueva

**Esto es lo que no se hereda.** Responderlo *es* escribir el `.md` de la serie.

**Identidad**
1. Franquicia y serie. Repositorio `Franquicia_Serie_Checklist`, clave
   `<serie>-catalog-v1`.
2. ¿Está **abierta** o **cerrada**?
3. Paleta: dos tonos fuertes para el gimmick principal, suaves el resto.

**Catálogo central**
4. ¿Cómo se llaman las categorías 1, 2, 3 en esta serie? ¿Cuáles se omiten?
5. ¿Qué procedencias usa cada categoría, y cómo se dividen por texto dentro?

**Gimmick — la única checklist**
6. ¿Cuál es el gimmick masivo (`gimmick1`)? ¿Hay uno menor (`gimmick2`)? ¿O no
   hay ninguno? Se declaran en `serie.py` §5.2.
7. ¿Qué subtipos/acabados tiene?
8. Si es de cartas: ¿cómo se distingue la carta-gimmick de la conmemorativa?
9. ¿Qué procedencias de Gimmicks usa (DX/SG/GP/Promocional)?

**Alcance**
10. ¿Qué apariciones genera en otros repos, y cuáles recibe?
11. Terceros enumerables → catálogo; peluches y goods → Extras; TCG → fuera.

**Datos**
12. Fuentes propias de esta serie.
13. ¿Qué productos van con `dateExact:false` o `priceRef:true`?
14. ¿Hay piezas sin identificar que deban quedar sin declarar?
