def Frac_str(x: tuple[int, int]):
    return f'({x[0]/x[1]})'

def gcd(p: int , q: int):
    while q !=0:
        p, q = q, p % q
    return p

def Frac_reduce(a, b):
    if b == 0:
        raise ZeroDivisionError(f'Invalid representaion:{Frac_str((a, b))}')
    g = gcd(a, b)
    return(a // g, b // g)

def Frac_add(x: tuple[int, int], y: tuple[int, int]):
    a = x[0] * y[1] + y[0] * x[1]
    b = x[1] * y[1]
    return Frac_reduce(a, b)

def Frac_sub(x: tuple[int, int], y: tuple[int, int]):
    a = x[0] * y[1] - y[0] * x[1]
    b = x[1] * y[1]
    return Frac_reduce(a, b)

def Frac_mul(x: tuple[int, int], y: tuple[int, int]):
    a = x[0] * y[0]
    b = x[1] * y[1]
    return Frac_reduce(a, b)

def Frac_dev(x: tuple[int, int], y: tuple[int, int]):
    if y[0] == 0:
        raise ZeroDivisionError(f'Invalid representaion:{Frac_str((a, b))}')
    a = x[0] * y[1]
    b = x[1] * y[0]
    return Frac_reduce(a, b)