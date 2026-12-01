import io
import unittest
from unittest.mock import patch
import main


class TestGraphCoverageMain(unittest.TestCase):
    """Тестовые случаи для полного покрытия графа потока управления main.py."""

    def _run_solve(self, input_lines):
        """Вспомогательный запуск solve() с подменой stdin и захватом stdout/SystemExit."""
        fake_stdin = io.StringIO("\n".join(input_lines) + "\n")
        fake_stdout = io.StringIO()
        exit_code = 0
        with patch("sys.stdin", fake_stdin), patch("sys.stdout", fake_stdout):
            try:
                main.solve()
            except SystemExit as exc:
                exit_code = exc.code if isinstance(exc.code, int) else 1
        return exit_code, fake_stdout.getvalue()

    def test_tc1_non_numeric_k(self):
        """TC-1 (Путь [1, 6, 8]): нечисловой ввод K -> ValueError -> Ошибка ввода."""
        code, output = self._run_solve(["abc", "12", "34"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", output)

    def test_tc2_zero_k(self):
        """TC-2 (Путь [1, 2, 6, 8]): граничное значение K = 0 -> Ошибка ввода."""
        code, output = self._run_solve(["0", "12", "34"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", output)

    def test_tc3_negative_k(self):
        """TC-3 (Путь [1, 2, 6, 8]): отрицательное значение K = -5 -> Ошибка ввода."""
        code, output = self._run_solve(["-5", "12", "34"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", output)

    def test_tc4_empty_operands(self):
        """TC-4 (Путь [1, 2, 3, 6, 8]): пустые строки A и B -> Ошибка ввода."""
        code, output = self._run_solve(["2", "", ""])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", output)

    def test_tc5_invalid_chars_in_operands(self):
        """TC-5 (Путь [1, 2, 3, 6, 8]): недопустимые символы в A ('12a') -> Ошибка ввода."""
        code, output = self._run_solve(["2", "12a", "5"])
        self.assertEqual(code, 1)
        self.assertIn("Ошибка ввода", output)

    def test_tc6_all_zeros_result(self):
        """TC-6 (Путь [1, 2, 3, 4, 5, 7, 8]): нулевые операнды A='000', B='000' -> '0'."""
        code, output = self._run_solve(["3", "000", "000"])
        self.assertEqual(code, 0)
        self.assertIn("Результат: 0", output)

    def test_tc7_standard_different_lengths(self):
        """TC-7 (Путь [1, 2, 3, 4, 7, 8]): числа разной длины A='123', B='45' -> '168'."""
        code, output = self._run_solve(["3", "123", "45"])
        self.assertEqual(code, 0)
        self.assertIn("Результат: 168", output)

    def test_tc8_carry_free_large_digits(self):
        """TC-8 (Путь [1, 2, 3, 4, 7, 8]): сумма разрядов >= 10, A='99', B='99' -> '1818'."""
        code, output = self._run_solve(["2", "99", "99"])
        self.assertEqual(code, 0)
        self.assertIn("Результат: 1818", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
