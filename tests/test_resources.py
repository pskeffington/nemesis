import unittest
from scripts.resources import evaluate


class Resources(unittest.TestCase):
    def setUp(self):
        self.data = {role: [dict(sample=f'{role}-{i}', conditions='fixture',
                                models_loaded=False, idle_seconds=300, total_kib=4096*1024,
                                available_kib=mib*1024, cpu_percent=8, gpu_mib=100,
                                temperature_c=41) for i, mib in enumerate([2047, 2048, 2600])]
                     for role in ('baseline', 'candidate')}

    def test_strict_budget(self):
        self.assertFalse(evaluate(self.data)['below_budget'])
        self.data['candidate'][1]['available_kib'] += 1024
        self.assertTrue(evaluate(self.data)['below_budget'])

    def test_invalid_comparisons(self):
        for key, value in [('idle_seconds', 299), ('models_loaded', True),
                           ('conditions', 'different'), ('sample', 'baseline-0'),
                           ('gpu_mib', -1)]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                evaluate({**self.data, 'candidate': [dict(self.data['candidate'][0],
                         **{key: value}), *self.data['candidate'][1:]]})
