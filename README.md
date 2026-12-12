# Структуры и алгоритмы обработки данных

Лабораторные работы по курсу МТУСИ. В каждой папке лежат реализация на Python, графики и отчёт с замерами и выводами. [Репозиторий курса и задания](https://github.com/mel0d1an/data-structures-and-algorithms)

**Машницкий Илья Сергеевич** · группа БВТ2503 · вариант 14 (`seed = 44`)

## Лабораторные работы

| № | Модуль | Что исследуется | Материалы |
|---|---|---|---|
| 1 | M1 | Сумма, максимум, подсчёт равных пар и бинарное возведение в степень. Сравнение теоретической сложности с замерами времени | [Код](lab-1-algorithms/lab01-complexity-starter.py) · [Отчёт](lab-1-algorithms/README.md) |
| 2 | M1 | Рекурсия, мемоизация, Ханойские башни. Динамический массив, стек, дек и амортизированная стоимость `append` | [Код](lab-2-algorithms/lab02-recursion-structures-starter.py) · [Отчёт](lab-2-algorithms/README.md) |
| 3 | M2 | Сортировки пузырьком, вставками, выбором и рандомизированный QuickSort. Стабильность, число операций и влияние порядка входных данных | [Код](lab-3-algorithms/lab03-simple-sorts-quicksort-starter.py) · [Отчёт](lab-3-algorithms/README.md) |
| 4 | M2 | MergeSort, CountingSort, RadixSort и HeapSort. Сравнение с QuickSort и `sorted()` на пяти типах массивов | [Код](lab-4-algorithms/lab04-mergesort-linear-heapsort-starter.py) · [Отчёт](lab-4-algorithms/README.md) |
| 5 | M3 | Бинарное дерево поиска. Вставка, поиск, удаление, четыре обхода и сравнение времени поиска с обычным списком | [Код](lab-5-algorithms/lab05-bst.py) · [Отчёт](lab-5-algorithms/README.md) |
| 6 | M4 | Линейный, бинарный и интерполяционный поиск на равномерном и экспоненциальном распределениях ключей | [Код](lab-6-algorithms/lab06-search.py) · [Отчёт](lab-6-algorithms/README.md) |
| 7 | M4 | Поиск всех вхождений подстроки. Сравнение наивного поиска и алгоритмов Кнута–Морриса–Пратта, Рабина–Карпа и Бойера–Мура | [Код](lab-7-algorithms/lab07-substring-search.py) · [Отчёт](lab-7-algorithms/README.md) |
| 8 | M4 | Хеш-таблица с цепочками и изменением размера. Влияние хеш-функции и коэффициента загрузки на длину цепочек и время операций | [Код](lab-8-algorithms/lab08-hash-table.py) · [Отчёт](lab-8-algorithms/README.md) |

## Запуск

Требуется Python 3.10 или новее. Для графиков используется Matplotlib, для генератора данных первой работы — NumPy. Установить зависимости можно командой `python -m pip install matplotlib numpy`.

Для ЛР 2–8 перейдите в папку работы и запустите её скрипт с параметром `--variant 14`. Пример для хеш-таблицы запускается из корня репозитория.

```bash
cd lab-8-algorithms
python lab08-hash-table.py --variant 14
```

Скрипт проверит операции таблицы, выведет результаты замеров и сохранит в текущей папке гистограммы длин цепочек и график времени операций.

### Данные для ЛР 1

Первой работе нужны массивы варианта 14. Если репозиторий курса клонирован в соседнюю папку `data-structures-and-algorithms`, выполните следующие команды из корня **этого** репозитория.

```bash
course=../data-structures-and-algorithms
python "$course/scripts/generate_data.py" --variant 14 --only arrays --out "$course/data/generated"
python lab-1-algorithms/lab01-complexity-starter.py --variant 14 --data "$course/data/generated" --out lab-1-algorithms
```
