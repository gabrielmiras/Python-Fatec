class Instrumento:
    def tocar(self):
        pass

class Violao(Instrumento):
    def tocar(self):
        print("Tocando acordes suaves no violão.")

class Bateria(Instrumento):
    def tocar(self):
        print("Tocando ritmo acelerado na bateria.")

violao = Violao()
bateria = Bateria()

violao.tocar()
bateria.tocar()