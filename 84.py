def generate_shape(n: int) -> str:
    return '\n'.join(['+' * n] * n)
print(generate_shape(3))