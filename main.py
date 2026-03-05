# main.py

def reminder(a, b):
    if b == 0:
        raise ValueError("На ноль делить нельзя")

    r = a % b

    return r


