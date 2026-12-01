import unittest
from bank_account import BankAccount


class TestBankAccount(unittest.TestCase):
    """Модульные тесты для класса BankAccount."""

    def setUp(self):
        # Создание нового счёта перед каждым тестом для изоляции состояния
        self.account = BankAccount("Смирнов В.К.", 1000.0)

    def test_initial_state(self):
        # Проверка корректной инициализации владельца и начального баланса
        self.assertEqual(self.account.owner, "Смирнов В.К.")
        self.assertEqual(self.account.get_balance(), 1000.0)
        self.assertEqual(self.account.get_history(), [])

    def test_invalid_initialization(self):
        # Проверка ошибок при пустом имени или отрицательном балансе
        with self.assertRaises(ValueError):
            BankAccount("   ", 100.0)
        with self.assertRaises(ValueError):
            BankAccount("Иванов И.И.", -50.0)

    def test_deposit(self):
        # Проверка пополнения счёта и фиксации операции в истории
        new_balance = self.account.deposit(500.0)
        self.assertEqual(new_balance, 1500.0)
        self.assertEqual(self.account.get_history(), ["+500.00"])

    def test_deposit_invalid_amount(self):
        # Проверка исключения при попытке пополнить счёт на 0 или отрицательную сумму
        with self.assertRaises(ValueError):
            self.account.deposit(0)
        with self.assertRaises(ValueError):
            self.account.deposit(-100.0)

    def test_withdraw(self):
        # Проверка корректного снятия средств
        new_balance = self.account.withdraw(350.0)
        self.assertEqual(new_balance, 650.0)
        self.assertEqual(self.account.get_history(), ["-350.00"])

    def test_withdraw_insufficient_funds(self):
        # Проверка исключения при снятии суммы, превышающей баланс
        with self.assertRaises(ValueError) as context:
            self.account.withdraw(1500.0)
        self.assertEqual(str(context.exception), "Недостаточно средств на счёте")

    def test_transfer(self):
        # Проверка перевода средств на другой счёт
        receiver = BankAccount("Петров П.П.", 200.0)
        self.account.transfer(receiver, 400.0)
        self.assertEqual(self.account.get_balance(), 600.0)
        self.assertEqual(receiver.get_balance(), 600.0)

    def test_transfer_to_self(self):
        # Проверка запрета перевода самому себе
        with self.assertRaises(ValueError):
            self.account.transfer(self.account, 100.0)


if __name__ == "__main__":
    unittest.main()
