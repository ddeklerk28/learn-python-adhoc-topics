def gen_values():
    yield 1
    yield 2
    yield 'stop'

generator = gen_values()
print(next(generator))
print(next(generator))
print(next(generator))

generator2 = gen_values()
for x in generator2:
    print(x)