class Eletrodomestico:
    def __init__(self, voltagem, preco):
        self.voltagem = voltagem
        self.voltagem = preco
class Microondas(Eletrodomestico):
    def __init__(self, voltagem, preco, potencia_watts):
        super().__init__(voltagem, preco)
        self.potencia_watts = potencia_watts
    def esquentarComida(self):
        tempo = input("Quantos minutos deseja esquentar?")
        return f"Ligado. Esquentando por {tempo} minutos."

meu_microondas = Microondas(220,1800,300)
print(meu_microondas.esquentarComida())