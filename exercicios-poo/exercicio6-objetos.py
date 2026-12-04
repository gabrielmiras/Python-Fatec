class Email:
    def __init__(self, remetente, destinatario, mensagem):
        self.remetente = remetente
        self.destinatario = destinatario
        self.mensagem = mensagem
    def enviar(self):
        return f'A mensagem: {self.mensagem} foi enviada de {self.remetente} para {self.destinatario}'

email1 = Email("Pedro", "Luis", "Olá Luis, tudo bem?")
email2 = Email("Luis", "Pedro", "Olá Pedro, tudo sim")
print(email1.enviar())
print(email2.enviar())