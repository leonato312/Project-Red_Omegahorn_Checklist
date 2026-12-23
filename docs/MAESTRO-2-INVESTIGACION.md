# Maestro 2 · Investigación

De dónde salen los datos y las imágenes. **Está escrito como procedimiento
ejecutable**, no como consejo para quien ya sabe del tema: quien lo ejecuta no
distingue de oído un nombre japonés mal transcrito, así que cada verificación es un
paso obligatorio y no una recomendación.

Hermanos: `MAESTRO-1-CHECKLIST.md` (qué se cataloga) y
`MAESTRO-3-CODIFICACION.md` (cómo se construye).

---

## 1. Quién investiga

Se sube de nivel **solo si el anterior se atasca**.

| Orden | Quién | Cuándo |
|---|---|---|
| 1 | **Claude con acceso web** | por defecto |
| 2 | **Gemini con VPN** | fuente geobloqueada o inalcanzable |
| 3 | **El usuario** | último recurso |

El nivel 2 existe sobre todo por las tiendas exclusivas geobloqueadas, que
responden 302 fuera de su país y cuya versión internacional no distribuye lo mismo.

### 1.1 Pre-informe de Gemini · insumo, no fuente cerrada

Para economizar tokens en la parte de investigación más costosa —barrer fuentes,
listar productos, deducir gimmicks y procedencias de una serie— **se sube al
proyecto un pre-informe elaborado en Gemini** antes de arrancar el trabajo de
catalogación de esa serie.

**Es un punto de partida, no la palabra final.** Aplica el mismo principio del
§4.0: **ninguna fuente es la verdad absoluta**, y un pre-informe de otro modelo
tampoco lo es. Se trata como cualquier fuente cruzada:

- **Reduce trabajo, no lo sustituye.** Ahorra la primera pasada de barrido, pero
  **sigue haciendo falta una búsqueda complementaria y de validación**: cruzar
  los datos con al menos una fuente primaria (§4), verificar imágenes (§7) y
  contrastar cifras (número de productos, fechas, precios) antes de darlas por
  buenas.
- **Se prioriza donde discrepe con la fuente primaria** la misma jerarquía del
  §8.1 de Maestro 1: la ficha manda sobre el catálogo, y el catálogo manda sobre
  un resumen de tercera mano.
- Si el pre-informe no llega para una serie, se investiga desde cero con el
  procedimiento normal de este documento — no es un requisito bloqueante.

---

## 2. Política de datos

Detallada en el Maestro 1 §10. Resumen operativo:

| Dato | Regla |
|---|---|
| **Nombres** | de la **caja del producto**. No se estima |
| **Fechas** | cualquier fuente, foro incluido. Solo sitúan la antigüedad |
| **Precios** | vale conversión de divisa; si no consta, `N/R` |
| **Piezas** | ⚠️ **nunca se inventan** — sin fuente, se declara sin contenido |

> **Estimar no es inventar.** Una fecha aproximada **sitúa** el producto; una pieza
> inventada **corrompe el contador**.

`dateExact:false` para fechas sin día · `priceRef:true` para precios convertidos ·
**un precio publicado siempre gana a una conversión**.

---

## 3. Qué hay que investigar por serie

Cinco obligaciones, todas nacidas de decisiones del Maestro 1:

1. **Cuál es el gimmick** y su jerarquía masivo/menor. Hay series **sin gimmick**:
   entonces la categoría 5 se omite.
2. **Desglose por personaje** de las cajas que traen varias figuras bajo una misma
   impresión, para poder recortar y separar. Se deduce de la serie, sus películas y
   sus especiales.
3. **Alta de líneas nuevas.** Cada línea comercial es su propia procedencia. **No
   se emparejan entre sí ni se tratan como renombrados**: al bajar de época
   aparecen líneas coproducidas que no son variantes de nada. Ante la duda, dos
   procedencias.
4. **Test de enumerabilidad** de cada línea: *¿se puede saber cuántas piezas
   tiene?* Decide si entra en las categorías 1–5 o cae en Extras.
5. **Filtro de cartas**, si el gimmick es de cartas.

---

## 4. Las fuentes · series actuales

**Ninguna serie tiene todas sus fotos ni todos sus datos en un sitio.**

### 4.0 ⚠️ Ninguna fuente es la verdad absoluta

**Ni el fabricante ni el revendedor.** Son **base de información sobre la que
escribir**, no autoridad final. Este documento está lleno de casos que lo
demuestran, y conviene leerlos como el patrón que son y no como anécdotas:

- el listado oficial **no lista todo** y difiere según el idioma (§4.2);
- la página oficial del coleccionable **cataloga diseños, no lo que hay en la
  caja**, y cuando discrepa con la ficha **manda la ficha**;
- la ficha oficial puede venir **con la descripción vacía** (§4.3);
- el revendedor **revende cajas del fabricante como productos nuevos** (§4.4);
- la traducción automática del propio fabricante **inventa nombres**, y por eso la
  nomenclatura la manda **la caja**.

> **El trabajo no es transcribir una fuente: es cruzar varias y decidir.** Cuando
> dos se contradicen, se resuelve con el criterio del Maestro 1 —la caja para los
> nombres, la ficha para el contenido— y se deja escrito por qué.

| Fuente | Para qué | Trampa |
|---|---|---|
| web oficial del fabricante | ficha: fotos, fecha, precio, contenidos | ⚠️ **tres hosts de imagen**, ver §4.1 |
| **CDN por número de modelo** | fotos aunque la página no abra | ⚠️ **§7.1, la trampa más cara** |
| web de la división de golosinas | raíz de la línea shokugan | galería propia ≠ imágenes de otros productos |
| web de figuras de coleccionista | datos buenos | fotos pequeñas, formatos nuevos |
| tienda exclusiva | exclusivas | **geobloqueada** → nivel 2 |
| tienda de maquetas japonesa | **las fotos de caja** | el buscador tiene truco: usar el parámetro correcto, no el evidente |
| revendedor/importador | nº de modelo, contenidos, banners | ⚠️ §4.4 |
| wiki de la serie | premios y campañas, que ninguna tienda vende | el original subido a veces es pequeño |
| repositorio hermano | piezas de crossover | — |

### 4.1 ⚠️ Hay TRES hosts de imagen, no dos

Dos rutas de CDN clásicas (una antigua por número de modelo, otra moderna por
ruta con hash) **y una tercera** que sirve las fotos de las fichas de la tienda
exclusiva, con patrón propio.

Mirando solo las dos primeras, productos enteros salen **sin una sola foto** — y
encaja tan bien con el aviso conocido de "la tienda exclusiva viene vacía" que casi
se da por bueno.

> **Antes de aceptar una explicación que ya está escrita en este manual, comprueba
> que es la tuya.**

Se enumera `_1`, `_2`… hasta el primer 404, **conservando el orden del documento**:
es el de la galería oficial.

### 4.2 ⚠️ Ningún listado del fabricante es el censo

Dos hallazgos independientes que dicen lo mismo:

- **El filtro por marca no lista todo.** Hay productos sin etiquetar que no
  aparecen. → *buscar también por el nombre del gimmick sin filtrar por serie*, y
  comprobar que el total que anuncia el buscador cuadra con lo que llevas.
- **El listado en inglés no es el japonés.** El mismo filtro devuelve
  sustancialmente **menos** fichas en la versión internacional. No es paginación,
  no es caché y no se arregla subiendo el límite. → *cargar siempre desde la
  versión japonesa; la inglesa solo sirve para los nombres.*

### 4.3 La ficha puede venir con la descripción vacía

Las fichas de la tienda exclusiva tienen precio y fecha, y el bloque de contenidos
sale **en blanco** desde fuera del país. No es error de descarga ni producto sin
contenido: **los contenidos se sirven aparte**. Se cierran cruzando revendedor y
notas de prensa.

### 4.4 El importador revende cajas del fabricante como productos nuevos

Los "sets completos" de un revendedor suelen ser las mismas cajas sorpresa vendidas
enteras — **con el número de modelo de la caja original en el nombre del archivo de
la foto**. Ese número los delata.

> **Un número de modelo que ya está en el catálogo es señal de duplicado, no de
> producto nuevo.**

Además: sus copias están **recomprimidas**, **reutiliza una imagen genérica** en
productos sin foto (se detecta porque el mismo nombre aparece en varios) y sus
precios son de importación.

Aun así **es la fuente más completa para series actuales** — llega a listar vinilos
y discos. El ruido que genera no se descarta: se vacía en **procedencias de
tercero** y en **Extras**.

### 4.5 La página del coleccionable es la mejor fuente y aun así es una foto fija

Publica un slug por pieza —oro puro para los `id`— pero **no incluye lo salido
después**. Úsala como base de **nomenclatura**, no como censo.

Y recuerda el §10.1 del Maestro 1: **cataloga diseños, no lo que hay en la caja.
Cuando discrepe con la ficha, manda la ficha.**

---

## 5. Las fuentes · series legacy

**Es el hueco más grande del sistema.** Las webs oficiales no tienen fichas de hace
veinte años y las tiendas de maquetas no stockean exclusivas antiguas ni premios.

Hay que tirar de **casas de subastas y bases de coleccionistas**, además de la
wiki.

**No todas las series duelen igual.** Antes de empezar, medir la documentación
disponible: una serie muy popular puede estar mejor cubierta que otra de la misma
época.

> **Orden de ataque recomendado: empezar por la serie legacy mejor documentada, no
> por la más antigua.** Se valida el modelo con la que menos resistencia ofrece y
> se llega a la difícil con el motor ya probado.

Ojo con la coincidencia peligrosa: las series peor documentadas suelen ser también
las que **no tienen gimmick**, así que concentran dos problemas a la vez.

---

## 6. Terceros

Territorio sin explorar: los repositorios históricos solo han catalogado al
fabricante principal.

**Se completan al final**, cuando el resto de repositorios esté montado. Lo que
quede al aire se rellena entonces.

Recordatorio del criterio (Maestro 1 §5.3): entran si son **enumerables**. El eje
no es el fabricante.

---

## 7. Verificación obligatoria

**Ninguno de estos pasos es opcional.**

### 7.1 ⚠️ La trampa más cara: el CDN devuelve 200 a cualquier número válido

Sea de la serie que sea. Una tienda dio un número equivocado, la descarga
«funcionó» y entraron **diez fotos de otra serie** en el catálogo.

> **Abre una imagen y mírala** antes de dar por buena una carpeta.

### 7.2 Un archivo puede llegar truncado con código 200

Una foto llegó con **107.826 bytes en vez de 164.106**, código 200, y abría como
imagen válida hasta que la conversión intentó leer el último bloque.

> **Abre y decodifica todas las imágenes.** Ni el código HTTP ni el tamaño bastan.

### 7.3 Deduplicar por hash lo descargado contra lo que ya había

De cincuenta y una cajas descargadas de una tienda, **tres eran la misma foto que
el fabricante ya publicaba** —una idéntica— y **dos estaban repetidas** entre
productos distintos. Las cinco se descartaron solas.

Es la versión automática del "abre una imagen y mírala", y de paso **señala dónde
estaban las fotos de caja del fabricante**.

### 7.4 Cruzar títulos por contención, en UN SOLO sentido

Aceptarlo en ambos empareja productos distintos: un producto base casa con el set
que lo contiene y quedan emparejados dos artículos diferentes.

> Exigir que el título ajeno **acabe** en el nuestro. Las tiendas anteponen la serie
> y nunca añaden detrás.

### 7.5 Verificar contra la fuente, no contra la memoria

Cruzar cada producto con **el número de imágenes que publica su página oficial**.
De paso queda descartado que los productos con una sola foto estén incompletos.

### 7.6 Verificar contra el servidor, no contra el disco

Pedir todas las rutas al sitio publicado **tal y como las escribe el HTML**. Es la
única forma de cazar una mayúscula mal puesta: el sistema local no distingue
mayúsculas y el servidor sí.

---

## 8. Trampas de método

### 8.1 Antes de buscar fuera, comprueba tu propio disco

Un manual afirmaba que el fabricante **no publica la foto de caja**. Era falso: la
publica para **veintinueve productos**, como **última foto de la galería**, donde
la regla «portada = PACKAGE si existe, si no 01» no la ve. Llevaba descargada desde
el primer día.

> **Técnica que lo destapó, y que merece ser paso del procedimiento:** montar una
> **hoja de contactos con la última foto de cada producto**. Noventa y nueve
> imágenes en tres láminas, un minuto de mirar.

### 8.2 El dato que falta puede estar dentro de una foto

El nombre de una pieza que ninguna fuente escrita daba estaba impreso **en vertical
en el envoltorio del producto**, en una foto que llevaba semanas descargada.

> Cuando una fuente escrita no lo dice, **amplía la foto**.

### 8.3 Que un buscador no devuelva nada puede ser tu parseo

Una búsqueda dio dos resultados y se dio por hecho que la fuente no tenía el
catálogo. Tenía **ochenta y cinco**: los resultados venían en el `alt` de la
miniatura, no en enlaces.

> Antes de escribir «esa fuente no lo tiene», **mira el HTML crudo**.

### 8.4 Un contador que sube el doble no es un error de criterio

Que el número resulte incómodo no invalida el modelo. Lo que lo valida es que
**cada pieza corresponda a una compra distinta**.

---

## 9. Al descargar

- **Preferir el origen que ya sirva `.webp`.** Si la fuente ofrece el asset en
  webp, se descarga tal cual — es el formato final, no hace falta pasar por
  conversión. **Solo se convierte** cuando la fuente entrega `.jpg`, `.jpeg` o
  `.png` (el caso más común, la mayoría de fichas oficiales). La conversión la
  hace `build_all.py` (Maestro 3 §8.4): nunca se sube el original.
- **En paralelo, con el orden preservado donde importa.** Los productos van en
  paralelo; las fotos **dentro** de cada producto, en orden. El orden importa
  dentro del producto, no entre productos — y ahí está todo el margen. Ocho hilos
  bajan una corrida de cuarenta minutos a pocos.
- **Anotar de cada caja todo lo que trae**, no solo el coleccionable principal. Un
  set que incluye un cinturón deja sin sentido comprar ese cinturón suelto.
- Si es un set especial, anotar **de qué sets es upgrade**: con la cobertura
  transitiva basta con eso.

---

## 10. Estructura de archivos

**Las carpetas se organizan en las 7 categorías, igual que la página.**
`<CATEGORÍA>/<PROCEDENCIA>/<PRODUCTO>/` — el mismo árbol que Maestro 1 §4
describe para el catálogo central, llevado al disco. Sin capa de canal en
ningún nivel: ni la categoría ni la procedencia llevan prefijo numérico.

```
PROTAGONISTA/
   TAF/
      <NOMBRE DEL PRODUCTO>-Contenidos/
         00.jpg   ← LA CAJA, original, no se publica
         00.webp        ← galería 1600 px
         00-thumb.webp  ← portada 700 px
         01.jpg  01.webp
         02.jpg  02.webp
      <PRODUCTO DE UNA IMAGEN>-Contenidos.jpg   ← suelto, sin carpeta
DISPOSITIVO/
   DX/
      DX MY-TH DRIVER-Contenidos/
GIMMICK/
   DX/
      DX RIDER EGGS SET 01-Contenidos/
```

**Qué categoría le toca a un producto: la misma que calcula `categoriasDe()`**
(Maestro 1 §3.2) — la de sus piezas, con `gimmick` retirado si hay mezcla con
otra categoría. **No la procedencia.** Por eso `DX` aparece como Nivel 2 bajo
tres categorías distintas a la vez —`ARMA/DX/`, `DISPOSITIVO/DX/`,
`GIMMICK/DX/`—: no es una colisión, son ramas distintas del árbol.

**Un producto con `alsoIn` vive en UNA sola carpeta física** — la de su
categoría real, calculada por `contains`. La sección extra donde también
aparece (vía `alsoIn`) no duplica la carpeta: apunta a la misma ruta.

⚠️ **Si aparece una carpeta con prefijo numérico en la raíz** (`1-FIGURA/`,
`3-ROLEPLAY/`…), es un resto del sistema del canal, ya retirado en todos los
niveles. `audit_maestro.py` lo detecta como ALTO, y una carpeta en la raíz que
no sea una de las 7 categorías, como MEDIO.

### 10.1 ⭐ `00` es la caja · qué guardar ahí

> **La foto del paquete se guarda como `00`. Las fotos del producto van desde
> `01`.**

Con eso el orden del archivo **es** el orden de la galería y **la portada es
simplemente el número más bajo**: no hay nombre especial que reconocer, ni
mayúsculas que comparar, ni una regla aparte que mantener.

**Qué se guarda como `00` cuando aparezca:**

| Imagen | ¿Es `00`? |
|---|---|
| La caja o blíster cerrado, de frente | ✅ **sí** |
| La caja de otro ángulo, o su reverso | ✅ sí, pero como `01` si ya hay un `00` mejor |
| El producto fuera de la caja | ❌ no, va desde `01` |
| Arte de caja sin caja (render, banner) | ❌ no |
| Una hoja de despiece con varios contenidos | ❌ no, va a `FICHA/` |

**El `00` puede no existir, y no es un fallo.** No todos los productos tienen foto
de paquete publicada. Entonces la portada es el `01` y ya está — la auditoría solo
cuenta huecos **desde el 01**.

> ⚠️ **Esto resuelve el fallo más caro de la búsqueda de cajas.** El fabricante
> publica la foto de la caja como **última foto de la galería**, y con la regla
> vieja —«portada = PACKAGE si existe»— **no se veía**: se llegó a escribir en un
> manual que el fabricante no publicaba cajas, siendo falso para veintinueve
> productos que ya estaban descargados.
> Ahora es un paso explícito de la investigación: **cuando encuentres la caja,
> renumérala a `00`**. Y para encontrarla, la técnica del §8.1 — montar una hoja de
> contactos con la última foto de cada producto.

**Excepción de portada.** En cajas sorpresa, shokugan de despiece y model kits de
varias piezas la portada **salta el `00` y usa el `01`**: la caja es idéntica para
todas las variantes y lo que identifica al producto es la figura. Se declara en
`serie.py → PORTADA_01`. El `00` se sigue guardando; simplemente no se usa de
portada.

**`FICHA/` solo se conserva donde hay hojas de despiece que recortar.** En el resto
de categorías no existe.

⚠️ **Ningún nombre de carpeta termina en punto.** El sistema local se lo come
silenciosamente y la ruta que resuelve en local da **404 publicada**.

---

## 11. Checklist de cierre de una wave

1. ¿Se buscó **también** sin el filtro de marca, y en la versión japonesa?
2. ¿Cuadra el total con el que anuncia el buscador?
3. ¿Se probaron **los tres** hosts de imagen?
4. ¿Se abrió y decodificó **cada** imagen descargada?
5. ¿Se miró **una** foto de cada carpeta para confirmar que es de esta serie?
6. ¿Se deduplicó por hash contra lo que ya había?
7. ¿Se anotó todo lo que trae cada caja, no solo el gimmick?
8. ¿Hay piezas sin identificar? → se declaran **sin contenido**, no se inventan.
9. ¿Algún número de modelo repetido? → es un duplicado del revendedor.
10. ¿Pasa la auditoría sin incidencias ALTO?
