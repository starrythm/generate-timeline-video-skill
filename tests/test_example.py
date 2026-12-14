"""End-to-end run of the checked-in pic2gif example."""
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'examples/bouncing-ball'
spec = importlib.util.spec_from_file_location('example_core', ROOT / 'pic2gif/scripts/still_gif.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
review = core.gif_review


@unittest.skipUnless(shutil.which('ffmpeg'), 'FFmpeg is required')
class BouncingBallExample(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / 'project'
        self.project.mkdir()
        shutil.copy(EXAMPLE / 'gif.json', self.project)
        shutil.copytree(EXAMPLE / 'images', self.project / 'images')
        self.manifest = self.project / 'gif.json'

    def test_plan_render_review_and_publish(self):
        data = core.load_manifest(self.manifest)
        self.assertTrue(review.plan_check(data)['valid'])
        preview = self.project / 'preview.gif'
        report = core.render(self.manifest, preview)
        self.assertEqual(report['durations_ms'], [100] * 8)
        self.assertEqual(report['loop_count'], 0)

        directory = self.project / 'review-001'
        review.inspect(self.manifest, preview, directory, core.api())
        self.assertEqual(review.review_status(directory, core.api())['status'], 'pending')

        # Apply the recorded reviewer input; the measured values must still satisfy the plan.
        record = json.loads((EXAMPLE / 'review-record.json').read_text(encoding='utf-8'))
        path = directory / 'review.json'
        fresh = json.loads(path.read_text(encoding='utf-8'))
        self.assertEqual(set(record['checks']), set(fresh['checks']))
        fresh.update(record)
        path.write_text(json.dumps(fresh, ensure_ascii=False), encoding='utf-8')
        status = review.review_status(directory, core.api())
        self.assertEqual(status['status'], 'pass', status)

        final = self.project / 'delivery/final.gif'
        published = review.publish(directory, final, False, core.api())
        self.assertEqual(published['delivery_status'], 'published')
        self.assertLessEqual(final.stat().st_size, data['plan']['max_bytes'])

    def test_checked_in_gif_matches_the_manifest(self):
        data = core.load_manifest(EXAMPLE / 'gif.json')
        report = core.verify(EXAMPLE / 'final.gif', data, shutil.which('ffmpeg'), 300)
        self.assertEqual(report['technical_status'], 'pass')


if __name__ == '__main__':
    unittest.main()
