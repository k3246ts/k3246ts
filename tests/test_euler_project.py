"""Automated verification suite for all Project Euler solutions and utilities."""

import datetime
import importlib
from pathlib import Path
import subprocess
import sys
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from EulerProject.Common import (
    divisor_count,
    divisors,
    is_prime,
    lcm,
    primes_below,
    totient,
)

QUESTION_DIR = REPO_ROOT / "EulerProject" / "Question"

EXPECTED_ANSWERS = {
    "Q001": 233168,
    "Q002": 4613732,
    "Q003": 6857,
    "Q004": 906609,
    "Q005": 232792560,
    "Q006": 25164150,
    "Q007": 104743,
    "Q008": 23514624000,
    "Q009": 31875000,
    "Q010": 142913828922,
    "Q011": 70600674,
    "Q012": 76576500,
    "Q013": 5537376230,
    "Q014": 837799,
    "Q015": 137846528820,
    "Q016": 1366,
    "Q017": 21124,
    "Q018": 1074,
    "Q019": 171,
    "Q020": 648,
    "Q021": 31626,
    "Q1026": 445425571,
}


def load_question(name):
    return importlib.import_module(f"EulerProject.Question.{name}")


class TestMathUtils(unittest.TestCase):
    def test_is_prime_edge_cases(self):
        for non_prime in (-7, -1, 0, 1, 4, 6, 9, 15, 25, 49, 121):
            self.assertFalse(is_prime(non_prime), f"{non_prime} should not be prime")
        for prime in (2, 3, 5, 7, 11, 13, 97, 101, 9901, 104743):
            self.assertTrue(is_prime(prime), f"{prime} should be prime")

    def test_primes_below(self):
        self.assertEqual(primes_below(0), [])
        self.assertEqual(primes_below(2), [])
        self.assertEqual(primes_below(3), [2])
        self.assertEqual(primes_below(10), [2, 3, 5, 7])
        self.assertEqual(primes_below(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_lcm(self):
        self.assertEqual(lcm(0, 5), 0)
        self.assertEqual(lcm(12, 18), 36)
        self.assertIsInstance(lcm(12, 18), int)

    def test_divisors_and_count(self):
        self.assertEqual(divisors(1), [1])
        self.assertEqual(divisors(28), [1, 2, 4, 7, 14, 28])
        self.assertEqual(divisors(36), [1, 2, 3, 4, 6, 9, 12, 18, 36])
        for n in (1, 2, 12, 28, 36, 100, 360):
            self.assertEqual(divisor_count(n), len(divisors(n)))

    def test_totient(self):
        self.assertEqual(totient(1), 1)
        self.assertEqual(totient(9), 6)
        self.assertEqual(totient(10), 4)
        self.assertEqual(totient(101), 100)
        self.assertEqual(totient(9901), 9900)


class TestProblemAnswers(unittest.TestCase):
    def test_all_question_files_registered(self):
        discovered = sorted(p.stem for p in QUESTION_DIR.glob("Q*.py"))
        self.assertEqual(discovered, sorted(EXPECTED_ANSWERS.keys()))

    def test_all_solve_answers(self):
        for name, expected in EXPECTED_ANSWERS.items():
            with self.subTest(problem=name):
                module = load_question(name)
                result = module.solve()
                self.assertIsInstance(result, int)
                self.assertEqual(result, expected)


class TestProblemExamples(unittest.TestCase):
    def test_examples_and_regressions(self):
        self.assertEqual(load_question("Q001").solve(10), 23)
        self.assertEqual(load_question("Q002").solve(100), 44)
        # Regression: repeated prime factors (e.g. 12 = 2^2 * 3)
        self.assertEqual(load_question("Q003").solve(13195), 29)
        self.assertEqual(load_question("Q003").solve(12), 3)
        self.assertEqual(load_question("Q003").solve(2**10), 2)
        self.assertEqual(load_question("Q004").solve(2), 9009)
        self.assertEqual(load_question("Q005").solve(10), 2520)
        self.assertEqual(load_question("Q006").solve(10), 2640)
        self.assertEqual(load_question("Q007").solve(1), 2)
        self.assertEqual(load_question("Q007").solve(6), 13)
        self.assertEqual(load_question("Q008").solve(4), 5832)
        self.assertEqual(load_question("Q009").solve(12), 60)
        self.assertEqual(load_question("Q010").solve(10), 17)
        self.assertEqual(load_question("Q012").solve(5), 28)
        self.assertEqual(load_question("Q014").collatz_length(13), 10)
        self.assertEqual(load_question("Q015").solve(2, 2), 6)
        self.assertEqual(load_question("Q016").solve(15), 26)

        q17 = load_question("Q017")
        self.assertEqual(q17.solve(5), 19)
        self.assertEqual(len(q17.number_to_words(342)), 23)
        self.assertEqual(len(q17.number_to_words(115)), 20)

        q18 = load_question("Q018")
        self.assertEqual(q18.solve("3\n7 4\n2 4 6\n8 5 9 3"), 23)

        q19 = load_question("Q019")
        expected_sundays = sum(
            1
            for y in range(1901, 2001)
            for m in range(1, 13)
            if datetime.date(y, m, 1).weekday() == 6
        )
        self.assertEqual(q19.solve(), expected_sundays)
        with self.assertRaises(ValueError):
            q19.solve(1899, 2000)

        self.assertEqual(load_question("Q020").solve(10), 27)

        q21 = load_question("Q021")
        self.assertEqual(q21.proper_divisor_sums(300)[220], 284)
        self.assertEqual(q21.proper_divisor_sums(300)[284], 220)
        self.assertEqual(q21.solve(300), 504)

        q1026 = load_question("Q1026")
        self.assertEqual(q1026.solve(2, 5), 6)
        self.assertEqual(q1026.solve(3, 7), 240)
        self.assertEqual(q1026.solve(3, 35), 721174395)


class TestStandaloneCLI(unittest.TestCase):
    def test_every_script_runs_standalone(self):
        for name, expected in EXPECTED_ANSWERS.items():
            script = QUESTION_DIR / f"{name}.py"
            with self.subTest(script=script.name):
                proc = subprocess.run(
                    [sys.executable, str(script)],
                    capture_output=True,
                    text=True,
                    timeout=10,
                    check=False,
                )
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertEqual(proc.stdout.strip(), str(expected))


if __name__ == "__main__":
    unittest.main()
