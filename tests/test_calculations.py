import unittest
from cleanroomx import Room, pressure_cascade_check

class TestCleanroomX(unittest.TestCase):
    def test_airflow(self):
        r = Room('Test', 4, 3, 3, 20, 2, 15)
        self.assertEqual(r.volume_m3, 36)
        self.assertEqual(r.airflow_m3_h, 720)

    def test_pressure_order(self):
        a = Room('A', 1, 1, 1, 1, 0, 20)
        b = Room('B', 1, 1, 1, 1, 0, 10)
        self.assertTrue(pressure_cascade_check([a, b])[0]['positive_cascade'])

if __name__ == '__main__':
    unittest.main()