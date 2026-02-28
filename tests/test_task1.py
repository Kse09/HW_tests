import pytest
from src.task1 import perimeter_of_rectangle, area_of_rectangle, check_auth, check_triangle

def test_perimeter_of_rectangle():
    assert perimeter_of_rectangle(2, 3) == 10, 'Периметр посчитан неправильно'
    assert perimeter_of_rectangle(1000000, 2000000) == 6000000, 'Периметр посчитан неправильно'
def test_area_of_rectangle():
    assert area_of_rectangle(2, 3) == 6, 'Площадь посчитана неправильно'
    assert area_of_rectangle(5, 5) == 25, 'Площадь посчитана неправильно'


@pytest.mark.parametrize('login, password, expected_result', [
    ('admin', 'password', "Добро пожаловать"),
    ('adde', 'tgf4', "Доступ ограничен"),
    ('admin', 'wrong', "Доступ ограничен"),
    ('wrong', 'password', "Доступ ограничен")
])
def test_check_auth(login, password, expected_result):
    assert check_auth(login, password) == expected_result


@pytest.mark.parametrize('side1, side2, side3, expected_result', [
    (10, 10, 10, "Равносторонний треугольник"),
    (10, 20, 25, "Разносторонний треугольник"),
    (10, 20, 30, "Треугольник не существует"),
    (7, 7, 4, "Равнобедренный треугольник"),
    (4, 5, 6, "Разносторонний треугольник"),
    (0, 5, 5, "Треугольник не существует"),
    (-1, 5, 5, "Треугольник не существует")
])
def test_check_triangle(side1, side2, side3, expected_result):
    assert check_triangle(side1, side2, side3) == expected_result