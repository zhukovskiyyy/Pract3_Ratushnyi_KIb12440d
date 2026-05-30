# practical_03_task_3_2.py
# Observer + Strategy + MVC

from abc import (
    ABC,
    abstractmethod
)

from dataclasses import (
    dataclass
)


# ==========================
# OBSERVER PATTERN
# ==========================
class Observer(ABC):
    """
    Абстрактний
    observer.
    """

    @abstractmethod
    def update(
        self,
        message: str
    ):
        pass


class EmailNotifier(
    Observer
):
    """
    Email observer.
    """

    def update(
        self,
        message: str
    ):
        print(
            f"[EMAIL] "
            f"{message}"
        )


class SMSNotifier(
    Observer
):
    """
    SMS observer.
    """

    def update(
        self,
        message: str
    ):
        print(
            f"[SMS] "
            f"{message}"
        )


class NewsPublisher:
    """
    Publisher.
    """

    def __init__(self):
        self.observers = []

    def subscribe(
        self,
        observer
    ):
        self.observers.append(
            observer
        )

    def unsubscribe(
        self,
        observer
    ):
        self.observers.remove(
            observer
        )

    def notify(
        self,
        message: str
    ):
        for observer in (
            self.observers
        ):
            observer.update(
                message
            )


# ==========================
# STRATEGY PATTERN
# ==========================
class PaymentStrategy(
    ABC
):
    """
    Strategy interface.
    """

    @abstractmethod
    def pay(
        self,
        amount: float
    ):
        pass


class CreditCardPayment(
    PaymentStrategy
):
    """
    Оплата карткою.
    """

    def pay(
        self,
        amount: float
    ):
        print(
            f"Оплата "
            f"{amount} грн "
            f"карткою"
        )


class PayPalPayment(
    PaymentStrategy
):
    """
    Оплата PayPal.
    """

    def pay(
        self,
        amount: float
    ):
        print(
            f"Оплата "
            f"{amount} грн "
            f"через PayPal"
        )


class CryptoPayment(
    PaymentStrategy
):
    """
    Crypto payment.
    """

    def pay(
        self,
        amount: float
    ):
        print(
            f"Оплата "
            f"{amount} грн "
            f"криптовалютою"
        )


class PaymentContext:
    """
    Context Strategy.
    """

    def __init__(
        self,
        strategy:
        PaymentStrategy
    ):
        self.strategy = (
            strategy
        )

    def set_strategy(
        self,
        strategy:
        PaymentStrategy
    ):
        self.strategy = (
            strategy
        )

    def execute_payment(
        self,
        amount: float
    ):
        self.strategy.pay(
            amount
        )


# ==========================
# MVC PATTERN
# ==========================
@dataclass
class User:
    """
    Model.
    """

    name: str
    age: int


class UserView:
    """
    View.
    """

    @staticmethod
    def show_user(
        user: User
    ):
        print(
            f"Користувач: "
            f"{user.name}, "
            f"вік: "
            f"{user.age}"
        )


class UserController:
    """
    Controller.
    """

    def __init__(
        self,
        user: User,
        view: UserView
    ):
        self.user = user
        self.view = view

    def update_user(
        self,
        name: str,
        age: int
    ):
        self.user.name = (
            name
        )

        self.user.age = (
            age
        )

    def show_user(self):
        self.view.show_user(
            self.user
        )


def main():

    print(
        "=" * 50
    )

    print(
        "OBSERVER"
    )

    publisher = (
        NewsPublisher()
    )

    email = (
        EmailNotifier()
    )

    sms = (
        SMSNotifier()
    )

    publisher.subscribe(
        email
    )

    publisher.subscribe(
        sms
    )

    publisher.notify(
        "Нова новина!"
    )

    publisher.unsubscribe(
        sms
    )

    print(
        "\nПісля "
        "unsubscribe:"
    )

    publisher.notify(
        "Ще одна новина!"
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "STRATEGY"
    )

    context = (
        PaymentContext(
            CreditCardPayment()
        )
    )

    context.execute_payment(
        1500
    )

    context.set_strategy(
        PayPalPayment()
    )

    context.execute_payment(
        2200
    )

    context.set_strategy(
        CryptoPayment()
    )

    context.execute_payment(
        5000
    )

    print(
        "\n" +
        "=" * 50
    )

    print(
        "MVC"
    )

    user = User(
        "Максим",
        19
    )

    view = (
        UserView()
    )

    controller = (
        UserController(
            user,
            view
        )
    )

    controller.show_user()

    controller.update_user(
        "Максим",
        20
    )

    print(
        "Після "
        "оновлення:"
    )

    controller.show_user()


if __name__ == "__main__":
    main()