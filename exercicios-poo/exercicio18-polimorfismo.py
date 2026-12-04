class Frete():
    def __init__(self, peso):
        self.peso = peso
class FreteSedex(Frete):
    def calcular_preco(self):
        custo = self.peso * 8
        print(f"R${custo} é o custo para enviar por Sedex.")

class FreteTransportadora(Frete):
    def calcular_preco(self):
        custo = self.peso * 10
        print(f"R${custo} é o custo para enviar pela transportadora.")

def comparar_preco(Frete):
    Frete.calcular_preco()

frete_sedex = FreteSedex(20)
frete_transp = FreteTransportadora(20)

comparar_preco(frete_sedex)
comparar_preco(frete_transp)