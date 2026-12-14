import io
import unittest
from contextlib import redirect_stdout, redirect_stderr

from weights import estimate, main


class CommandTests(unittest.TestCase):
    def run_cli(self, *args):
        with redirect_stdout(io.StringIO()) as output:
            main(args)
        return output.getvalue()

    def test_local_copies_download_once(self):
        output = self.run_cli("--size-gb", "510", "--copies", "2",
                              "--mbps", "1000", "--free-gb", "800")
        self.assertIn("Shortfall: 220.00 GB", output)
        self.assertIn("01:08:00", output)

    def test_estimate_default(self):
        output = self.run_cli("27", "--free-gb", "20")
        self.assertIn("Remaining: 6.50 GB", output)

    def test_bad_arguments(self):
        for args in [[], ["27", "--size-gb", "10"], ["--size-gb", "10", "--bits", "4"],
                     ["27", "--mbps", "0"], ["27", "--free-gb", "nan"]]:
            with self.subTest(args=args), redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
                main(args)
            self.assertEqual(error.exception.code, 2)


class WeightTests(unittest.TestCase):
    def test_four_bit(self):
        self.assertEqual(estimate(27, 4), 13.5)

    def test_replicas(self):
        self.assertEqual(estimate(7.5, 16, 2), 30)

    def test_invalid_inputs(self):
        for args in [(0, 8), (-1, 4), (float("nan"), 4), (1, 5), (1, 4, 0)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate(*args)
