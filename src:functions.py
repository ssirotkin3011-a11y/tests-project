def summator(a, b):
    return a + b


def divider(a, b):
    if b == 0:
        raise ValueError("На ноль делить нельзя")
    return a / b


def format_name(name):
    return name.strip().title()