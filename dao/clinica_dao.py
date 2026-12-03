from dao.dao import DAO
from model.clinica import Clinica


class ClinicaDAO(DAO):
    def __init__(self):
        super().__init__("clinicas.pkl")

    def adiciona(self, clinica: Clinica):
        if isinstance(clinica, Clinica):
            super().adiciona(clinica.nome, clinica)

    def atualiza(self, clinica: Clinica):
        if isinstance(clinica, Clinica):
            super().atualiza(clinica.nome, clinica)

    def pega(self, nome: str):
        if isinstance(nome, str):
            return super().pega(nome)

    def remove(self, nome: str):
        if isinstance(nome, str):
            super().remove(nome)