# -*- coding: utf-8 -*-
"""Construye el plan de imagenes: portada + galeria de cada producto.

SOLO LECTURA. Correr esto antes de build_all para ver que saldria.

Portada = PACKAGE si existe, si no 01.

Dos clases de producto:
  · CARPETA  -> producto con subcarpeta propia y varias fotos numeradas.
  · SUELTO   -> producto de una sola imagen, en la raiz de su categoria.
                (En Myth estos NO pasaban por las herramientas y sus .webp se
                generaban a mano. Aqui van incluidos.)

Un producto cruzado (`alsoIn`) tiene carpeta espejo en la otra categoria, pero
se lista SOLO por su categoria primaria: la copia espejo no recibe .webp, igual
que en Myth con el Ridewatter.
"""
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML = os.path.join(BASE, 'index.html')

# id de PRODUCTS -> carpeta relativa
# Ordenado por CATEGORIA (Myth: PROTAGONISTA/DISPOSITIVO/MECHA/GIMMICK) y
# dentro de cada una por LINEA (DX/SG/TAF/GP/SOFTVINYL). La categoria de un
# producto mezclado sigue la regla de Myth: el dispositivo (equivalente al
# Driver) gana sobre el mecha, y el EgolGear (equivalente al Gimmick) cede
# ante los dos (Maestro 1 Myth §3.2, aplicado aqui por analogia).
CARPETA = {
 # ------------------------------------------------------------ DISPOSITIVO
 'dx-omegahorn':            'DISPOSITIVO/DX/DX OMEGAHORN',
 'dx-omegaanalyzer':        'DISPOSITIVO/DX/DX OMEGAANALYZER',
 'dx-enkaku-set':           'DISPOSITIVO/DX/DX MEGA FLAME HORN ENKAKU＆OMEGAHORN SET',
 'dx-enkaku-egolgear-set':  'DISPOSITIVO/DX/DX MEGA FLAME HORN ENKAKU＆OMEGAHORN EGOLGEAR SET',
 # Cruzado: tambien vive en MECHA (alsoIn), pero sale por DISPOSITIVO.
 'dx-zetsu-enkaku-set':     'DISPOSITIVO/DX/DX MEGA FLAME HORN ZETSU-ENKAKU ＆ OMEGAHORN ZETSU SET',
 'dx-replica-set':          'DISPOSITIVO/DX/OMEGAHORN REPLICA ＆ EGOLGEAR SET',
 'sg-minipla-set':          'DISPOSITIVO/SG/MINIPLA KAKUSEIHUNTER OMEGAHORN 01 SET',
 'sg-yudo-omegahorn':       'DISPOSITIVO/SG/YU-DO KAKUSEIHUNTER OMEGAHORN 01 OMEGAHORN',
 'gp-transform-set':        'DISPOSITIVO/GP/GP TRANSFORM-COMBINE ROLEPLAY OMEGAHORN',

 # ----------------------------------------------------------------- MECHA
 'dx-mecha-enkaku':         'MECHA/DX/DX MEGA FLAME HORN ENKAKU',
 'dx-mecha-kienkaku':       'MECHA/DX/DX MEGA MACHINE HORN KIENKAKU',
 'dx-mecha-hekikaku':       'MECHA/DX/DX MEGA WALL HORN HEKIKAKU',
 'dx-mecha-zankaku':        'MECHA/DX/DX MEGA SLASH HORN ZANKAKU',
 'dx-mecha-goukaku':        'MECHA/DX/DX MEGA BRAVE HORN GOKAKU',
 'dx-mecha-saikaku':        'MECHA/DX/DX MEGA CRUSH HORN SAIKAKU',
 'dx-mecha-hikaku':         'MECHA/DX/DX MEGA WING HORN HIKAKU',
 'sg-yudo-enkaku':          'MECHA/SG/YU-DO KAKUSEIHUNTER OMEGAHORN 01 ENKAKU',
 'sv-enkaku':               'MECHA/SOFTVINYL/SOFT VINYL KAKUZYU ENKAKU',

 # -------------------------------------------------------------- GIMMICK
 'dx-egolgear-set-01':      'GIMMICK/DX/DX EGOLGEAR SET 01',
 'dx-egolgear-set-02':      'GIMMICK/DX/DX EGOLGEAR SET 02',
 'dx-egolgear-set-03':      'GIMMICK/DX/DX EGOLGEAR SET 03',
 'dx-egolgear-set-04':      'GIMMICK/DX/DX EGOLGEAR SET 04',
 'dx-egolgear-set-05':      'GIMMICK/DX/DX EGOLGEAR SET 05',
 'dx-egolgear-set-06':      'GIMMICK/DX/DX EGOLGEAR SET 06',
 'sg-random-box-01':        'GIMMICK/SG/SG EGOLGEAR RANDOM BOX 01',
 'gp-egolgear-01':          'GIMMICK/GP/GP EGOLGEAR 01',

 # --------------------------------------------------------- PROTAGONISTA
 'sg-yudo-captain':         'PROTAGONISTA/SG/YU-DO KAKUSEIHUNTER OMEGAHORN 01 CAPTAIN OMEGAHORN',
 'taf-captain':             'PROTAGONISTA/TAF/TAF CAPTAIN OMEGAHORN',

 # ------------------------------------------- Oficial nuevo 2026-10-23
 'dx-omega-enkaku-set': 'MECHA/DX/DX OMEGAENKAKU SUPER KAKUSEI SET',
 'dx-egolgear-set-07': 'GIMMICK/DX/DX EGOLGEAR SET 07',
 'dx-egolgear-set-08': 'GIMMICK/DX/DX EGOLGEAR SET 08',
 'sv-zetsu-enkaku': 'MECHA/SOFTVINYL/SOFT VINYL KAKUZYU ZETSU-ENKAKU',
 'col-enkaku-denkaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION ENKAKU & DENKAKU',
 'col-goukaku-nekkaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION GOUKAKU & NEKKAKU',
 'col-zankaku-dokukaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION ZANKAKU & DOKUKAKU',
 'col-hikaku-sakaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION HIKAKU & SAKAKU',
 'col-zetsuenkaku-saikaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION ZETSU-ENKAKU & SAIKAKU',
 'col-kienkaku-hekikaku': 'MECHA/COLLECTION/PROJECT R.E.D. COLLECTION KIENKAKU & HEKIKAKU',
 'sg-minipla-set-02': 'DISPOSITIVO/SG/MINIPLA KAKUSEIHUNTER OMEGAHORN 02 SET',
 'ropa-traje-giriko': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME GIRIKO',
 'ropa-traje-enkaku': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME ENKAKU',
 'ropa-traje-shout': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME SHOUT',
 'ropa-traje-ibaru': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME IBARU',
 'ropa-traje-zetsu-enkaku': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME ZETSU-ENKAKU',
 'ropa-traje-reiji': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME REIJI',
 'ropa-traje-baasa': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME BAASA',
 'ropa-traje-genno': 'ROPA/PREMIUM BANDAI/KAKUSEIHUNTER OMEGAHORN COSTUME GENNO',
}

# id -> archivo suelto (producto de una sola imagen, sin subcarpeta)
SUELTO = {
 'promo-special-color':
   'GIMMICK/PROMOCIONALES/PROJECT RED CHOCO CAMPAIGN-EgolGear Limited Special Color.png',
 'promo-xmas-boots':
   'GIMMICK/PROMOCIONALES/PROJECT RED BOOTS CANDY-Xmas Emorgear Collab.jpg',
}

IMG_EXT = ('.jpg', '.jpeg', '.png')


def orden(nombre):
    """PACKAGE primero, luego 01, 02, 03..."""
    stem = os.path.splitext(nombre)[0]
    if stem.upper() == 'PACKAGE':
        return (0, 0)
    return (1, int(stem)) if stem.isdigit() else (2, 0)


def plan():
    """[(pid, ruta, portada, [archivos], es_suelto, error)]

    Para un producto suelto, `ruta` es el archivo y `portada` su nombre.
    """
    filas = []
    for pid, carpeta in sorted(CARPETA.items()):
        full = os.path.join(BASE, carpeta)
        if not os.path.isdir(full):
            filas.append((pid, carpeta, None, [], False, 'CARPETA NO EXISTE'))
            continue
        # Solo originales: los .webp son derivados y contarlos duplicaria cada
        # numero, ademas de arrastrar el -thumb de la portada.
        files = [f for f in os.listdir(full) if f.lower().endswith(IMG_EXT)]
        if not files:
            filas.append((pid, carpeta, None, [], False, 'VACIA'))
            continue
        files.sort(key=orden)
        filas.append((pid, carpeta, files[0], files, False, ''))

    for pid, ruta in sorted(SUELTO.items()):
        full = os.path.join(BASE, ruta)
        if not os.path.isfile(full):
            filas.append((pid, ruta, None, [], True, 'ARCHIVO NO EXISTE'))
            continue
        filas.append((pid, ruta, os.path.basename(ruta), [os.path.basename(ruta)], True, ''))

    return filas


if __name__ == '__main__':
    filas = plan()
    print('%-24s %-50s %-11s %s' % ('PRODUCTO', 'RUTA', 'PORTADA', 'GALERIA'))
    print('-' * 108)
    pkg = uno = total = 0
    peso = 0
    for pid, ruta, portada, files, suelto, err in filas:
        if err:
            print('%-24s %-50s  !! %s' % (pid, ruta[:50], err))
            continue
        if portada.upper().startswith('PACKAGE'):
            pkg += 1
        else:
            uno += 1
        total += len(files)
        base = os.path.dirname(ruta) if suelto else ruta
        peso += os.path.getsize(os.path.join(BASE, base, portada))
        etiqueta = ' (suelto)' if suelto else ''
        print('%-24s %-50s %-11s %d img%s'
              % (pid, ruta[:50], portada[:11], len(files), etiqueta))
    print('-' * 108)
    print('%d productos   portada PACKAGE: %d   portada 01/suelto: %d   imagenes: %d'
          % (len(filas), pkg, uno, total))
    print('Peso de las %d portadas hoy: %.1f MB  ->  se convertiran a WebP'
          % (len(filas), peso / 1048576.0))
