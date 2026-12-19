# The examiner. Tests P, I and D one by one, then together.

import unittest

from chart import draw
from main import settling_time
from pid import PID, simulate


# Bigger error, bigger push.
class P(unittest.TestCase):
    def test_proportional(self):
        self.assertAlmostEqual(PID(2, 0, 0, -100, 100).update(10, 4, 0.1), 12)

    def test_limits(self):
        self.assertEqual(PID(2, 0, 0, -5, 5).update(10, 0, 0.1), 5)
        self.assertEqual(PID(2, 0, 0, -5, 5).update(-10, 0, 0.1), -5)

    def test_bad_time(self):
        for dt in (0, -1):
            with self.assertRaises(ValueError):
                PID(1, 0, 0, -1, 1).update(1, 0, dt)


# Small errors add up, but not forever.
class I(unittest.TestCase):
    def test_integral_grows(self):
        p = PID(0, 1, 0, -100, 100)
        self.assertAlmostEqual(p.update(10, 0, 0.5), 5)
        self.assertAlmostEqual(p.update(10, 0, 0.5), 10)

    def test_no_windup(self):
        p = PID(1, 1, 0, -5, 5)
        for _ in range(1000):  # the motor is blocked for a long time
            p.update(10, 0, 0.1)
        outputs = [p.update(10, 12, 0.1) for _ in range(20)]  # now it is past the target
        self.assertLess(outputs[-1], 5)


# Brakes before it is too late.
class D(unittest.TestCase):
    def test_first_call_has_no_derivative(self):
        self.assertAlmostEqual(PID(0, 0, 1, -100, 100).update(10, 0, 0.1), 0)

    def test_brakes_when_approaching(self):
        p = PID(0, 0, 1, -100, 100)
        p.update(10, 0, 0.1)
        self.assertAlmostEqual(p.update(10, 1, 0.1), -10)


# Does the motor really get there?
class Simulation(unittest.TestCase):
    def test_p_alone_stops_short(self):
        x = simulate(PID(4, 0, 0, -100, 100), 10, 10)
        self.assertEqual(len(x), 1000)
        self.assertAlmostEqual(x[-1], 8, places=2)  # P needs an error to push, so it stays below 10

    def test_integral_removes_the_error(self):
        self.assertAlmostEqual(simulate(PID(4, 3, 0, -100, 100), 10, 20)[-1], 10, places=2)


# The small things around the simulation.
class ChartAndTime(unittest.TestCase):
    def test_settling_time(self):
        self.assertAlmostEqual(settling_time([0, 5, 10, 10], 10, 4), 2)
        self.assertIsNone(settling_time([0, 5], 10, 2))
        self.assertEqual(settling_time([10, 10], 10, 2), 0)

    def test_chart_size(self):
        for values, target in (([0, 1, 2], 2), ([0, 0], 0), ([0, -5, 3], -2)):
            rows = draw(values, target, width=20, height=8).splitlines()
            self.assertEqual((len(rows), {len(r) for r in rows}), (8, {30}))


if __name__ == "__main__":
    unittest.main()
