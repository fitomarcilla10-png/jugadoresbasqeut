from pathlib import Path
import json
import unittest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

class PlayerAppTests(unittest.TestCase):
    def test_public_player_menu(self):
        app = AppTest.from_file(str(ROOT/'app.py')).run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.radio[0].options, ['Mi entrenamiento', 'Recursos', 'Compartir / QR'])
        self.assertEqual(len(app.get('iframe')), 1)
        app.radio[0].set_value('Recursos').run()
        self.assertEqual(len(app.get('download_button')), 6)
        app.radio[0].set_value('Compartir / QR').run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(app.selectbox[0].value, 'U11')
        self.assertEqual(app.selectbox[1].options, ['Formación', 'Ejercicios por técnica', 'Videos', 'Planilla de cancha'])

    def test_advanced_link(self):
        app = AppTest.from_file(str(ROOT/'app.py'))
        app.query_params.update(programa='alto_rendimiento', etapa='Mayores', panel='porcentajes')
        app.run()
        self.assertEqual(len(app.exception), 0)
        self.assertEqual(len(app.get('iframe')), 1)

    def test_no_coach_files_or_private_links(self):
        names=[p.name for p in ROOT.rglob('*') if p.is_file()]
        self.assertNotIn('entrenador.html', names)
        self.assertNotIn('sesiones_2027_v2.json', names)
        self.assertFalse((ROOT/'.streamlit/secrets.toml').exists())
        for p in list((ROOT/'assets').glob('*.html'))+list((ROOT/'docs').glob('*.html')):
            text=p.read_text(encoding='utf-8')
            for forbidden in ['season27-U11-', 'drive.google.com', 'docs.google.com']:
                self.assertNotIn(forbidden, text)
        manifest=json.loads((ROOT/'docs/manifest.webmanifest').read_text())
        self.assertEqual(manifest['display'], 'standalone')
        for icon in manifest['icons']:
            self.assertTrue((ROOT/'docs'/icon['src']).exists())

if __name__=='__main__':
    unittest.main()
