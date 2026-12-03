from dao.dao import DAO
from model.atendimento import Atendimento


class AtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("atendimentos.pkl")

    def adiciona(self, atendimento: Atendimento):
        if isinstance(atendimento, Atendimento):
            super().adiciona(atendimento.numero_atendimento, atendimento)

    def atualiza(self, atendimento: Atendimento):
        if isinstance(atendimento, Atendimento):
            super().atualiza(atendimento.numero_atendimento, atendimento)

    def pega(self, numero_atendimento: int):
        if isinstance(numero_atendimento, int):
            return super().pega(numero_atendimento)

    def remove(self, numero_atendimento: int):
        if isinstance(numero_atendimento, int):
            super().remove(numero_atendimento)