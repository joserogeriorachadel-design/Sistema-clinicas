from dao.dao import DAO
from model.tipoatendimento import TipoAtendimento


class TipoAtendimentoDAO(DAO):
    def __init__(self):
        super().__init__("tipos_atendimento.pkl")

    def adiciona(self, tipo_atendimento: TipoAtendimento):
        if isinstance(tipo_atendimento, TipoAtendimento):
            super().adiciona(tipo_atendimento.codigo, tipo_atendimento)

    def atualiza(self, tipo_atendimento: TipoAtendimento):
        if isinstance(tipo_atendimento, TipoAtendimento):
            super().atualiza(tipo_atendimento.codigo, tipo_atendimento)

    def pega(self, codigo: int):
        if isinstance(codigo, int):
            return super().pega(codigo)

    def remove(self, codigo: int):
        if isinstance(codigo, int):
            super().remove(codigo)