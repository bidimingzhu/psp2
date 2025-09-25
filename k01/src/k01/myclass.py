class Frac():
    def __init__(self, a: int, b: int):
        if b == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")
        g = self.gcd(a, b)
        if b < 0:
            a, b = -a, -b
        self.num = a // g
        self.den = b // g

    def __str__(self):
        return f'({self.num}/{self.den})'
    

    def gcd(self, p, q):
        while q != 0:
             p, q = q, p % q
        return p

    def __add__(self, other):
        a = self.num * other.den + other.num * self.den
        b = self.den * other.den
        return Frac(a, b)

    def __sub__(self, other):
        a = self.num * other.den - other.num * self.den
        b = self.den * other.den
        return Frac(a, b)

    def __mul__(self, other):
        return Frac(self.num * other.num, self.den * other.den)

    def __truediv__(self, other):
        if other.num == 0:
            raise ZeroDivisionError("Division by zero.")
        return Frac(self.num * other.den, self.den * other.num)