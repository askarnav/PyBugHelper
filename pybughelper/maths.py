class PyBug(Exception):
    pass

class Arithmetics:
    def __init__(self):
        self.calculations = {
            "+": self.add,
            "-": self.subtract,
            "*": self.multiply,
            "/": self.divide,
            "r": self.round_off,
        }


    def add(self, *numbers):
        output = 0
        for num in numbers:
            output += num
        return output

    def subtract(self, *numbers):
        output = numbers[0]
        for num in numbers:
            output -= num
        return output

    def multiply(self, *numbers):
        output = 1
        for num in numbers:
            output *= num
        return output

    def divide(self, number1, number2):
        return number1 / number2

    def round_off(self, x: float):
        if x - int(x) >= 0.5:
            return int(x) + 1
        else:
            return int(x)




import math

class Computer:
  def factorial(self, n):
    if n < 0:
        raise TypeError(f'Invalid Type NegativeInteger {n} for method self.factorial')
    result = 1
    while not n==0:
        result *= n
        n-=1
    return result

  def natural_sum(self, n):
    total = 0
    for i in range(n+1):
      total += i
    return total

  def check_prime(self, n):
    if n % 2 == 0:
      return False
    else:
      for i in range(1, n):
        if n % i == 0:
          return False
        else:
          continue
      return True

  def get_factors(self, n):
    return [i for i in range(1, n + 1) if n % i == 0]

  def get_prime_factors(self, n):
    prim_facs = []
    for i in self.get_factors(n):
      if self.check_prime(i):
        prim_facs.append(i)
      else:
        continue
    return prim_facs

  def check_coprime(self, n1, n2):
    if math.gcd(n1,n2) == 0:
      return True
    else:
      return False

  def get_table(self, n):
    for i in range(1,11):
      print(f'{n} x {i} = {n*i}')


import math

class RegularPolygon:
    def __init__(self, num_sides: int, side_length: float):
        if num_sides < 3:
            raise ValueError("A polygon must have at least 3 sides.")
        if side_length <= 0:
            raise ValueError("Side length must be greater than 0.")

        self.num_sides = num_sides
        self.side_length = side_length

    def area(self):
        return (self.num_sides * (self.side_length ** 2)) / (4 * math.tan(math.pi / self.num_sides))

    def perimeter(self):
        return self.num_sides * self.side_length

    def circumradius(self) -> float:
        """Distance from the center to any vertex."""
        return self.side_length / (2 * math.sin(math.pi / self.num_sides))

    def __str__(self):
        return f'<ObjectRegularPolygon.at.{id(self)}>'

    def __repr__(self):
        return f'{self.__str__()} \nPolygon-side_nums={self.num_sides},regular_length={self.side_length}'

