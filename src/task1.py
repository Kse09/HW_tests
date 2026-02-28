"""
Задача 1 из тренажера 'Площадь и периметр прямоугольника'
"""
def perimeter_of_rectangle(side1, side2):
    return 2 * (side1 + side2)

def area_of_rectangle(side1, side2):
    return side1 * side2

"""
Задача 2 из тренажера   «Проверка логина и пароля»
"""
def check_auth(login: str, password: str):

    if login == "admin" and password == "password":
        result = "Добро пожаловать"
    else:
        result = "Доступ ограничен"

    return result

"""
Задача 3 из тренажера  «Определяем тип треугольника»
"""

def check_triangle(side1: int, side2: int, side3: int):
    if side1 <= 0 or side2 <= 0 or side3 <= 0 or (side1 + side2) <= side3 or (side1 + side3) <= side2 or (side2 + side3) <= side1:
        result = "Треугольник не существует"
    elif side1 == side2 == side3:
        result = "Равносторонний треугольник"
    elif (side1 == side2 and side1 != side3) or (side2 == side3 and side2 != side1) or (side1 == side3 and side1 != side2):
        result = "Равнобедренный треугольник"
    else:
        result = "Разносторонний треугольник"
    return result