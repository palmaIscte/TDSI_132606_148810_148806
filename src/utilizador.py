class Utilizador:
    def __init__(self, username, hashPassword, salt):
        self.__username = username
        self.__hashPassword = hashPassword
        self.__salt = salt
        self.__notas = []

    def getUsername(self):
        return self.__username

    def setUsername(self, username):
        self.__username = username

    def getHashPassword(self):
        return self.__hashPassword

    def setHashPassword(self, hashPassword):
        self.__hashPassword = hashPassword

    def getSalt(self):
        return self.__salt

    def setSalt(self, salt):
        self.__salt = salt

    def getNotas(self):
        return self.__notas

    def adicionarNota(self, nota):
        self.__notas.append(nota)

    def __str__(self):
        return f"{self.__username} tem {len(self.__notas)} notas"

    def to_dict(self):
        lista = []
        for nota in self.__notas:
            lista.append(nota.to_dict())
        return {
            "hash_password": self.__hashPassword,
            "salt": self.__salt,
            "notas": lista
        }