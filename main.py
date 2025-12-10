class Shape:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def calculate_volume(self):
        return self.a * self.b * self.c

    def __str__(self):
        return f"Фигура: {self.a} * {self.b} * {self.c}"

    def __add__(self, other):
        #принадлежит ли объект указанному классу или одному из его подклассов.
        if isinstance(other, Shape):
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, 2)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        elif isinstance(other, ShapeArray):
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, other.count + 1)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        else:
            raise TypeError("Можно складывать только объекты Shape или ShapeArray")


class HollowShape(Shape):
    def __init__(self, a, b, c, d):
        super().__init__(a, b, c)
        self.d = d

    def calculate_net_volume(self):
        return self.calculate_volume() - (self.a - self.d) * (self.b - self.d) * (self.c - self.d)

    def __str__(self):
        return f"Полое тело: {self.a} * {self.b} * {self.c}, толщина стенки: {self.d}"

    def __add__(self, other):
        """Перегрузка оператора сложения для полого тела."""
        if isinstance(other, HollowShape):
            # Для двух полых тел проверяем и толщину стенок
            if (self.a == other.a and self.b == other.b and
                    self.c == other.c and self.d == other.d):
                return ShapeArray(self.a, self.b, self.c, 2)
            else:
                raise ValueError("Нельзя сложить полые тела разных размеров или разной толщины стенок")
        elif isinstance(other, Shape):
            # Для полого тела и обычной фигуры проверяем только размеры
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, 2)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        elif isinstance(other, ShapeArray):
            # Для полого тела и массива
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, other.count + 1)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        else:
            raise TypeError("Можно складывать только объекты Shape или ShapeArray")


class ShapeArray(Shape):
    def __init__(self, a, b, c, count):
        super().__init__(a, b, c)
        self.count = count

    def calculate_total_volume(self):
        return self.calculate_volume() * self.count

    def __str__(self):
        return f"Массив фигур: {self.count} шт. размером {self.a} * {self.b} * {self.c}"

    def __add__(self, other):
        """Перегрузка оператора сложения для массива фигур."""
        if isinstance(other, HollowShape):
            # Массив + полое тело
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, self.count + 1)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        elif isinstance(other, Shape):
            # Массив + обычная фигура
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, self.count + 1)
            else:
                raise ValueError("Нельзя сложить фигуры разных размеров")
        elif isinstance(other, ShapeArray):
            # Массив + другой массив
            if self.a == other.a and self.b == other.b and self.c == other.c:
                return ShapeArray(self.a, self.b, self.c, self.count + other.count)
            else:
                raise ValueError("Нельзя сложить массивы фигур разных размеров")
        else:
            raise TypeError("Можно складывать только объекты Shape или ShapeArray")


if __name__ == "__main__":
    shape1 = Shape(5, 3, 2)
    print(f"{shape1}")
    print(f"Объём: {shape1.calculate_volume()}")
    print()

    hollow_shape = HollowShape(8, 6, 4, 1)
    print(f"{hollow_shape}")
    print(f"Полный объём: {hollow_shape.calculate_volume()}")
    print(f"Объём за вычетом пустоты: {hollow_shape.calculate_net_volume()}")
    print()

    shape_array = ShapeArray(2, 2, 2, 5)
    print(f"{shape_array}")
    print(f"Объём одной фигуры: {shape_array.calculate_volume()}")
    print(f"Суммарный объём массива: {shape_array.calculate_total_volume()}")
    print()

    print("=== Демонстрация сложения ===")

    array1 = ShapeArray(2, 2, 2, 3)
    array2 = ShapeArray(2, 2, 2, 2)
    result = array1 + array2
    print(f"array1 + array2 = {result}")
    print(f"Суммарный объём: {result.calculate_total_volume()}")
    print()

    shape2 = Shape(3, 3, 3)
    shape3 = Shape(3, 3, 3)
    try:
        result2 = shape2 + shape3
        print(f"shape2 + shape3 = {result2}")
    except ValueError as e:
        print(f"Ошибка: {e}")
    print()
    shapes = [Shape(3, 4, 5), HollowShape(6, 5, 4, 0.5), ShapeArray(1, 1, 1, 10)]

    for i, shape in enumerate(shapes, 1):
        print(f"Фигура {i}: {shape}")
        print(f"Объём: {shape.calculate_volume()}")
        if isinstance(shape, HollowShape):
            print(f"Чистый объём: {shape.calculate_net_volume()}")
        elif isinstance(shape, ShapeArray):
            print(f"Всего фигур: {shape.count}")
        print()