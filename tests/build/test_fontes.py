"""Tests for the ELiS font files the repository distributes and for the files an open font project carries."""
import pathlib
import re
import subprocess
import sys
import unittest
import zipfile

from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
VERSION = '2.005'
STYLES = ('Regular', 'Bold', 'Italic', 'BoldItalic')
TTF = [ROOT / 'fonts' / 'ttf' / f'ELiS-{s}.ttf' for s in STYLES]
WOFF2 = [ROOT / 'fonts' / 'webfonts' / f'ELiS26-{s}.woff2' for s in STYLES]
PACKAGE = ROOT / 'dist' / 'downloads' / f'ELiS-Libras {VERSION}.zip'
LICENSE_URL = 'https://openfontlicense.org'


def names(font):
    return {record.nameID: str(record) for record in font['name'].names if record.platformID == 3}


class FontFilesTest(unittest.TestCase):
    def test_every_style_ships_as_ttf_and_woff2(self):
        for path in TTF + WOFF2:
            with self.subTest(path=path.name):
                self.assertTrue(path.is_file())

    def test_fonts_carry_version_license_and_free_embedding(self):
        for path in TTF + WOFF2:
            with self.subTest(path=path.name):
                font = TTFont(path)
                table = names(font)
                self.assertAlmostEqual(font['head'].fontRevision, float(VERSION), places=3)
                self.assertEqual(table[5], f'Version {VERSION}')
                self.assertTrue(table[3].startswith(f'{VERSION};Plau;'))
                self.assertIn('Copyright', table[0])
                self.assertIn('Reserved Font Name "ELiS"', table[0])
                self.assertIn('SIL Open Font License, Version 1.1', table[13])
                self.assertEqual(table[14], LICENSE_URL)
                self.assertEqual(table[8], 'Plau')
                self.assertEqual(font['OS/2'].fsType, 0)

    def test_site_uses_the_same_webfonts_as_the_repository(self):
        for path in WOFF2:
            with self.subTest(path=path.name):
                self.assertEqual((ROOT / 'dist' / 'fonts' / path.name).read_bytes(), path.read_bytes())

    def test_download_package_matches_the_repository_files(self):
        with zipfile.ZipFile(PACKAGE) as package:
            for path in TTF:
                with self.subTest(path=path.name):
                    self.assertEqual(package.read(f'ELiS-26/{path.name}'), path.read_bytes())
            for path in WOFF2:
                with self.subTest(path=path.name):
                    self.assertEqual(package.read(f'ELiS-26/Site/{path.name}'), path.read_bytes())
            self.assertEqual(package.read('ELiS-26/OFL.txt'), (ROOT / 'OFL.txt').read_bytes())
            self.assertEqual(package.read('ELiS-26/README.md'), (ROOT / 'fonts' / 'README.md').read_bytes())
            self.assertIn(f'Versão {VERSION}', package.read('ELiS-26/README.md').decode('utf-8'))

    def test_package_script_reproduces_the_committed_package(self):
        before = PACKAGE.read_bytes()
        subprocess.run([sys.executable, str(ROOT / 'scripts' / 'pacote.py')], cwd=ROOT, check=True, capture_output=True)
        self.assertEqual(PACKAGE.read_bytes(), before)

    def test_only_the_current_package_is_kept_in_the_repository(self):
        packages = sorted(p.name for p in (ROOT / 'dist' / 'downloads').glob('*.zip'))
        self.assertEqual(packages, [PACKAGE.name])

    def test_pages_offer_the_current_package_and_version(self):
        for page in ('index.html', 'historia.html', 'sinal.html'):
            with self.subTest(page=page):
                html = (ROOT / 'dist' / page).read_text(encoding='utf-8')
                self.assertIn(f'downloads/ELiS-Libras%20{VERSION}.zip', html)
                self.assertNotRegex(html, r'2\.00[0-4]\b')


class OpenFontProjectTest(unittest.TestCase):
    def test_project_files_exist(self):
        for name in ('README.md', 'OFL.txt', 'FONTLOG.txt', 'AUTHORS.txt', 'CONTRIBUTORS.txt',
                     'CONTRIBUTING.md', 'CODE_OF_CONDUCT.md', 'SECURITY.md',
                     '.github/pull_request_template.md', '.github/dependabot.yml',
                     '.github/ISSUE_TEMPLATE/config.yml'):
            with self.subTest(name=name):
                self.assertTrue((ROOT / name).is_file())

    def test_fontlog_describes_the_current_version(self):
        self.assertIn(VERSION, (ROOT / 'FONTLOG.txt').read_text(encoding='utf-8'))

    def test_workflow_actions_are_pinned_to_a_commit(self):
        for workflow in (ROOT / '.github' / 'workflows').glob('*.yml'):
            for line in workflow.read_text(encoding='utf-8').splitlines():
                match = re.search(r'uses:\s*(\S+)', line)
                if match:
                    with self.subTest(workflow=workflow.name, action=match.group(1)):
                        self.assertRegex(match.group(1), r'@[0-9a-f]{40}$')


if __name__ == '__main__':
    unittest.main()
