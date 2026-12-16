"""Strategy pattern: payment methods."""


class PaymentStrategy:
    """Strategy interface for payment processing."""
    def pay(self, amount: float, demo_result: str = "Successful") -> tuple[bool, str]:
        raise NotImplementedError


class CreditCardPayment(PaymentStrategy):
    def pay(self, amount: float, demo_result: str = "Successful") -> tuple[bool, str]:
        if demo_result.lower() == "failed":
            return False, f"Card payment of {amount:.2f} EGP failed (demo)."
        return True, f"Paid {amount:.2f} EGP via Credit Card."


class CashOnDeliveryPayment(PaymentStrategy):
    def pay(self, amount: float, demo_result: str = "Successful") -> tuple[bool, str]:
        if demo_result.lower() == "failed":
            return False, "Cash on delivery order could not be confirmed."
        return True, f"Order confirmed ({amount:.2f} EGP) - Cash on Delivery."


class PaymentProcessor:
    """Context class that uses a PaymentStrategy at runtime."""
    def __init__(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: PaymentStrategy):
        self._strategy = strategy

    def process_payment(self, amount: float, demo_result: str = "Successful") -> tuple[bool, str]:
        return self._strategy.pay(amount, demo_result)
