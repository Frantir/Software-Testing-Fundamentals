import math


class ShapeArea:
    """Класс для вычисления площадей геометрических примитивов."""

    @staticmethod
    def rectangle_area(width: float, height: float) -> float:
        """Вычисление площади прямоугольника по ширине и высоте."""
        if width <= 0 or height <= 0:
            raise ValueError("Стороны прямоугольника должны быть больше нуля")
        return width * height

    @staticmethod
    def circle_area(radius: float) -> float:
        """Вычисление площади круга по заданному радиусу."""
        if radius <= 0:
            raise ValueError("Радиус круга должен быть больше нуля")
        return math.pi * (radius ** 2)

    @staticmethod
    def triangle_area(a: float, b: float, c: float) -> float:
        """Вычисление площади произвольного треугольника по формуле Герона."""
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Стороны треугольника должны быть больше нуля")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Треугольник с такими сторонами не существует")

        p = (a + b + c) / 2.0
        return math.sqrt(p * (p - a) * (p - b) * (p - c))
