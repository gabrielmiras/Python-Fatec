class Documento():
    def imprimir(self):
        pass
class DocumentoPDF(Documento):
    def imprimir(self):
        print("Imprimindo seu documento PDF...")
class DocumentoWord(Documento):
    def imprimir(self):
        print("Imprimindo seu documento Word...")
def realizarImpressao(Documento):
    Documento.imprimir()
meu_pdf = DocumentoPDF()
meu_word = DocumentoWord()

realizarImpressao(meu_pdf)
realizarImpressao(meu_word)