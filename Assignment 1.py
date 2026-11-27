from abc import ABC, abstractmethod


class BaseTransaction(ABC):
    @abstractmethod
    def info(self):
        pass

    @abstractmethod
    def execute(self, money):
        pass


class CardViaStripe(BaseTransaction):
    def __init__(self, card_id):
        self.card_id = card_id

    def info(self):
        return f"Stripe Card ending {self.card_id[-4:]}"

    def execute(self, money):
        print(f"Done: Rs. {money} paid with {self.info()}")


class UpiViaStripe(BaseTransaction):
    def __init__(self, upi_handle):
        self.upi_handle = upi_handle

    def info(self):
        return f"Stripe UPI ({self.upi_handle})"

    def execute(self, money):
        print(f"Done: Rs. {money} paid with {self.info()}")


class CardViaRazorpay(BaseTransaction):
    def __init__(self, card_id):
        self.card_id = card_id

    def info(self):
        return f"Razorpay Card ending {self.card_id[-4:]}"

    def execute(self, money):
        print(f"Done: Rs. {money} paid with {self.info()}")


class UpiViaRazorpay(BaseTransaction):
    def __init__(self, upi_handle):
        self.upi_handle = upi_handle

    def info(self):
        return f"Razorpay UPI ({self.upi_handle})"

    def execute(self, money):
        print(f"Done: Rs. {money} paid with {self.info()}")


class BaseProvider(ABC):
    modes = {}

    def build_transaction(self, mode, credential):
        if mode not in self.modes:
            raise ValueError("Mode not supported")
        return self.modes[mode](credential)

    def send_money(self, mode, money, credential):
        txn = self.build_transaction(mode, credential)
        txn.execute(money)


class StripeProvider(BaseProvider):
    modes = {
        "card": CardViaStripe,
        "upi": UpiViaStripe,
    }


class RazorpayProvider(BaseProvider):
    modes = {
        "card": CardViaRazorpay,
        "upi": UpiViaRazorpay,
    }


PROVIDERS = {
    "stripe": StripeProvider,
    "razorpay": RazorpayProvider,
}


def start():
    provider_name = input("Provider (stripe / razorpay): ").strip().lower()
    mode = input("Mode (card / upi): ").strip().lower()
    credential = input("Card number or UPI ID: ").strip()
    money = float(input("Amount: "))

    if provider_name not in PROVIDERS:
        print("Invalid provider")
        return

    try:
        provider = PROVIDERS[provider_name]()
        provider.send_money(mode, money, credential)
    except ValueError as e:
        print("Error:", e)


start()
