class ContaBancaria():
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo
    def check_saldo(self):
        return f"Titular: {self.titular} | Saldo: {self.saldo:.2f}"
class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.taxa_rendimento = taxa_rendimento
    def render(self, meses_rendimento):
        saldo_antigo = self.saldo
        for i in range(meses_rendimento):
            self.saldo *= self.taxa_rendimento
        return f"Seu antigo saldo de: R${saldo_antigo} rendeu {self.taxa_rendimento} por {meses_rendimento} e agora é de: {self.saldo:.2f}"

minhaPoupanca = ContaPoupanca("Vicenzo", 780, 1.05)

print(minhaPoupanca.check_saldo())
print(minhaPoupanca.render(9))
print(minhaPoupanca.check_saldo())