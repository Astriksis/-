import random

def calculate_statistics(numbers):
    if not numbers:
        raise ValueError("Список пуст")

    total = 0

    for number in numbers:
        total += number

    average = total / len(numbers)

    minimum = numbers[0]
    for number in numbers:
        if number < minimum:
            minimum = number

    maximum = numbers[0]
    for number in numbers:
        if number > maximum:
            maximum = number

    variance_sum = 0

    for number in numbers:
        variance_sum += (number - average) ** 2

    variance = variance_sum / len(numbers)

    return {
        "average": average,
        "minimum": minimum,
        "maximum": maximum,
        "variance": variance
    }


def count_frequencies(numbers):
    if not numbers:
        raise ValueError("Список пуст")

    result = {}

    for number in numbers:
        count = 0

        for other in numbers:
            if number == other:
                count += 1

        result[number] = count

    return result


def main():
    random.seed(42)

    numbers = [
        random.randint(1, 500)
        for _ in range(3000)
    ]

    print("Анализ числовых данных")

    statistics = calculate_statistics(numbers)
    frequencies = count_frequencies(numbers)

    print("Статистика:", statistics)
    print("Количество уникальных чисел:", len(frequencies))

if __name__ == "__main__":
    main()
