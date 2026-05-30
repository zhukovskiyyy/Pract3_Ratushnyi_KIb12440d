# practical_03_task_3_1.py
# Singleton Metaclass
# + Factory Method

from abc import (
    ABC,
    abstractmethod
)


# ==========================
# SINGLETON METACLASS
# ==========================
class SingletonMeta(type):
    """
    Метаклас Singleton.
    """

    _instances = {}

    def __call__(
        cls,
        *args,
        **kwargs
    ):
        """
        Контроль
        створення
        екземплярів.
        """

        if cls not in (
            cls._instances
        ):

            instance = (
                super().__call__(
                    *args,
                    **kwargs
                )
            )

            cls._instances[
                cls
            ] = instance

        return (
            cls._instances[
                cls
            ]
        )


class DatabaseConnection(
    metaclass=SingletonMeta
):
    """
    Singleton DB.
    """

    def __init__(
        self,
        host: str,
        port: int
    ):
        self.host = host
        self.port = port

    def connect(
        self
    ):
        """
        Імітація
        підключення.
        """

        return (
            f"Підключення "
            f"до "
            f"{self.host}:"
            f"{self.port}"
        )


# ==========================
# FACTORY METHOD
# ==========================
class Document(
    ABC
):
    """
    Базовий документ.
    """

    @abstractmethod
    def render(
        self
    ) -> str:
        pass


class PDFDocument(
    Document
):
    """
    PDF документ.
    """

    def render(
        self
    ) -> str:

        return (
            "Рендер PDF"
        )


class WordDocument(
    Document
):
    """
    Word документ.
    """

    def render(
        self
    ) -> str:

        return (
            "Рендер Word"
        )


class HTMLDocument(
    Document
):
    """
    HTML документ.
    """

    def render(
        self
    ) -> str:

        return (
            "Рендер HTML"
        )


class DocumentFactory:
    """
    Factory Method.
    """

    @staticmethod
    def create_document(
        doc_type: str
    ) -> Document:
        """
        Створення
        документа.
        """

        documents = {
            "pdf":
            PDFDocument,

            "word":
            WordDocument,

            "html":
            HTMLDocument
        }

        document_class = (
            documents.get(
                doc_type.lower()
            )
        )

        if not document_class:
            raise ValueError(
                f"Невідомий "
                f"тип: "
                f"{doc_type}"
            )

        return (
            document_class()
        )


def main():

    print(
        "=" * 50
    )

    print(
        "SINGLETON"
    )

    db1 = (
        DatabaseConnection(
            "localhost",
            5432
        )
    )

    db2 = (
        DatabaseConnection(
            "127.0.0.1",
            3306
        )
    )

    print(
        db1.connect()
    )

    print(
        db2.connect()
    )

    print(
        "\nОдин "
        "об'єкт?"
    )

    print(
        db1 is db2
    )

    print(
        "\nID:"
    )

    print(
        id(db1)
    )

    print(
        id(db2)
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "FACTORY METHOD"
    )

    for doc_type in [
        "pdf",
        "word",
        "html"
    ]:

        document = (
            DocumentFactory
            .create_document(
                doc_type
            )
        )

        print(
            f"{doc_type}: "
            f"{document.render()}"
        )

    print(
        "\nПеревірка "
        "помилки:"
    )

    try:

        DocumentFactory.create_document(
            "exe"
        )

    except ValueError as e:

        print(
            f"Помилка: "
            f"{e}"
        )


if __name__ == "__main__":
    main()