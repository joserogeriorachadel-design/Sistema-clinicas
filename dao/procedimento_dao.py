from dao.dao import DAO
from model.procedimento import Procedimento


class ProcedimentoDAO(DAO):
    def __init__(self):
        super().__init__("procedimentos.pkl")

    def adiciona(self, procedimento: Procedimento):
        if isinstance(procedimento, Procedimento):
            super().adiciona(procedimento.descricao, procedimento)

    def atualiza(self, procedimento: Procedimento):
        if isinstance(procedimento, Procedimento):
            super().atualiza(procedimento.descricao, procedimento)

    def pega(self, descricao: str):
        if isinstance(descricao, str):
            return super().pega(descricao)

    def remove(self, descricao: str):
        if isinstance(descricao, str):
            super().remove(descricao)