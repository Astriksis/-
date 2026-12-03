import random
import timeit

import main_before
import main


sizes = [100, 1000, 3000]

print("Сравнение скорости выполнения")
print("-" * 65)
print("Размер | До оптимизации | После оптимизации")
print("-" * 65)

for size in sizes:

    random.seed(42)

    numbers = [
        random.randint(1, 500)
        for _ in range(size)
    ]

    old_time = min(timeit.repeat(
        lambda: main_before.count_frequencies(numbers),
        repeat=3,
        number=1
    ))

    new_time = min(timeit.repeat(
        lambda: main.count_frequencies(numbers),
        repeat=3,
        number=1
    ))

    print(
        f"{size:6} | "
        f"{old_time:.6f} сек. | "
        f"{new_time:.6f} сек."
    )
