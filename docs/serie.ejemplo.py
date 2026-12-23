# -*- coding: utf-8 -*-
"""PLANTILLA de serie.py — copiar a la raiz del repositorio y rellenar.

ES EL UNICO ARCHIVO PROPIO DEL REPOSITORIO.

Todo lo de `tools/` es motor clonado de DG y NO se edita en su sitio: si una
herramienta necesita cambiar, se cambia en DG y se vuelve a clonar. Si esta
serie necesita algo que el motor no da, se anade un script APARTE, nunca
modificando el clonado. audit_maestro.py lo comprueba por hash.

Este corte -motor contra dato de serie- es el mismo que rige los .md maestros,
y existe porque el mapa CARPETA vivia dentro de plan.py: 206 lineas de datos
contra 40 de logica, y era la causa de que ese script divergiera en las cinco
series. Ademas de ser el paso que mas se olvidaba al anadir un producto.
"""

# ---------------------------------------------------------------- IDENTIDAD
FRANQUICIA = 'Kamen Rider'
SERIE = 'Myth'

# Repositorio: Franquicia_Serie_Checklist
#
# Si la serie YA ESTA PUBLICADA con otro nombre, se deja el que tenga y se anota
# aqui la excepcion: renombrar deja la direccion vieja en 404 (Maestro 3, §10).
REPO = 'Kamen_Rider_MY-TH_Checklist'   # publicado antes de la convencion

# Clave de localStorage. OBLIGATORIA y distinta por serie: dos catalogos en el
# mismo dominio con la misma clave se pisan lo que el visitante tenga marcado.
#
# Una clave YA PUBLICADA no se cambia nunca: no da error, simplemente el visitante
# se encuentra la checklist vacia y lo que llevaba marcado queda inaccesible.
CLAVE_ESTADO = 'krmyth-catalog-v1'     # publicada; no se toca

# 'abierto'  -> en emision o en construccion; no se dibuja la caja de novedades
# 'cerrado'  -> dado por terminado; todo lo posterior entra en esa caja
#
# Es un estado DECLARADO A MANO, nunca deducido. Cerrado no significa inmutable:
# sigue recibiendo waves, correcciones y apariciones.
ESTADO = 'cerrado'


# --------------------------------------------------------------- CATEGORIAS
# Rotulo de cada una de las 7 en esta serie. La clave no cambia nunca; el
# rotulo si. Una categoria que la serie no tiene se deja fuera del diccionario
# y no se dibuja.
ROTULOS = {
    'protagonista': 'Riders',
    'dispositivo':  'Drivers',
    # 'mecha':      -> esta serie no tiene, se omite
    'arma':         'Armas',
    'gimmick':      'Eggs',
    'aparicion':    'Apariciones',
    'extra':        'Extras',
}

# Los dos huecos de la jerarquia masivo/menor (Maestro 1 §5.2). El maestro
# nunca los nombra con el sustantivo de una serie concreta -eso colaria
# "Eggs" como si fuera universal-: 'gimmick1' es el masivo genérico, siempre
# existe si la categoria 5 existe; 'gimmick2' es el menor, OPCIONAL -una
# serie sin coleccion hermana declara solo 'gimmick1'.
#
# El titulo de la categoria 5 en el catalogo central se compone de los dos
# ("Eggs & Buckles"), no es el nombre de uno solo con el otro escondido.
GIMMICKS = {
    'gimmick1': 'Eggs',      # masivo
    # 'gimmick2': 'Buckles', # menor — quitar la linea si no hay
}


# ------------------------------------------------------------------ IMAGENES
# id de producto -> carpeta relativa, desde la raiz del repositorio.
# Estructura: <CATEGORIA>/<PROCEDENCIA>/<NOMBRE DEL PRODUCTO>/ — igual que la
# pagina (Maestro 1 §4, Maestro 2 §10). La CATEGORIA es la que calcula
# categoriasDe() -la de sus piezas, con 'gimmick' retirado si hay mezcla con
# otra categoria (Maestro 1 §3.2)-, NUNCA la procedencia. Por eso 'dx-narikiri'
# va en GIMMICK/ mas abajo aunque tambien entregue un driver: su unica
# categoria tras el filtro es gimmick.
#
# Una procedencia (p.ej. DX) puede colgar de VARIAS categorias a la vez -no es
# colision, son ramas distintas del arbol-. Un producto con alsoIn vive en UNA
# sola carpeta, la de su categoria real; la seccion extra donde tambien
# aparece no duplica nada, solo apunta a esa misma ruta.
#
# Sin capa de canal en ningun nivel: ni categoria ni procedencia llevan
# prefijo numerico. Una carpeta asi en la raiz es un resto del sistema viejo.
#
# OJO: ningun nombre de carpeta puede terminar en punto. Windows se lo come en
# silencio y la ruta resuelve en local pero da 404 publicada.
CARPETA = {
    'dx-eggs-set-01': 'GIMMICK/DX/DX RIDE EGGS SET 01',
    'dx-narikiri':    'GIMMICK/DX/DX NARIKIRI SET',
    'taf-myth':       'PROTAGONISTA/TAF/TAF MY-TH',
    'sodo-eggs-01':   'PROTAGONISTA/SO-DO/SO-DO MYTH EGZ 01',
}

# id -> archivo suelto, para productos de UNA sola imagen sin subcarpeta.
SUELTO = {
    'promo-eggs-revista':
        'GIMMICK/PROMOCIONALES/PREMIO DE REVISTA-Ride Eggs Gold.jpg',
}

# Productos cuya portada salta el 00 (la caja) y usa el 01.
#
# La caja de una random box, de un shokugan de despiece o de un model kit de
# varias piezas es IDENTICA para todas las variantes: lo que identifica al
# producto es la figura, no el envoltorio. Y si se va a separar por personaje,
# cada entrada necesita su propia cara.
PORTADA_01 = [
    'sodo-eggs-01',
]


# ------------------------------------------------------------------- PALETA
# Dos tonos FUERTES para el gimmick principal; el resto suaves. Si todo grita
# igual se pierde cual importa. El color distingue CATEGORIA, no procedencia.
PALETA = {
    'gimmick':      '#c9a227',
    'protagonista': '#7aa2c7',
    'dispositivo':  '#8f9aa8',
    'arma':         '#a89078',
    'aparicion':    '#9b8fb0',
    'extra':        '#8a8a8a',
}


# ------------------------------------------------------------- PROCEDENCIAS
# Las que esta serie usa, del registro comun. El registro es ABIERTO: si
# aparece una linea nueva se da de alta como procedencia propia y NO se empareja
# con ninguna existente. Ante la duda, dos procedencias: separarlas de mas
# cuesta una fila, unirlas de mas rompe dos contadores.
#
# Un sello comercial compartido NO es una procedencia: 'sg-kit' y 'sg-random'
# llevan las dos el sello SG y van separadas, porque una se elige y la otra es
# azar (Maestro 1, §5.1).
#
# Solo se listan las que tienen producto. Una linea anunciada pero todavia sin
# ninguna ficha no se da de alta: entra el dia que entra su primer producto.
PROCEDENCIAS_USADAS = [
    'taf', 'sofv',
    'sodo', 'sg-kit', 'sg-random',
    'dx', 'dx-random', 'buckles',
    'promo',
]
