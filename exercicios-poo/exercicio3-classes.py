class Smartphone:
    def __init__(self,marca,modelo,capacidade_bateria,bateria_por_minuto):
        self.marca = marca
        self.modelo = modelo
        self.capacidade_bateria = capacidade_bateria
        self.bateria_por_minuto = bateria_por_minuto
    def carregar(self, minutos):
        for i in range(minutos):
            if self.capacidade_bateria <= 100:
                self.capacidade_bateria += self.bateria_por_minuto
            else:
                self.capacidade_bateria = 100
                return f"A bateria atingiu {self.capacidade_bateria:.2f}!"
        return f"Após {minutos} minutos de carregamento o celular atingiu {self.capacidade_bateria:.2f}% de bateria."
meuCelular = Smartphone("Apple", "Iphone 11", 60, 1.2)
print(meuCelular.carregar(100))