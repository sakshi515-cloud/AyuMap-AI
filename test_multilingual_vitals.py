import unittest
from engine.normalizer import clean_text, expand_acronyms_and_multilingual
from engine.vitals import assess_blood_pressure, assess_pulse, assess_temperature

class MultilingualAndVitalsTests(unittest.TestCase):
    def test_indian_script_synonyms_preserve_unicode_marks(self):
        samples = {
            'ਬੁਖ਼ਾਰ': 'jvara fever',
            'તાવ': 'jvara fever',
            'காய்ச்சல்': 'jvara fever',
            'ଜ୍ୱର': 'jvara fever',
        }
        for source, expected in samples.items():
            normalized = expand_acronyms_and_multilingual(source)
            self.assertIn(expected, normalized)
            self.assertEqual(clean_text(source), source)

    def test_bp_bands(self):
        self.assertEqual(assess_blood_pressure('85/55')['level'], 'low')
        self.assertEqual(assess_blood_pressure('120/80')['level'], 'normal')
        self.assertEqual(assess_blood_pressure('145/95')['level'], 'high')
        self.assertEqual(assess_blood_pressure('165/105')['label'], 'High – Grade 2 range')
        self.assertEqual(assess_blood_pressure('185/125')['level'], 'critical')

    def test_pulse_bands(self):
        self.assertEqual(assess_pulse(55)['level'], 'low')
        self.assertEqual(assess_pulse(75)['level'], 'normal')
        self.assertEqual(assess_pulse(110)['level'], 'high')

    def test_temperature_celsius_bands(self):
        self.assertEqual(assess_temperature(36.8)['level'], 'normal')
        self.assertEqual(assess_temperature(37.7)['level'], 'watch')
        self.assertEqual(assess_temperature(38.2)['level'], 'high')
        self.assertEqual(assess_temperature(39.5)['level'], 'critical')

if __name__ == '__main__':
    unittest.main()
