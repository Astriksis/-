import random
import statistics

def calculate_statistics(numbers):
    if not numbers:
        raise ValueError("Список пуст")
    
    # Используем встроенные функции вместо отдельных циклов
    total = sum(numbers)
    average = total / len(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    
    # Используем pvariance для вычисления дисперсии
    variance = statistics.pvariance(numbers)
    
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
    statistics_result = calculate_statistics(numbers)
    frequencies = count_frequencies(numbers)
    print("Статистика:", statistics_result)
    print("Количество уникальных чисел:", len(frequencies))

if __name__ == "__main__":
    main()