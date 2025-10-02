import math
def square(side):
    area = side * side
    return math.ceil(area) if not side.is_integer() else area
side_length = 3
area_result = square(side_length)
print(f"Площадь квадрата со стороной {side_length}: {area_result}")