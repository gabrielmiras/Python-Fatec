class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
class Administrador(Usuario):
    def __init__(self, nome, email, nivel_acesso):
        super().__init__(nome, email)
        self.nivel_acesso = nivel_acesso
    def verPermissoes(self):
        return f"{self.nome} tem permissoes de administrador."

usuarioComum = Usuario("João", "joao@email.com")
usuarioAdm = Administrador("Pedro", "pedroadm@email.com", 1)

print(usuarioAdm.verPermissoes())