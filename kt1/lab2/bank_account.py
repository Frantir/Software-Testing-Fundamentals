from typing import List


class BankAccount:
    """Класс, моделирующий банковский счёт с журналом операций."""

    def __init__(self, owner: str, initial_balance: float = 0.0):
        """Инициализация счёта владельца с начальным балансом."""
        if not owner or not owner.strip():
            raise ValueError("Имя владельца счёта не может быть пустым")
        if initial_balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным")

        self.owner = owner.strip()
        self._balance = float(initial_balance)
        self._history: List[str] = []

    def deposit(self, amount: float) -> float:
        """Пополнение счёта на положительную сумму."""
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть больше нуля")
        self._balance += amount
        self._history.append(f"+{amount:.2f}")
        return self._balance

    def withdraw(self, amount: float) -> float:
        """Снятие средств со счёта при наличии достаточного баланса."""
        if amount <= 0:
            raise ValueError("Сумма снятия должна быть больше нуля")
        if amount > self._balance:
            raise ValueError("Недостаточно средств на счёте")
        self._balance -= amount
        self._history.append(f"-{amount:.2f}")
        return self._balance

    def transfer(self, target: "BankAccount", amount: float) -> None:
        """Перевод средств на другой банковский счёт."""
        if not isinstance(target, BankAccount):
            raise TypeError("Получатель должен быть объектом BankAccount")
        if target is self:
            raise ValueError("Нельзя выполнить перевод на тот же счёт")
        self.withdraw(amount)
        target.deposit(amount)

    def get_balance(self) -> float:
        """Возврат текущего баланса счёта."""
        return self._balance

    def get_history(self) -> List[str]:
        """Возврат копии истории операций по счёту."""
        return list(self._history)
