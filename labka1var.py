def rashala(a, b, c, d, f):
    if f < 0 :
        print(f'Вот ваш пример : ({a}+{b}/{c}-{d}) + {f}**0.5')
        raise ValueError("Под корнем положительно число должно быть")
    if c == d :
        print(f'Вот ваш пример : ({a}+{b}/{c}-{d}) + {f}**0.5')
        raise ZeroDivisionError("На ноль делить нельзя")
    
    y = (a + b)/(c - d) + f**0.5
    print(f'Вот ваш пример : ({a}+{b}/{c}-{d}) + {f}**0.5')

    return print(f'Вот решение вашего примерчика :{y}')

tests = [
    (1, 1, 2, 1, 1),
    (0.1, 2, 1, 1, 0.0000001),
    (-1, -1, -1, 1, -2),
    (-1, -1, -1, 1, 2)
]

for args in tests:
    try:
        rashala(*args)
    except ValueError as z:
        print(f'У Вас ошибка такого типа : {z}')
    except Exception as z:
        print(f'У Вас ошибка такого типа : {z}')
    except ZeroDivisionError as z:
        print(f'У Вас ошибка такого типа : {z}')

