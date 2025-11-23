from processors import CardProcessor, PayPalProcessor, CryptoProcessor
from payment_service import PaymentService

if __name__ == "__main__":
    
    # Puedes cambiar el método sin tocar PaymentService
    method = CryptoProcessor()       # <-- cámbialo a CardProcessor() o PayPalProcessor()

    service = PaymentService(method)
    service.process(350)
