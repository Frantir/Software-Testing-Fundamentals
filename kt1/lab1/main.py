import sys


def solve():
    """Поразрядное сложение двух неотрицательных чисел без переноса."""
    try:
        k_raw = input("Введите K: ").strip()
        k = int(k_raw)
        if k <= 0:
            print("Ошибка ввода")
            sys.exit(1)

        a = input("Введите A: ").strip()
        b = input("Введите B: ").strip()
    except (ValueError, EOFError):
        print("Ошибка ввода")
        sys.exit(1)

    # Проверка, что A и B не пусты и содержат только десятичные цифры
    if (
        not a
        or not b
        or not (a.isascii() and a.isdigit())
        or not (b.isascii() and b.isdigit())
    ):
        print("Ошибка ввода")
        sys.exit(1)

    # Выравнивание длин строк (дополняем нулями слева)
    max_len = max(len(a), len(b))
    a = a.zfill(max_len)
    b = b.zfill(max_len)

    # Поразрядное сложение без переноса
    result_digits = []
    for i in range(max_len):
        sum_digits = int(a[i]) + int(b[i])
        result_digits.append(str(sum_digits))

    # Сборка результата и удаление ведущих нулей
    final_result = "".join(result_digits).lstrip("0") or "0"
    print(f"Результат: {final_result}")


if __name__ == "__main__":
    solve()
