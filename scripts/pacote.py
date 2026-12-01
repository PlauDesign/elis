"""Monta o pacote de download da ELiS a partir de fonts/ e OFL.txt.

Uso: python3 scripts/pacote.py
Gera dist/downloads/ELiS-Libras <versão>.zip, com a versão lida dos TTF.
"""
import pathlib
import zipfile

from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
STYLES = ('Regular', 'Bold', 'Italic', 'BoldItalic')
# A fixed timestamp keeps the zip byte-identical between builds.
STAMP = (2026, 1, 1, 0, 0, 0)


def version():
    return f"{TTFont(ROOT / 'fonts' / 'ttf' / 'ELiS-Regular.ttf')['head'].fontRevision:.3f}"


def entries():
    yield 'ELiS-26/README.md', ROOT / 'fonts' / 'README.md'
    yield 'ELiS-26/OFL.txt', ROOT / 'OFL.txt'
    for style in STYLES:
        yield f'ELiS-26/ELiS-{style}.ttf', ROOT / 'fonts' / 'ttf' / f'ELiS-{style}.ttf'
    for style in STYLES:
        yield f'ELiS-26/Site/ELiS26-{style}.woff2', ROOT / 'fonts' / 'webfonts' / f'ELiS26-{style}.woff2'


def build():
    target = ROOT / 'dist' / 'downloads' / f'ELiS-Libras {version()}.zip'
    with zipfile.ZipFile(target, 'w', zipfile.ZIP_DEFLATED) as package:
        for name, path in entries():
            info = zipfile.ZipInfo(name, STAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            package.writestr(info, path.read_bytes())
    return target


if __name__ == '__main__':
    print(build().relative_to(ROOT))
