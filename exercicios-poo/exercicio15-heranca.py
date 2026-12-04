class Animal():
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    def fazerSom(self):
        return "Animal não definido"
class Gato(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca = raca
    def fazerSom(self):
        return "Miau"
meu_animal = Gato("barriguinha", 67, "de rua")
print(meu_animal.fazerSom())