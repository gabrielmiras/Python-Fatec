class Funcionario:
    def __init__ (self,nome,cargo,salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario
    def promover(self, cargo_desejado):
        cargo_antigo = self.cargo
        self.cargo = cargo_desejado
        return f"O funcionário {self.nome} foi promovido de {cargo_antigo} à {self.cargo} com sucesso!"
funcionario1 = Funcionario("Erik", "Descarregador", 1650)
print(funcionario1.promover("Desempregado"))