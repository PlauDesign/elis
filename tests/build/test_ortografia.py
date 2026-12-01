"""Sistema ortográfico da Plau: os textos do site não usam travessão.

O travessão (—) e a meia-risca espaçada usada no lugar dele ( – ) ficam de fora.
A meia-risca sem espaço continua valendo em intervalos, como A–Z e 348–350.
Os arquivos de dados da fonte (glyph-catalog.json, keyboard-data.json) listam o
caractere do travessão como glifo da ELiS e não entram nesta checagem.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
DASH = re.compile(r'—|&mdash;|&#8212;|\\u2014|\s(–|&ndash;|&#8211;)\s')


def texts():
    dist = ROOT / 'dist'
    yield from sorted(dist.glob('*.html'))
    yield from sorted(dist.glob('*.js'))
    yield ROOT / 'i18n' / 'strings.json'


class SemTravessaoTest(unittest.TestCase):
    def test_textos_do_site_nao_usam_travessao(self):
        for path in texts():
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                text = path.read_text(encoding='utf-8')
                found = [text[max(0, m.start() - 40):m.end() + 40] for m in DASH.finditer(text)]
                self.assertEqual(found, [])


if __name__ == '__main__':
    unittest.main()
