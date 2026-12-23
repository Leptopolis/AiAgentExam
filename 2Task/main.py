def calc():
    try:
        a = int(input())
    except ValueError:
        raise ValueError("a должно быть целым числом")

    try:
        b = int(input())
    except ValueError:
        raise ValueError("b должно быть целым числом")
    op = input()
    if op not in "+ - / *":
        print("Неизвестный оператор")
        return
    try:
        if op == "+":
            res = a + b
        elif op == "-":
            res = a - b
        elif op == "*":
            res = a * b
        else:
            if b == 0:
                raise ZeroDivisionError("деление на 0")
            res = a/b
        print(f"Результат: {res}")
    except ZeroDivisionError as e:
        print(f"ошибка: {e}")
    except Exception as e:
        print(f"неизвестная ошибка {e}")

def main():
    calc()

if __name__ == "__main__":
    main()