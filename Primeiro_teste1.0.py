RUN = 32


def _insertion_sort(values: list[int], left: int, right: int) -> None:
    """Ordena o intervalo values[left:right] com insertion sort."""
    for index in range(left + 1, right):
        current = values[index]
        position = index - 1

        while position >= left and values[position] > current:
            values[position + 1] = values[position]
            position -= 1

        values[position + 1] = current


def _merge(values: list[int], left: int, middle: int, right: int) -> None:
    """Intercala dois subarrays ordenados: [left:middle] e [middle:right]."""
    left_part = values[left:middle]
    right_part = values[middle:right]

    left_idx = 0
    right_idx = 0
    merged_idx = left

    while left_idx < len(left_part) and right_idx < len(right_part):
        if left_part[left_idx] <= right_part[right_idx]:
            values[merged_idx] = left_part[left_idx]
            left_idx += 1
        else:
            values[merged_idx] = right_part[right_idx]
            right_idx += 1
        merged_idx += 1

    while left_idx < len(left_part):
        values[merged_idx] = left_part[left_idx]
        left_idx += 1
        merged_idx += 1

    while right_idx < len(right_part):
        values[merged_idx] = right_part[right_idx]
        right_idx += 1
        merged_idx += 1


def tim_sort(values: list[int]) -> list[int]:
    """Ordena a lista no lugar usando TimSort simplificado e a retorna."""
    size = len(values)
    if size <= 1:
        return values

    for start in range(0, size, RUN):
        end = min(start + RUN, size)
        _insertion_sort(values, start, end)

    run_size = RUN
    while run_size < size:
        for left in range(0, size, 2 * run_size):
            middle = min(left + run_size, size)
            right = min(left + 2 * run_size, size)

            if middle < right:
                _merge(values, left, middle, right)

        run_size *= 2

    return values


def ler_numeros() -> list[int]:
    """Lê números inteiros digitados pelo usuário separados por espaço ou vírgula."""
    while True:
        entrada = input("Digite os números separados por espaço ou vírgula: ").strip()
        if not entrada:
            print("Lista vazia. Digite ao menos um número inteiro.")
            continue

        partes = entrada.replace(",", " ").split()
        try:
            return [int(item) for item in partes]
        except ValueError:
            print("Entrada inválida. Use apenas números inteiros (ex.: 10 -3 7 0 2).")


if __name__ == "__main__":
    numbers = ler_numeros()
    print("Lista original:", numbers)
    print("Lista ordenada:", tim_sort(numbers.copy()))