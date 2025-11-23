from interfaces import PaymentProcessor

class CardProcessor(PaymentProcessor):
    def pay(self, amount):
        print(f"💳 Procesando pago con Tarjeta: ${amount}")

class PayPalProcessor(PaymentProcessor):
    def pay(self, amount):
        print(f"🅿 Procesando pago con PayPal: ${amount}")

class CryptoProcessor(PaymentProcessor):
    def pay(self, amount):
        print(f"🪙 Procesando pago con Criptomonedas: ${amount}")
