class Funcionario:
    def __init__ (self,nome,cargo,salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario
    def informacoes(self):
        return f"Nome: {self.nome} | Cargo: {self.cargo} | Salario: {self.salario:.2f}"
    def promover(self, cargo_desejado, novosalario):
        cargo_antigo = self.cargo
        self.cargo = cargo_desejado
        self.salario = novosalario
        return f"O funcionário {self.nome} foi promovido de {cargo_antigo} à {self.cargo} com sucesso!"
funcionario1 = Funcionario("Erik", "Descarregador", 1650)
funcionario2 = Funcionario("Vicenzo", "Atendente", 1230)
print(funcionario1.informacoes())
print(funcionario2.informacoes())
print(funcionario1.promover("Desempregado", 0))
print(funcionario2.promover("Gerente", 3200))
print(funcionario1.informacoes())
print(funcionario2.informacoes())