# practical_03_task_2_2.py
# Декоратори класів:
# auto_repr, frozen,
# log_methods

from functools import wraps
from dataclasses import dataclass


# ==========================
# DECORATOR:
# AUTO REPR
# ==========================
def auto_repr(cls):
    """
    Автоматичне
    створення __repr__.
    """

    def __repr__(self):

        attrs = []

        for key, value in (
            self.__dict__
            .items()
        ):
            attrs.append(
                f"{key}={value!r}"
            )

        joined = (
            ", ".join(attrs)
        )

        return (
            f"{cls.__name__}"
            f"({joined})"
        )

    cls.__repr__ = (
        __repr__
    )

    return cls


# ==========================
# DECORATOR:
# FROZEN
# ==========================
def frozen(cls):
    """
    Заборона зміни
    атрибутів після
    створення.
    """

    original_init = (
        cls.__init__
    )

    @wraps(original_init)
    def new_init(
        self,
        *args,
        **kwargs
    ):
        original_init(
            self,
            *args,
            **kwargs
        )

        self._is_frozen = (
            True
        )

    def custom_setattr(
        self,
        key,
        value
    ):

        if getattr(
            self,
            "_is_frozen",
            False
        ):
            raise AttributeError(
                f"Об'єкт "
                f"{cls.__name__} "
                f"є immutable"
            )

        object.__setattr__(
            self,
            key,
            value
        )

    cls.__init__ = (
        new_init
    )

    cls.__setattr__ = (
        custom_setattr
    )

    return cls


# ==========================
# DECORATOR:
# LOG METHODS
# ==========================
def log_methods(cls):
    """
    Логування
    методів класу.
    """

    for attr_name in (
        dir(cls)
    ):

        if (
            attr_name
            .startswith("__")
        ):
            continue

        attr = getattr(
            cls,
            attr_name
        )

        if callable(attr):

            def make_wrapper(
                method
            ):

                @wraps(method)
                def wrapper(
                    self,
                    *args,
                    **kwargs
                ):

                    print(
                        f"[LOG] "
                        f"{cls.__name__}"
                        f"."
                        f"{method.__name__}"
                    )

                    return method(
                        self,
                        *args,
                        **kwargs
                    )

                return wrapper

            setattr(
                cls,
                attr_name,
                make_wrapper(
                    attr
                )
            )

    return cls


# ==========================
# TEST CLASSES
# ==========================

@auto_repr
@dataclass
class Product:
    """
    Товар.
    """

    name: str
    price: float


@frozen
class Config:
    """
    Immutable config.
    """

    def __init__(
        self,
        host,
        port
    ):
        self.host = host
        self.port = port


@log_methods
class Calculator:
    """
    Калькулятор.
    """

    def add(
        self,
        a,
        b
    ):
        return a + b

    def multiply(
        self,
        a,
        b
    ):
        return a * b


def main():

    print(
        "=" * 50
    )

    print(
        "AUTO_REPR"
    )

    product = (
        Product(
            "Laptop",
            45000
        )
    )

    print(
        product
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "FROZEN"
    )

    config = (
        Config(
            "localhost",
            5432
        )
    )

    print(
        config.host,
        config.port
    )

    try:
        config.port = (
            3306
        )

    except AttributeError as e:

        print(
            f"Помилка: "
            f"{e}"
        )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "LOG METHODS"
    )

    calc = (
        Calculator()
    )

    print(
        calc.add(
            5,
            3
        )
    )

    print(
        calc.multiply(
            4,
            7
        )
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "__name__:"
    )

    print(
        Calculator
        .add
        .__name__
    )


if __name__ == "__main__":
    main()