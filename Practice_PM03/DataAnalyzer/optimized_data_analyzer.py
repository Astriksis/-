import numpy as np
from typing import Dict, List, Tuple
import json
from dataclasses import dataclass
from statistics import mean as stats_mean
import time
from functools import lru_cache


@dataclass
class AnalysisResult:
    mean: float
    median: float
    min_val: float
    max_val: float
    range_val: float
    variance: float
    std_dev: float
    outlier_percentage: float

    def to_dict(self) -> Dict[str, float]:
        return {
            "mean": self.mean,
            "median": self.median,
            "std_dev": self.std_dev,
            "variance": self.variance,
            "min": self.min_val,
            "max": self.max_val,
        }


class OptimizedDataAnalyzer:
    def __init__(self, data_size: int = 100, use_numpy: bool = True):
        if data_size <= 0:
            raise ValueError("Размер данных должен быть положительным числом")
        self.data_size = data_size
        self.use_numpy = use_numpy
        self.data = self._generate_data(data_size)

    @staticmethod
    def _generate_data(size: int) -> np.ndarray:
        rng = np.random.default_rng(42)
        return rng.integers(0, 1001, size=size)

    def calculate_statistics(self) -> AnalysisResult:
        if self.use_numpy:
            data = self.data
            mean_val = float(np.mean(data))
            median_val = float(np.median(data))
            min_val = float(np.min(data))
            max_val = float(np.max(data))
            variance_val = float(np.var(data))
            std_val = float(np.std(data))
        else:
            data_list = [int(x) for x in self.data]
            n = len(data_list)
            mean_val = stats_mean(data_list)
            sorted_data = sorted(data_list)
            mid = n // 2
            if n % 2 == 0:
                median_val = float((sorted_data[mid - 1] + sorted_data[mid]) / 2)
            else:
                median_val = float(sorted_data[mid])
            min_val = float(min(data_list))
            max_val = float(max(data_list))
            variance_val = float(sum((x - mean_val) ** 2 for x in data_list) / n)
            std_val = float(variance_val ** 0.5)

        range_val = max_val - min_val
        # процент выбросов вне диапазона mean ± 2*std
        threshold = 2 * std_val
        outliers = sum(1 for x in self.data if abs(float(x) - mean_val) > threshold)
        outlier_percentage = float(outliers / len(self.data) * 100)

        return AnalysisResult(
            mean=mean_val,
            median=median_val,
            min_val=min_val,
            max_val=max_val,
            range_val=range_val,
            variance=variance_val,
            std_dev=std_val,
            outlier_percentage=outlier_percentage,
        )

    @staticmethod
    def _calculate_correlation(values1: Tuple[float, ...], values2: Tuple[float, ...]) -> float:
        v1 = tuple(float(x) for x in values1)
        v2 = tuple(float(x) for x in values2)
        arr1 = np.asarray(v1, dtype=float)
        arr2 = np.asarray(values2, dtype=float)
        if arr1.size < 2 or arr2.size < 2:
            return 0.0
        if arr1.std() == 0 or arr2.std() == 0:
            return 0.0
        return float(np.corrcoef(arr1, arr2)[0, 1])

    def _window(self, sample: np.ndarray, idx: int, half: int = 3) -> Tuple[float, ...]:
        n = len(sample)
        size = min(2 * half + 1, n)
        start = max(0, min(idx - half, n - size))
        end = start + size
        return tuple(float(x) for x in sample[start:end])

    def find_correlations(self, sample_size: int = 10) -> List[Dict]:
        if sample_size < 0:
            raise ValueError("Размер выборки не может быть отрицательным")
        if sample_size < 2 or sample_size >= len(self.data):
            return []

        sample = self.data[:sample_size]
        correlations: List[Dict] = []
        for i in range(len(sample) - 1):
            for j in range(i + 1, len(sample)):
                corr = self._calculate_correlation(
                    self._window(sample, i),
                    self._window(sample, j),
                )
                correlations.append(
                    {"pair": (int(sample[i]), int(sample[j])), "correlation": corr}
                )
        correlations.sort(key=lambda item: abs(item["correlation"]), reverse=True)
        return correlations[:10]

    def save_results(self, file_path: str) -> None:
        statistics = self.calculate_statistics()
        correlations = self.find_correlations()
        result = {
            "metadata": {
                "data_size": self.data_size,
                "use_numpy": self.use_numpy,
                "generated_at": time.strftime("%Y-%m-%d %H:%M:%S"),
            },
            "statistics": statistics.to_dict(),
            "top_correlations": correlations,
        }
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(result, file, ensure_ascii=False, indent=2)
