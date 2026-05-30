# practical_03_task_2_1.py
# Декоратори функцій:
# cache, rate_limit, log

import time
from functools import wraps


# ==========================
# DECORATOR: LOG
# ==========================
def log(func):
    """
    Логування викликів
    функції.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):

        start_time = (
            time.time()
        )

        print(
            f"[LOG] Виклик "
            f"{func.__name__}"
        )

        print(
            f"[LOG] Args: "
            f"{args}"
        )

        result = func(
            *args,
            **kwargs
        )

        end_time = (
            time.time()
        )

        execution_time = (
            end_time -
            start_time
        )

        print(
            f"[LOG] Результат: "
            f"{result}"
        )

        print(
            f"[LOG] Час: "
            f"{execution_time:.6f} c"
        )

        return result

    return wrapper


# ==========================
# DECORATOR: CACHE
# ==========================
def cache(func):
    """
    Кешування
    результатів.
    """

    memory = {}

    @wraps(func)
    def wrapper(*args):

        if args in memory:

            print(
                "[CACHE] "
                "Результат "
                "з кешу"
            )

            return (
                memory[args]
            )

        result = func(
            *args
        )

        memory[args] = (
            result
        )

        return result

    return wrapper


# ==========================
# DECORATOR:
# RATE LIMIT
# ==========================
def rate_limit(
    max_calls: int,
    period: int
):
    """
    Обмеження
    кількості
    викликів.
    """

    def decorator(func):

        call_times = []

        @wraps(func)
        def wrapper(
            *args,
            **kwargs
        ):

            current_time = (
                time.time()
            )

            # Видалення
            # старих викликів
            while (
                call_times
                and
                current_time
                - call_times[0]
                > period
            ):
                call_times.pop(0)

            if (
                len(call_times)
                >= max_calls
            ):
                raise RuntimeError(
                    f"Перевищено "
                    f"ліміт: "
                    f"{max_calls} "
                    f"викликів "
                    f"за "
                    f"{period} сек."
                )

            call_times.append(
                current_time
            )

            return func(
                *args,
                **kwargs
            )

        return wrapper

    return decorator


# ==========================
# TEST FUNCTIONS
# ==========================

@log
@cache
def fibonacci(
    n: int
) -> int:
    """
    Обчислення
    Fibonacci.
    """

    if n <= 1:
        return n

    return (
        fibonacci(n - 1)
        +
        fibonacci(n - 2)
    )


@rate_limit(
    max_calls=3,
    period=10
)
def api_request():
    """
    Імітація API.
    """

    print(
        "API request "
        "успішний"
    )


@log
def multiply(
    a: int,
    b: int
) -> int:
    """
    Множення чисел.
    """

    return a * b


def main():

    print(
        "=" * 50
    )

    print(
        "CACHE + LOG"
    )

    print(
        "Fibonacci(10):"
    )

    print(
        fibonacci(10)
    )

    print(
        "\nПовторний "
        "виклик "
        "Fibonacci(10):"
    )

    print(
        fibonacci(10)
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "RATE LIMIT"
    )

    try:

        api_request()
        api_request()
        api_request()

        # 4 виклик
        api_request()

    except RuntimeError as e:

        print(
            f"Помилка: "
            f"{e}"
        )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "LOG DECORATOR"
    )

    result = (
        multiply(
            5,
            7
        )
    )

    print(
        f"Result = "
        f"{result}"
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "__name__:"
    )

    print(
        fibonacci.__name__
    )

    print(
        "\n__doc__:"
    )

    print(
        fibonacci.__doc__
    )


if __name__ == "__main__":
    main()