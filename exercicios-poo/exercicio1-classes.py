class Email:
    def __init__(self, remetente, destinatario):
        self.remetente = remetente
        self.destinatario = destinatario
    def enviar(self):
        return f'Email enviado de {self.remetente} para {self.destinatario}'

email1 = Email("Pedro", "Luis")
print(email1.enviar())