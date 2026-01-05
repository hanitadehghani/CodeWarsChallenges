def generate_shape(n):
    shape = ''
    for i in range(n):
        shape += '*'
        for j in range(n-1):
            shape += '*'
        shape += '\n'
    return shape.strip()
print(generate_shape(3))
