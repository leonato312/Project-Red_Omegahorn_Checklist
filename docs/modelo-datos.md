# Modelo de datos · entidad-relación

Estructura final acordada. Sustituye al modelo antiguo (colecciones + familias +
líneas + variantes).

---

## 1. El diagrama

```mermaid
erDiagram
    SERIE ||--o{ PRODUCTO : cataloga
    SERIE ||--o{ APARICION : recibe

    PROCEDENCIA ||--o{ PRODUCTO : "de qué línea viene"

    PRODUCTO }o--o{ PIEZA : entrega
    PRODUCTO }o--o{ PRODUCTO : reemplaza
    PRODUCTO }o--o{ CATEGORIA : "alsoIn (puente)"
    PRODUCTO ||--o| APARICION : origina

    CATEGORIA ||--o{ PIEZA : clasifica
    SUBTIPO   ||--o{ PIEZA : "a quién representa"
    ACABADO   ||--o{ PIEZA : "cómo está acabada"

    PRODUCTO ||--o| ESTADO : "marcado, SOLO si categoria=gimmick"

    SERIE {
        string id PK
        string franquicia
        string serie
        string clave_estado
        string estado "abierto|cerrado"
        json   rotulos "rótulo por categoría"
        json   paleta
    }

    CATEGORIA {
        string id PK "7 fijas, en orden"
        string rotulo "lo pone la serie"
        bool   omitible
        bool   lleva_progreso "false en extra"
    }

    PROCEDENCIA {
        string id PK "sin espacios: hace de clase CSS"
        string label
    }

    PRODUCTO {
        string id PK
        string title "el nombre de la CAJA"
        string procedencia FK
        string entrega "garantizada|incierta|identificada"
        date   fecha "de ENTREGA, no de reserva"
        bool   dateExact
        int    price "null si no consta"
        bool   priceRef "true = conversión, se muestra con ≈"
        string priceLabel
        bool   exclusiva
        string serieAjena "se muestra entre paréntesis"
        string img
        json   gallery
    }

    PIEZA {
        string id PK
        string name
        string categoria FK
        string procedencia FK "heredada del producto"
        string subtipo FK
        string acabado FK
        string meaning
    }

    SUBTIPO {
        string id PK "regular|legend|crossover|nega|another…"
        string label
        string dominio "legend=misma franquicia, crossover=otra"
    }

    ACABADO {
        string id PK "regular|kiraclear|noise|gold…"
        string label
    }

    APARICION {
        string producto_origen FK
        string serie_origen "va entre paréntesis"
        json   piezas "las que tocan a esta serie"
    }

    ESTADO {
        string producto_id PK
        string valor "pending|reserved|owned"
    }
```

---

## 2. Lo que se guarda y lo que se deriva

**Es la distinción que sostiene todo el sistema.**

| | Se guarda | Se deriva en cada render |
|---|---|---|
| Estado del **producto** | ✅ único dato persistido | — |
| Progreso de una checklist | ❌ | ✅ contando piezas de productos obtenidos |
| Qué pieza falta | ❌ | ✅ |
| Cobertura (`reemplaza`) | ❌ | ✅ transitiva, recorriendo el árbol |
| Índice inverso `pieza → productos` | ❌ | ✅ al cargar, desde `contains` |

Solo se persiste `{products:{id:estado}, ui:{…}}` bajo `<serie>-catalog-v1`.
**Por eso los contadores no pueden mentir ni desincronizarse.**

---

## 3. Cardinalidades que importan

| Relación | Cardinalidad | Por qué |
|---|---|---|
| `PRODUCTO` → `PROCEDENCIA` | **N:1** | un producto viene de **una** línea |
| `PRODUCTO` ↔ `PIEZA` | **N:M** | un set entrega varias; una pieza sale en varios productos |
| `PIEZA` → `CATEGORIA` | **N:1** | una pieza representa **una** cosa |
| `PIEZA` → `SUBTIPO` y `ACABADO` | **N:1 cada uno** | ⚠️ **dos ejes, no uno** |
| `PRODUCTO` ↔ `PRODUCTO` | **N:M**, reflexiva | `reemplaza`, y es **transitiva** |
| `PRODUCTO` ↔ `CATEGORIA` | **N:M** | `alsoIn`: un producto puente vive en dos |

**La N:M entre producto y pieza es el corazón del sistema.** De un lado sale la
checklist (*¿qué me falta?*); del otro, leído al revés, sale la enciclopedia
(*¿dónde lo consigo?*). Es la misma relación recorrida en dos direcciones.

---

## 4. La N:M lleva un atributo: `entrega`

No basta con saber *que* un producto entrega una pieza; hay que saber **cómo**.

| `entrega` | Tarjeta | Cobertura | Marcar el producto |
|---|---|---|---|
| **garantizada** — *caso por defecto* | «incluye: …», borde continuo | ✅ entra | da **todas** sus piezas |
| **incierta** — solo tirada suelta genuina | «ver posibles contenidos», punteado | ⛔ **fuera, en los dos sentidos** | asume 1 pieza sin saber cuál |
| **identificada** | como garantizada | ✅ entra | **debe partirse en N productos** |

⚠️ **`garantizada` incluye la caja/display box sellada**, no solo el set: en
Occidente lo que se compra y se cataloga es la caja completa, que garantiza todo
su contenido. `incierta` queda reservada a la tirada individual genuina —una
cápsula de gashapon, un blind pack suelto— donde de verdad no se sabe qué toca.

**La exclusión de `incierta` no es un detalle.** Sus contenidos son *posibles*:
ni cubre a otro producto por compartir una pieza, ni la cubre a ella un set que
traiga todas. Sin esta salvedad la auditoría encadena falsos ALTO.

---

## 4b. `PIEZA.categoria` decide dónde se pinta la tarjeta — salvo `gimmick`

La categoría (o categorías) donde aparece la tarjeta de un `PRODUCTO` **se
deriva** de las `categoria` de las piezas en su `contains`. Un producto que
entrega piezas de dos categorías aparece en las dos, mismo estado compartido
(Maestro 1 §4).

**`gimmick` es la única excepción, y es asimétrica.** Si el conjunto derivado
tiene `gimmick` **y** alguna otra categoría a la vez, `gimmick` se retira de
ese conjunto — la tarjeta vive solo en la otra. La categoría 5 se reserva a lo
que entrega **exclusivamente** gimmick (Maestro 1 §3.2).

```
contains = [pieza_gimmick]                    → tarjeta en Gimmicks
contains = [pieza_gimmick, pieza_dispositivo] → tarjeta SOLO en Dispositivos
contains = [pieza_gimmick, pieza_protagonista, alsoIn:[proc]]
                                               → excepción declarada por `alsoIn`,
                                                 no por `contains`: no se retira
```

⚠️ **Esto no cambia si el producto se puede marcar.** La interactividad —el
selector Pendiente/Reservado/Obtenido— se decide sobre el `contains` **sin**
este filtro: *entrega gimmick* y *dónde vive la tarjeta* son preguntas
distintas. Si no se separan, un producto que sale de Gimmicks por esta regla
pierde su selector y su pieza deja de poder conseguirse.

---

## 5. Qué NO existe en este modelo

Cosas del sistema antiguo que se eliminaron a propósito. **Si reaparecen, es un
error:**

| Ya no existe | Sustituido por |
|---|---|
| `variants` (en pieza o en entidad) | una **fila por acabado**, bajo su procedencia |
| Normalización `@variante` en las referencias | referencias planas |
| `COLECCIONES` con `principal:true` | **categoría 5** + jerarquía masivo/menor declarada |
| `FAMILIAS` como campo único | **`subtipo` + `acabado`**, separados |
| `LINES` mezclando canales de gimmick y líneas de figura | **`PROCEDENCIA`**, un solo eje |
| `alias` / rebrand de líneas | **cada línea es su propia procedencia** |
| Contador global de entidad | contador **por procedencia** |
| `RANDOM_BOX_CATEGORIES` (lista de categorías) | **`entrega`**, atributo del producto |
| `CANAL` como capa de render obligatoria | procedencia directa bajo categoría; `Terceros` es una procedencia más |
| Checklist en las categorías 1-4, 6-7 | **catálogo de solo consulta**; únicamente Gimmicks se marca |

> La última fila es una mejora de fondo: antes, que una caja fuera sorpresa se
> deducía de **a qué categoría pertenecía**, y por eso el nombre de la categoría y
> la constante tenían que decir lo mismo o se colaba una que no tocaba. Ahora **lo
> declara el producto**, que es de quien es la propiedad.

---

## 6. Reglas de integridad que la auditoría comprueba

1. Toda `PIEZA.procedencia` existe en el registro.
2. Toda `PIEZA.categoria` es una de las 7, y el orden se respeta.
3. Todo `contains` apunta a una pieza que existe.
4. Toda pieza es entregada por **al menos un** producto — si no, nunca se podrá
   marcar.
5. `reemplaza` no tiene ciclos ni apunta a ids inexistentes.
6. Ningún producto con `entrega: incierta` participa en la deducción de cobertura.
7. `subtipo` y `acabado` son campos distintos; no hay `variants`.
8. `categoria = extra` no lleva barra de progreso.
9. Una `APARICION` solo existe si existe el repositorio de destino.
10. Solo hay `ESTADO` persistido para productos que entregan al menos una pieza
    `gimmick` — no para todo lo que la tarjeta muestre bajo Gimmicks (§4b).
11. Un producto con `gimmick` mezclado con otra categoría no se pinta también
    en Gimmicks; salvo que la segunda categoría venga de `alsoIn`, no de
    `contains` (§4b).
