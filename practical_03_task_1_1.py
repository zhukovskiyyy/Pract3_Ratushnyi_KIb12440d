# practical_03_task_1_1.py
# Система плагінів
# з автоматичною
# реєстрацією
# через метаклас

from abc import abstractmethod
import hashlib


class PluginMeta(type):
    """
    Метаклас для
    автоматичної
    реєстрації
    та валідації
    плагінів.
    """

    _registry: dict[
        str, type
    ] = {}

    REQUIRED_ATTRS = (
        "name",
        "version"
    )

    def __new__(
        mcs,
        cls_name: str,
        bases: tuple,
        namespace: dict
    ):
        # Створення класу
        cls = super().__new__(
            mcs,
            cls_name,
            bases,
            namespace
        )

        # Базовий клас
        if bases:

            for attr in (
                mcs.REQUIRED_ATTRS
            ):

                if not hasattr(
                    cls,
                    attr
                ):
                    raise TypeError(
                        f"Клас "
                        f"{cls_name} "
                        f"повинен "
                        f"мати "
                        f"атрибут "
                        f"'{attr}'"
                    )

            plugin_name = (
                cls.name
            )

            mcs._registry[
                plugin_name
            ] = cls

        return cls

    @classmethod
    def get_registry(
        mcs
    ) -> dict[str, type]:
        """
        Повертає копію
        реєстру.
        """

        return (
            mcs._registry
            .copy()
        )

    @classmethod
    def create_plugin(
        mcs,
        plugin_name: str
    ):
        """
        Фабричний метод.
        """

        plugin_cls = (
            mcs._registry
            .get(plugin_name)
        )

        if plugin_cls is None:
            raise ValueError(
                f"Плагін "
                f"'{plugin_name}' "
                f"не знайдено"
            )

        return plugin_cls()


class BasePlugin(
    metaclass=PluginMeta
):
    """
    Базовий клас
    плагіна.
    """

    @abstractmethod
    def execute(
        self,
        data: str
    ) -> str:
        """
        Обробка даних.
        """
        ...


# ===================
# PLUGINS
# ===================

class UpperPlugin(
    BasePlugin
):
    name = "upper"
    version = "1.0"

    def execute(
        self,
        data: str
    ) -> str:
        return (
            data.upper()
        )


class ReversePlugin(
    BasePlugin
):
    name = "reverse"
    version = "1.0"

    def execute(
        self,
        data: str
    ) -> str:
        return (
            data[::-1]
        )


class CensorPlugin(
    BasePlugin
):
    name = "censor"
    version = "1.1"

    BAD_WORDS = [
        "погано",
        "дурний",
        "жах"
    ]

    def execute(
        self,
        data: str
    ) -> str:

        result = data

        for word in (
            self.BAD_WORDS
        ):
            result = (
                result.replace(
                    word,
                    "***"
                )
            )

        return result


# ===================
# DYNAMIC CLASS
# ===================

def hash_execute(
    self,
    data: str
) -> str:
    """
    Повертає hash.
    """

    return hashlib.sha256(
        data.encode(
            "utf-8"
        )
    ).hexdigest()


HashPlugin = type(
    "HashPlugin",
    (BasePlugin,),
    {
        "name": "hash",
        "version": "2.0",
        "execute":
            hash_execute
    }
)


def main():

    print(
        "Зареєстровані "
        "плагіни:"
    )

    for (
        name,
        cls
    ) in (
        PluginMeta
        .get_registry()
        .items()
    ):

        print(
            f"  {name} "
            f"(v{cls.version}): "
            f"{cls.__name__}"
        )

    print(
        "\nРобота "
        "плагінів:"
    )

    test_data = (
        "Привіт Світ"
    )

    for name in (
        PluginMeta
        .get_registry()
    ):

        plugin = (
            PluginMeta
            .create_plugin(
                name
            )
        )

        print(
            f"  {name}: "
            f"{plugin.execute(test_data)}"
        )

    print(
        "\nПеревірка "
        "валідації:"
    )

    try:

        class BadPlugin(
            BasePlugin
        ):
            pass

    except TypeError as e:

        print(
            f"Очікувана "
            f"помилка: "
            f"{e}"
        )


if __name__ == "__main__":
    main()