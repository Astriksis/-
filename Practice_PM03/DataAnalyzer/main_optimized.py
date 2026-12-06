from optimized_data_analyzer import OptimizedDataAnalyzer


def main():
    print("Запуск программы OptimizedDataAnalyzer")
    print("-" * 50)

    analyzer = OptimizedDataAnalyzer(data_size=100)
    print(f"Размер данных: {analyzer.data_size}")
    print(f"Сгенерировано значений: {len(analyzer.data)}")

    statistics = analyzer.calculate_statistics()
    print("\nСтатистические показатели:")
    print(statistics.to_dict())

    correlations = analyzer.find_correlations(sample_size=10)
    print(f"\nНайдено пар с корреляцией: {len(correlations)}")
    for item in correlations[:5]:
        print(item)

    file_path = "results.json"
    analyzer.save_results(file_path)
    print(f"\nРезультаты сохранены в файл: {file_path}")
    print("-" * 50)
    print("Программа выполнена успешно.")


if __name__ == "__main__":
    main()
