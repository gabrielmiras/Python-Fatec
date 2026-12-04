class Produto:
    def __init__ (self,nome,preco,qtd_estoque):
        self.nome = nome
        self.__preco = preco
        self.qtd_estoque = qtd_estoque
    def valor_total_estoque(self):
        return f"{self.__preco * self.qtd_estoque} reais em {self.nome} presentes no estoque."
    def mudarValor(self, novovalor): # Setter
        self.__preco = novovalor
detergente = Produto("Detergente", 10.50, 23)
arroz = Produto("Arroz", 32, 15)
feijao = Produto("Feijão", 23, 18)
print(detergente.valor_total_estoque())
print(arroz.valor_total_estoque())
print(feijao.valor_total_estoque())
#detergente.mudarValor(15) ## Teste do Setter
#print(detergente.valor_total_estoque())