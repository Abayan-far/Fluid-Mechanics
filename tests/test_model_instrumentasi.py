import sys
import unittest
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import model_instrumentasi as mi
from model_archimedes import hitung_model_1, hitung_model_2


class TestModelInstrumentasi(unittest.TestCase):
    def test_gaya_udara_ideal(self):
        h, t, fb = mi.data_fisika_model_1()
        _, _, _, _, tcal, _, _ = mi.simulasi_ideal_dan_kalibrasi()
        self.assertAlmostEqual(tcal[0], 5.295591, places=5)

    def test_gaya_apung_naik_lalu_konstan(self):
        h, t, fb = mi.data_fisika_model_1()
        self.assertTrue(np.all(np.diff(fb) >= -1e-12))
        self.assertTrue(np.allclose(fb[h >= mi.TINGGI], fb[h >= mi.TINGGI][0]))

    def test_zero_balance_removed_by_tare(self):
        h, before, after, offset = mi.simulasi_zero_balance()
        self.assertAlmostEqual(float(after[0]), float(mi.tegangan_jembatan(5.295591, mi.ParameterSensor())), places=5)
        self.assertAlmostEqual(offset, 0.0005)

    def test_sensitivitas_nominal(self):
        p = mi.ParameterSensor()
        self.assertAlmostEqual(p.sensitivitas_v_per_n, 0.001)
        self.assertAlmostEqual(float(mi.tegangan_jembatan(10.0, p)), 0.010)

    def test_signed_24_bit_endpoints(self):
        codes = mi.tegangan_ke_kode([mi.ADC_NEG_FS_V, mi.ADC_POS_FS_V])
        self.assertEqual(int(codes[0]), mi.ADC_MIN)
        self.assertEqual(int(codes[1]), mi.ADC_MAX)
        self.assertTrue(np.all((codes >= mi.ADC_MIN) & (codes <= mi.ADC_MAX)))

    def test_no_saturation_model_1(self):
        _, _, voltage, *_ = mi.simulasi_ideal_dan_kalibrasi()
        self.assertTrue(np.all(voltage < mi.ADC_POS_FS_V))
        self.assertTrue(np.all(voltage > mi.ADC_NEG_FS_V))

    def test_two_point_calibration_recovers_ideal(self):
        h, t, fb, before, after = mi.skenario_sebelum_sesudah_kalibrasi()
        np.testing.assert_allclose(after, t, atol=2e-5, rtol=0)

    def test_common_bias_cancels_in_buoyancy_difference(self):
        h, fb, fb_bias, *_ = mi.simulasi_bias_noise()
        np.testing.assert_allclose(fb_bias, fb, atol=1e-12, rtol=0)

    def test_common_mode_bias_cancels_for_full_series(self):
        h, t, fb = mi.data_fisika_model_1()
        bias = np.linspace(-0.10, 0.10, len(t))
        estimated = mi.estimasi_gaya_apung_dengan_bias(t[0], t, bias, bias)
        np.testing.assert_allclose(estimated, fb, atol=1e-12, rtol=0)
        np.testing.assert_allclose(mi.hitung_galat_bias(t[0], t, bias, bias), 0.0, atol=1e-12)

    def test_differential_bias_changes_buoyancy_estimate(self):
        h, t, fb = mi.data_fisika_model_1()
        bias_differential = 0.025  # asumsi skenario, bukan spesifikasi sensor
        estimated = mi.estimasi_gaya_apung_dengan_bias(t[0], t, 0.0, bias_differential)
        error = mi.hitung_galat_bias(t[0], t, 0.0, bias_differential)
        np.testing.assert_allclose(error, -bias_differential, atol=1e-12, rtol=0)
        np.testing.assert_allclose(estimated, fb - bias_differential, atol=1e-12, rtol=0)

    def test_reproducible_noise(self):
        a = mi.simulasi_bias_noise()[4]
        b = mi.simulasi_bias_noise()[4]
        np.testing.assert_array_equal(a, b)

    def test_common_mode_estimate_in_range(self):
        self.assertTrue(mi.validasi_common_mode())

    def test_old_physics_models_unchanged(self):
        d1 = hitung_model_1()
        d2 = hitung_model_2()
        self.assertAlmostEqual(float(d1['gaya_apung_N'][-1]), 1.95781333531, places=10)
        self.assertAlmostEqual(float(d1['tegangan_N'][-1]), 3.33777766469, places=10)
        self.assertAlmostEqual(float(d2['persentase_tercelup'][8]), 90.1616598561, places=8)


if __name__ == '__main__':
    unittest.main(verbosity=2)
