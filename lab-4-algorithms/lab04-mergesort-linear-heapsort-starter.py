#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ЛР 4. MergeSort, Counting, Radix и HeapSort: оценка производительности — стартовая заготовка.

Заготовка — это каркас, а не решение: заполните все TODO самостоятельно
в соответствии с КИМ-04 и правилами использования генеративного ИИ
(docs/ai-verification.md). QuickSort перенесите из собственной ЛР 3.

Запуск: python lab04-mergesort-linear-heapsort-starter.py --variant N
"""
from __future__ import annotations

import argparse
import math
import random
import statistics
import time
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# 1. Сортировки (реализуются вручную; sorted() используется только как эталон)
# ---------------------------------------------------------------------------


def merge(left: list, right: list, key) -> list:
    """Стабильное слияние двух отсортированных списков в новый список.

    Стабильность: при равенстве ключей элемент из left идёт раньше.
    Сложность: O(n), n = len(left) + len(right).
    """
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(a: list, key=lambda x: x) -> list:
    """MergeSort: возвращает новый отсортированный список. Сложность: O(n log n), память O(n)."""
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    return merge(merge_sort(a[:mid], key), merge_sort(a[mid:], key), key)


def counting_sort(a: list[int], key_max: int) -> list[int]:
    """Устойчивая сортировка подсчётом: ключи — целые из диапазона [0, key_max].

    Схема: массив счётчиков -> префиксные суммы -> расстановка с конца.
    Время и память: O(n + k), k = key_max + 1; при большом k теряет смысл.
    """
    count = [0] * (key_max + 1)
    for x in a:
        count[x] += 1
    for v in range(1, key_max + 1):
        count[v] += count[v - 1]
    result = [0] * len(a)
    for x in reversed(a):
        count[x] -= 1
        result[count[x]] = x
    return result


def radix_sort_lsd(a: list[int]) -> list[int]:
    """RadixSort LSD по десятичным разрядам, неотрицательные целые.

    Поверх устойчивой поразрядной counting-сортировки: от младшего разряда
    к старшему. Сложность: O(d * n), d — число разрядов; память O(n).
    """
    result = list(a)
    biggest = max(result, default=0)
    exp = 1
    while biggest // exp > 0:
        count = [0] * 10
        for x in result:
            count[(x // exp) % 10] += 1
        for d in range(1, 10):
            count[d] += count[d - 1]
        out = [0] * len(result)
        for x in reversed(result):
            d = (x // exp) % 10
            count[d] -= 1
            out[count[d]] = x
        result = out
        exp *= 10
    return result


def sift_down(a: list[int], i: int, n: int) -> None:
    """Просейка вниз элемента i в куче a[0:n] (max-heap), на месте."""
    while True:
        left = 2 * i + 1
        if left >= n:
            return
        big = left
        if left + 1 < n and a[left + 1] > a[left]:
            big = left + 1
        if a[i] >= a[big]:
            return
        a[i], a[big] = a[big], a[i]
        i = big


def heap_sort(a: list[int]) -> None:
    """HeapSort in-place: сортирует список a на месте, без вспомогательного массива.

    Схема: построение max-кучи просейками вниз (снизу вверх, O(n)),
    затем обмен вершины с последним элементом и просейка. Сложность: O(n log n), память O(1).
    """
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        sift_down(a, i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(a, 0, end)


def quick_sort(a: list[int]) -> list[int]:
    """QuickSort с рандомизацией опорного элемента — перенести из своей ЛР 3.

    Версия с трёхсторонним разбиением: в данных много равных ключей.
    """
    a = list(a)
    stack = [(0, len(a))]
    while stack:
        lo, hi = stack.pop()
        while hi - lo > 1:
            pivot = a[random.randrange(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i < gt:
                if a[i] < pivot:
                    a[lt], a[i] = a[i], a[lt]
                    lt += 1
                    i += 1
                elif a[i] > pivot:
                    gt -= 1
                    a[i], a[gt] = a[gt], a[i]
                else:
                    i += 1
            if lt - lo < hi - gt:
                stack.append((gt, hi))
                hi = lt
            else:
                stack.append((lo, lt))
                lo = gt
    return a


# ---------------------------------------------------------------------------
# 2. Верификация: инварианты + сверка с эталоном sorted()
#    (шаги 1–3 методики docs/ai-verification.md)
# ---------------------------------------------------------------------------


def self_check() -> None:
    """Граничные и типовые случаи, стабильность, сверка с эталоном sorted()."""
    # Граничные случаи: пустой массив, один элемент, все элементы равны
    assert merge_sort([]) == []
    assert merge_sort([7]) == [7]
    assert merge_sort([5, 5, 5]) == [5, 5, 5]
    assert counting_sort([], key_max=10) == []
    assert radix_sort_lsd([0]) == [0]
    single = [42]
    heap_sort(single)
    assert single == [42]

    # Стабильность слияния: пары (ключ, порядковый номер); эталон sorted() стабилен,
    # поэтому при равных ключах порядок номеров обязан совпасть
    rng = random.Random(0)
    pairs = [(rng.randint(0, 5), i) for i in range(100)]
    assert merge_sort(pairs, key=lambda p: p[0]) == sorted(pairs, key=lambda p: p[0])

    # Случайные тесты: инвариант перестановки + сверка с эталоном
    for _ in range(200):
        a = [rng.randint(0, 999) for _ in range(rng.randint(0, 60))]
        expected = sorted(a)
        assert merge_sort(a) == expected
        assert counting_sort(a, key_max=999) == expected
        assert radix_sort_lsd(a) == expected
        buf = list(a)
        heap_sort(buf)
        assert buf == expected
        assert sorted(buf) == expected  # выход — перестановка входа
    print("self_check: OK")


# ---------------------------------------------------------------------------
# 3. Бенчмарк (методика — docs/reproducibility.md)
# ---------------------------------------------------------------------------

SIZES = [1_000, 3_000, 10_000, 30_000, 100_000]
REPEATS = 5
SMALL_KEY_MAX = 100        # узкий диапазон: counting уместен
WIDE_KEY_MAX = 10**9       # широкий диапазон: counting теряет смысл (обсудить в отчёте)


def make_datasets(rng: random.Random, n: int) -> dict[str, list[int]]:
    """Массивы разных распределений и диапазонов ключей для размера n."""
    almost = list(range(n))
    for _ in range(max(1, n // 100)):  # ~1 % случайных обменов
        i, j = rng.randrange(n), rng.randrange(n)
        almost[i], almost[j] = almost[j], almost[i]
    return {
        "random_wide": [rng.randint(0, WIDE_KEY_MAX) for _ in range(n)],
        "random_small": [rng.randint(0, SMALL_KEY_MAX) for _ in range(n)],
        "sorted": list(range(n)),
        "reversed": list(range(n, 0, -1)),
        "almost_sorted": almost,
    }


def bench(fn, data: list[int]) -> float:
    """Медиана времени fn на копии data по REPEATS запускам, с прогревом.

    Каждый запуск получает свежую копию: сортировка на месте не должна
    превращать последующие запуски в сортировку уже отсортированного массива.
    """
    fn(list(data))  # прогрев — не учитывается
    times = []
    for _ in range(REPEATS):
        buf = list(data)
        t0 = time.perf_counter()
        fn(buf)
        times.append(time.perf_counter() - t0)
    return statistics.median(times)


def run_benchmarks(seed: int) -> None:
    rng = random.Random(seed)
    algorithms = [
        ("merge_sort", merge_sort),
        ("counting_sort", lambda a: counting_sort(a, key_max=max(a, default=0))),
        ("radix_sort_lsd", radix_sort_lsd),
        ("heap_sort", heap_sort),
        ("quick_sort (ЛР 3)", quick_sort),
        ("sorted() (эталон)", sorted),
    ]
    times = {}
    for n in SIZES:
        datasets = make_datasets(rng, n)
        print(f"\nn = {n}:")
        for dist_name, data in datasets.items():
            print(f"  распределение {dist_name}:")
            for algo_name, fn in algorithms:
                if algo_name == "counting_sort" and dist_name == "random_wide":
                    # счётчики размера ~10^9 не помещаются в память — граница
                    # применимости counting; зафиксировать в таблице свойств
                    print(f"    {algo_name:>18}: пропуск (диапазон ключей)")
                    continue
                t = bench(fn, data)
                times.setdefault((dist_name, algo_name), []).append((n, t))
                print(f"    {algo_name:>18}: t = {t:.6f} c")

    print("\nНаклоны k (t ~ n^k):")
    for (dist_name, algo_name), pts in times.items():
        xs = [math.log(n) for n, _ in pts]
        ys = [math.log(t) for _, t in pts]
        k = statistics.linear_regression(xs, ys).slope
        print(f"  {dist_name:<14} {algo_name:>18}: k = {k:.2f}")

    print("\nТаблица свойств:")
    print(f"  {'алгоритм':<18} {'лучший':<10} {'средний':<10} {'худший':<10} "
          f"{'память':<9} {'стаб.':<6} ограничения")
    rows = [
        ("merge_sort", "n log n", "n log n", "n log n", "O(n)", "да", "нет"),
        ("counting_sort", "n + k", "n + k", "n + k", "O(n + k)", "да",
         "целые ключи из малого диапазона [0, k)"),
        ("radix_sort_lsd", "d * n", "d * n", "d * n", "O(n + 10)", "да",
         "целые >= 0 (или ключи фиксированной длины)"),
        ("heap_sort", "n log n", "n log n", "n log n", "O(1)", "нет", "нет"),
        ("quick_sort", "n log n", "n log n", "n^2", "O(log n)", "нет",
         "нет (худший случай маловероятен при рандомизации)"),
        ("sorted()", "n", "n log n", "n log n", "O(n)", "да",
         "нет (Timsort, на упорядоченных данных O(n))"),
    ]
    for name, best, avg, worst, mem, stable, limit in rows:
        print(f"  {name:<18} {best:<10} {avg:<10} {worst:<10} "
              f"{mem:<9} {stable:<6} {limit}")


    dists = list(make_datasets(random.Random(0), 10))
    fig, axes = plt.subplots(2, 3, figsize=(16, 9))
    for ax, dist_name in zip(axes.flat, dists):
        for (d, algo_name), pts in times.items():
            if d == dist_name:
                ax.loglog(*zip(*pts), marker="o", label=algo_name)
        ax.set_title(dist_name)
        ax.set_xlabel("n")
        ax.set_ylabel("время, с")
        ax.legend(fontsize=7)
    axes.flat[-1].axis("off")
    fig.tight_layout()
    fig.savefig(f"lab04_loglog_seed{seed}.png", dpi=150)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--variant", type=int, required=True, help="номер варианта")
    args = ap.parse_args()
    seed = 30 + args.variant
    random.seed(seed)
    self_check()
    run_benchmarks(seed)


if __name__ == "__main__":
    main()