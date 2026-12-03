from dao.dao import DAO
from model.paciente import Paciente


class PacienteDAO(DAO):
    def __init__(self):
        super().__init__("pacientes.pkl")

    def adiciona(self, paciente: Paciente):
        if isinstance(paciente, Paciente):
            super().adiciona(paciente.cpf, paciente)

    def atualiza(self, paciente: Paciente):
        if isinstance(paciente, Paciente):
            super().atualiza(paciente.cpf, paciente)

    def pega(self, cpf: str):
        if isinstance(cpf, str):
            return super().pega(cpf)

    def remove(self, cpf: str):
        if isinstance(cpf, str):
            super().remove(cpf)