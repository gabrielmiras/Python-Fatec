class Notificacao():
    def __init__(self, mensagem):
        self.mensagem = mensagem
    def enviar():
        return "Canal de envio não especificado... Enviando email e SMS."
class NotificacaoEmail(Notificacao):
    def __init__(self, mensagem, destinatario):
        super().__init__(mensagem)
        self.destinatario = destinatario
    def enviar(self):
        return f"Enviando sua mensagem por email para {self.destinatario}"
class NotificacaoSMS(Notificacao):
    def __init__(self, mensagem, destinatario):
        super().__init__(mensagem)
        self.destinatario = destinatario
    def enviar(self):
        return f"Enviando sua mensagem por SMS para {self.destinatario}"

mensagem = NotificacaoEmail("oi bom dia", "email@email.com")
print(mensagem.enviar())
mensagem = NotificacaoSMS("oi bom dia", "12345-6789")
print(mensagem.enviar())