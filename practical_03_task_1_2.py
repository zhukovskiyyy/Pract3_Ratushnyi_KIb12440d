# practical_03_task_1_2.py
# Типізовані
# дескриптори та
# __init_subclass__

class ValidatedField:
    """
    Дескриптор
    з валідацією
    типу та
    діапазону.
    """

    def __init__(
        self,
        expected_type: type,
        min_value=None,
        max_value=None
    ):
        self.expected_type = (
            expected_type
        )

        self.min_value = (
            min_value
        )

        self.max_value = (
            max_value
        )

    def __set_name__(
        self,
        owner,
        name
    ):
        """
        Автоматичне
        визначення
        імені атрибута.
        """

        self.name = name
        self.private_name = (
            f"_{name}"
        )

    def __get__(
        self,
        obj,
        objtype=None
    ):
        """
        Отримання
        значення.
        """

        if obj is None:
            return self

        return getattr(
            obj,
            self.private_name,
            None
        )

    def __set__(
        self,
        obj,
        value
    ):
        """
        Валідація
        значення.
        """

        if not isinstance(
            value,
            self.expected_type
        ):
            raise TypeError(
                f"Атрибут "
                f"'{self.name}' "
                f"повинен бути "
                f"типу "
                f"{self.expected_type.__name__}"
            )

        if (
            self.min_value
            is not None
            and
            value <
            self.min_value
        ):
            raise ValueError(
                f"Атрибут "
                f"'{self.name}' "
                f"має бути "
                f">= "
                f"{self.min_value}"
            )

        if (
            self.max_value
            is not None
            and
            value >
            self.max_value
        ):
            raise ValueError(
                f"Атрибут "
                f"'{self.name}' "
                f"має бути "
                f"<= "
                f"{self.max_value}"
            )

        setattr(
            obj,
            self.private_name,
            value
        )


class ConfigSection:
    """
    Базовий клас
    конфігурації.
    """

    _sections: dict[
        str,
        type
    ] = {}

    def __init_subclass__(
        cls,
        section_name: str = "",
        **kwargs
    ):
        """
        Реєстрація
        секцій.
        """

        super().__init_subclass__(
            **kwargs
        )

        if section_name:

            cls._sections[
                section_name
            ] = cls

    @classmethod
    def get_section(
        cls,
        name: str
    ):
        """
        Повертає
        секцію.
        """

        return (
            cls._sections
            .get(name)
        )

    @classmethod
    def list_sections(
        cls
    ) -> list[str]:
        """
        Список секцій.
        """

        return list(
            cls._sections
            .keys()
        )


# ==================
# DATABASE CONFIG
# ==================

class DatabaseConfig(
    ConfigSection,
    section_name="database"
):
    """
    Конфігурація БД.
    """

    host = (
        ValidatedField(
            str
        )
    )

    port = (
        ValidatedField(
            int,
            min_value=1,
            max_value=65535
        )
    )

    max_connections = (
        ValidatedField(
            int,
            min_value=1,
            max_value=1000
        )
    )

    def __init__(
        self,
        host: str,
        port: int,
        max_connections: int
    ):
        self.host = host
        self.port = port
        self.max_connections = (
            max_connections
        )


# ==================
# LOGGING CONFIG
# ==================

class LoggingConfig(
    ConfigSection,
    section_name="logging"
):
    """
    Конфігурація логів.
    """

    level = (
        ValidatedField(
            str
        )
    )

    max_file_size_mb = (
        ValidatedField(
            int,
            min_value=1,
            max_value=1024
        )
    )

    def __init__(
        self,
        level: str,
        max_file_size_mb: int
    ):
        self.level = level
        self.max_file_size_mb = (
            max_file_size_mb
        )


def main():

    print(
        "Зареєстровані "
        "секції:"
    )

    print(
        ConfigSection
        .list_sections()
    )

    print(
        "\nСтворення "
        "DatabaseConfig:"
    )

    db = DatabaseConfig(
        "localhost",
        5432,
        100
    )

    print(
        f"Host: "
        f"{db.host}"
    )

    print(
        f"Port: "
        f"{db.port}"
    )

    print(
        f"Connections: "
        f"{db.max_connections}"
    )

    print(
        "\nПеревірка "
        "TypeError:"
    )

    try:
        db.port = (
            "not_int"
        )

    except TypeError as e:

        print(
            f"Очікувана "
            f"помилка: "
            f"{e}"
        )

    print(
        "\nПеревірка "
        "ValueError:"
    )

    try:
        db.port = (
            999999
        )

    except ValueError as e:

        print(
            f"Очікувана "
            f"помилка: "
            f"{e}"
        )


if __name__ == "__main__":
    main()