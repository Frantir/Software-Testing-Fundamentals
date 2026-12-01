import math
import unittest
from shape_area import ShapeArea


class TestShapeArea(unittest.TestCase):
    """Модульные тесты для класса ShapeArea."""

    def test_rectangle_area(self):
        # Проверка вычисления площади прямоугольника (целые и дробные стороны)
        self.assertEqual(ShapeArea.rectangle_area(5, 4), 20)
        self.assertAlmostEqual(ShapeArea.rectangle_area(2.5, 3.2), 8.0, places=5)

    def test_rectangle_invalid_sides(self):
        # Проверка выброса исключения при нулевой или отрицательной стороне
        with self.assertRaises(ValueError):
            ShapeArea.rectangle_area(0, 5)
        with self.assertRaises(ValueError):
            ShapeArea.rectangle_area(5, -3)

    def test_circle_area(self):
        # Проверка площади круга с учетом точности числа Пи
        self.assertAlmostEqual(ShapeArea.circle_area(3), math.pi * 9, places=5)
        self.assertAlmostEqual(ShapeArea.circle_area(1), math.pi, places=5)

    def test_circle_invalid_radius(self):
        # Проверка выброса исключения при некорректном радиусе
        with self.assertRaises(ValueError):
            ShapeArea.circle_area(0)
        with self.assertRaises(ValueError):
            ShapeArea.circle_area(-2.5)

    def test_triangle_area_heron(self):
        # Проверка площади египетского (3-4-5) и произвольного треугольника
        self.assertAlmostEqual(ShapeArea.triangle_area(3, 4, 5), 6.0, places=5)
        self.assertAlmostEqual(ShapeArea.triangle_area(5, 6, 7), 14.69694, places=5)

    def test_triangle_invalid_sides_and_inequality(self):
        # Проверка отрицательных сторон и нарушения неравенства треугольника
        with self.assertRaises(ValueError):
            ShapeArea.triangle_area(-3, 4, 5)
        with self.assertRaises(ValueError):
            ShapeArea.triangle_area(1, 2, 10)


if __name__ == "__main__":
    unittest.main()
