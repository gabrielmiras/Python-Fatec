class LivroBiblioteca:
    def __init__(self, titulo, autor, disponivel):
        self.titulo = titulo
        self. autor = autor
        self.disponivel = disponivel
    def emprestar(self):
        if self.disponivel == True:
            self.disponivel = False
            return f"{self.titulo} Emprestado com sucesso!"
        elif self.disponivel == False:
            return f"Não foi possivel emprestar o {self.titulo}..."
livro1 = LivroBiblioteca("Livro Teste", "Autor teste", True)
livro2 = LivroBiblioteca("Livro Teste2", "Autor teste", False)
print(livro1.emprestar())
print(livro2.emprestar())