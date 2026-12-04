class Cargo:
    def __init__(self, salario_base):
        self.salario_base = salario_base

    def calcular_bonus(self):
        pass

class Desenvolvedor(Cargo):
    def calcular_bonus(self):
        return self.salario_base * 0.10

class Gerente(Cargo):
    def calcular_bonus(self):
        return self.salario_base * 0.20

dev = Desenvolvedor(5000)
gerente = Gerente(10000)

print(dev.calcular_bonus())
print(gerente.calcular_bonus())