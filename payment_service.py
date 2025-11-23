from interfaces import PaymentProcessor

class PaymentService:
    """
    Esta clase NO sabe qué procesador se usa.
    Solo sabe que recibe uno (DI).
    """
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor   # <- Dependency Injection

    def process(self, amount):
        print("Iniciando proceso de pago...")
        self.processor.pay(amount)
        print("Pago completado.\n")
