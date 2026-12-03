import pickle
from abc import ABC, abstractmethod


class DAO(ABC):
    @abstractmethod
    def __init__(self, nome_arquivo=""):
        self.__nome_arquivo = nome_arquivo
        self.__dados = {}
        try:
            self.__carregar()
        except FileNotFoundError:
            self.__salvar()

    def __salvar(self):
        with open(self.__nome_arquivo, "wb") as arquivo:
            pickle.dump(self.__dados, arquivo)

    def __carregar(self):
        with open(self.__nome_arquivo, "rb") as arquivo:
            self.__dados = pickle.load(arquivo)

    def adiciona(self, chave, objeto):
        self.__dados[chave] = objeto
        self.__salvar()

    def atualiza(self, chave, objeto):
        if chave in self.__dados:
            self.__dados[chave] = objeto
            self.__salvar()

    def pega(self, chave):
        return self.__dados.get(chave)

    def remove(self, chave):
        if chave in self.__dados:
            self.__dados.pop(chave)
            self.__salvar()

    def pega_todos(self):
        return list(self.__dados.values())