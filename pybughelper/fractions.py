class PyBug(Exception):
    pass

class Fraction:
  def __init__(self, num, den):
      if den == 0:
          raise PyBug('denominator cannot be 0')
      else:
          self.num = num
          self.den = den
  #
  def __str__(self):
    return '{}/{}'.format(self.num,self.den)

  def __int__(self):
    return int(self.convert_to_decimal())

  def check_type(self):
      if self.den == self.num:
          return 1
      elif self.num == 1:
          return 'unitary'
      elif self.num > self.den:
          return 'improper'
      elif self.num < self.den:
          return 'proper'
      elif self.den % 10 == 0:
          return 'percentage'
      else:
          return None

  def __float__(self):
    return self.convert_to_decimal()

  def __add__(self,other):
    new_num = self.num*other.den + other.num*self.den
    new_den = self.den*other.den

    return '{}/{}'.format(new_num,new_den)

  def __sub__(self, other):
    new_num = self.num*other.den - other.num*self.den
    new_den = self.den*other.den

    return '{}/{}'.format(new_num, new_den)

  def __mul__(self, other):
    new_num = self.num*other.num
    new_den = self.den*other.den

    return '{}/{}'.format(new_num, new_den)

  def __truediv__(self, other):
    new_num = self.num*other.den
    new_den = self.den*other.num

    return '{}/{}'.format(new_num,new_den)


  def __mod__(self, other):
    return self.convert_to_decimal() % other.convert_to_decimal()

  def __floordiv__(self, other):
    return int(self.convert_to_decimal() / other.convert_to_decimal())


  def convert_to_decimal(self):
    return self.num/self.den

  def __repr__(self):
    return f"Fraction({self.num}, {self.den})"

  def __hash__(self):
    return hash((self.num, self.den))

  def __eq__(self, other):
    other = self._to_fraction(other)
    if other is NotImplemented:
      return False
    return self.num == other.num and self.den == other.den

  def __ne__(self, other):
    if not self == other:
      return True
    else:
      return False

  def _to_fraction(self, other):
    if isinstance(other, Fraction):
      return other
    if isinstance(other, int):
      return Fraction(other, 1)
    return NotImplemented

  def __bool__(self):
    return self.num != 0

  def __lt__(self, other):
    return self.num * other.den < self.den * other.num

  def __le__(self, other):
    return self.num * other.den <= self.den * other.num

  def __gt__(self, other):
    return self.num * other.den > self.den * other.num

  def __ge__(self, other):
    return self.num * other.den >= self.den * other.num

  def __pow__(self, other):
    return self.convert_to_decimal ** other

  def __neg__(self, other):
    return self._to_fraction(-self.num, -self.den)

  def __pos__(self):
    return Fraction(self.num, self.den)

  def percent(self):
      return self.num / self.den * 100

  def __del__(self):
      self.num = None
      self.den = None
      self = None

