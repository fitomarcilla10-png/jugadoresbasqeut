from pathlib import Path
import json
import unittest
from urllib.parse import urlsplit
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
class LibraryTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/'assets/biblioteca_tecnica.json').read_text())
    def test_distinct_exercises_and_areas(self):
        rows=self.data['exercises']
        self.assertEqual(len(rows),64)
        self.assertEqual(len({r['id'] for r in rows}),64)
        self.assertEqual(len({r['title'] for r in rows}),64)
        self.assertEqual(set(Counter(r['area'] for r in rows).values()),{8})
        self.assertEqual(len(self.data['areas']),8)
        for r in rows:
            for key in ['how','cue','easier','progress','nohoop','solo','caution']:
                self.assertGreater(len(r[key]),15)
            self.assertIn('U17',r['stages'])
            self.assertIn('Mayores',r['stages'])
        triple=next(r for r in rows if r['id']=='LIB-T08')
        self.assertNotIn('U11',triple['stages'])
        self.assertNotIn('U13',triple['stages'])
    def test_video_catalogue(self):
        videos=self.data['videos']
        self.assertEqual(len(videos),10)
        self.assertEqual(len({v['url'] for v in videos}),10)
        for v in videos:
            self.assertIn(urlsplit(v['url']).hostname,['www.youtube.com','vimeo.com'])
            self.assertTrue(v['duration'])
            self.assertIn('sin revisión audiovisual completa',v['status'])
            self.assertTrue(v['focus'] and v['caution'])
            self.assertTrue(all(tag in self.data['areas'] for tag in v['tags']))
    def test_embedded_offline_build(self):
        for file in ['assets/jugadores.html','docs/index.html']:
            s=(ROOT/file).read_text()
            for token in ['const BIBLIOTECA=', 'LIB-M01','LIB-R08','VID-10','navExercises','navVideos']:
                self.assertIn(token,s)
        self.assertIn('biblioteca-v3',(ROOT/'docs/sw.js').read_text())
if __name__=='__main__':unittest.main()
