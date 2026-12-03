from dao.dao import DAO
from model.profissional import Profissional


class ProfissionalDAO(DAO):
    def __init__(self):
        super().__init__("profissionais.pkl")

    def adiciona(self, profissional: Profissional):
        if isinstance(profissional, Profissional):
            super().adiciona(profissional.cpf, profissional)

    def atualiza(self, profissional: Profissional):
        if isinstance(profissional, Profissional):
            super().atualiza(profissional.cpf, profissional)

    def pega(self, cpf: str):
        if isinstance(cpf, str):
            return super().pega(cpf)

    def remove(self, cpf: str):
        if isinstance(cpf, str):
            super().remove(cpf)