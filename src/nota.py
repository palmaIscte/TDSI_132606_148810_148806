class Nota:
    def __init__(self, titulo_cifrado, conteudo_cifrado):
        self.__titulo_cifrado = titulo_cifrado
        self.__conteudo_cifrado = conteudo_cifrado

    def getTituloCifrado(self):
        return self.__titulo_cifrado

    def setTituloCifrado(self, titulo_cifrado):
        self.__titulo_cifrado = titulo_cifrado

    def getConteudoCifrado(self):
        return self.__conteudo_cifrado

    def setConteudoCifrado(self, conteudo_cifrado):
        self.__conteudo_cifrado = conteudo_cifrado

    def __str__(self):
        return f"Nota cifrada: {self.__titulo_cifrado}"

    def to_dict(self):
        return {
            "titulo_cifrado": self.__titulo_cifrado,
            "conteudo_cifrado": self.__conteudo_cifrado
        }