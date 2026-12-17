
tests = [
    (119, 3, 952),
    (83, 5, 2656),
    (121, 3, 968),
    (-1, 3, -1),
    (167, 35, 1336),
]

import math
cands = {
    'a+b': lambda a, b: a + b,
    'a&b': lambda a, b: a & b,
    'a<<b': lambda a, b: (((a & 0xFFFFFFFF) << (b & 31)) | ((a & 0xFFFFFFFF) >> (32 - (b & 31))))& 0xFFFFFFFF,
    'max': max,
    'gcd': math.gcd,
    'a>>b': lambda a, b: (a & 0xFFFFFFFF) >> (b & 31),
    # добавляйте свои
}
for name, f in cands.items():
    print(name, [f(a, b) for a, b, r in tests], 'нужно', [r for a, b, r in tests])


