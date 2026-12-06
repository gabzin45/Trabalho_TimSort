"""Exemplo didatico de TimSort, inspirado na versao em C deste repositorio.

Esta implementacao simplificada ordena blocos pequenos com insertion sort e
depois intercala os blocos. O TimSort usado pelo Python tambem detecta runs
naturais e possui otimizacoes adicionais.
"""

RUN = 32


def _insertion_sort(values: list[int], left: int, right: int) -> None:
    """Ordena values[left:right] com insertion sort."""
    for index in range(left + 1, right):
        value = values[index]
        position = index - 1

        while position >= left and values[position] > value:
            values[position + 1] = values[position]
            position -= 1

        values[position + 1] = value


def _merge(values: list[int], left: int, middle: int, right: int) -> None:
    """Intercala os intervalos ordenados [left:middle] e [middle:right]."""
    left_values = values[left:middle]
    right_values = values[middle:right]
    left_index = 0
    right_index = 0
    output_index = left

    while left_index < len(left_values) and right_index < len(right_values):
        if left_values[left_index] <= right_values[right_index]:
            values[output_index] = left_values[left_index]
            left_index += 1
        else:
            values[output_index] = right_values[right_index]
            right_index += 1
        output_index += 1

    while left_index < len(left_values):
        values[output_index] = left_values[left_index]
        left_index += 1
        output_index += 1

    while right_index < len(right_values):
        values[output_index] = right_values[right_index]
        right_index += 1
        output_index += 1


def tim_sort(values: list[int]) -> list[int]:
    """Ordena a lista no lugar e tambem a devolve."""
    size = len(values)

    for start in range(0, size, RUN):
        _insertion_sort(values, start, min(start + RUN, size))

    current_run_size = RUN
    while current_run_size < size:
        for left in range(0, size, 2 * current_run_size):
            middle = min(left + current_run_size, size)
            right = min(left + 2 * current_run_size, size)
            if middle < right:
                _merge(values, left, middle, right)

        current_run_size *= 2

    return values


if __name__ == "__main__":
    numbers = [-2, 7, 15, -14, 0, 15, 0, 7, -7, -4, -13, 5, 8, -14, 12]

    print("Lista original:", numbers)
    print("Lista ordenada:", tim_sort(numbers))