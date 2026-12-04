import re
from datetime import datetime, date as Date, time as Time
import FreeSimpleGUI as sg
from exceptions.valor_invalido_exception import ValorInvalidoException


class OperacaoCanceladaException(Exception):
    pass


class TelaAtendimento:
    def __init__(self):
        self.__window = None
        sg.theme("LightBlue2")

    def close(self):
        if self.__window is not None:
            self.__window.Close()
            self.__window = None

    def open(self):
        button, values = self.__window.Read()
        return button, values

    def mostra_mensagem(self, mensagem: str) -> None:
        sg.Popup("Aviso", mensagem, font=("Helvetica", 11))

    def _parse_int(self, valor_str: str, nome_campo: str) -> int:
        try:
            return int(valor_str.strip())
        except (ValueError, AttributeError):
            raise ValueError(f"'{nome_campo}' inválido! Digite um número inteiro.")

    def _parse_float(self, valor_str: str, nome_campo: str) -> float:
        try:
            valor = float(valor_str.strip().replace(",", "."))
        except (ValueError, AttributeError):
            raise ValueError(f"'{nome_campo}' inválido! Digite um número decimal.")
        if valor <= 0:
            raise ValorInvalidoException(valor)
        return valor

    def _parse_data(self, data_str: str, nome_campo: str = "Data") -> Date:
        try:
            return datetime.strptime(data_str.strip(), "%d/%m/%Y").date()
        except (ValueError, AttributeError):
            raise ValueError(f"'{nome_campo}' inválida! Use o formato DD/MM/AAAA.")

    def _parse_horario(self, hora_str: str, nome_campo: str = "Horário") -> Time:
        try:
            return datetime.strptime(hora_str.strip(), "%H:%M").time()
        except (ValueError, AttributeError):
            raise ValueError(f"'{nome_campo}' inválido! Use o formato HH:MM.")

    def _valida_cpf(self, cpf: str, campo: str = "CPF") -> str:
        cpf = cpf.strip()
        if not re.fullmatch(r"[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}", cpf):
            raise ValueError(f"'{campo}' inválido! Use o formato 000.000.000-00.")
        return cpf

    def _valida_celular(self, celular: str, campo: str = "Celular") -> str:
        celular = celular.strip()
        if not re.fullmatch(r"\([0-9]{2}\) [0-9]{5}-[0-9]{4}", celular):
            raise ValueError(f"'{campo}' inválido! Use o formato (00) 00000-0000.")
        return celular

    def init_opcoes(self):
        opcoes = [
            (1, "Agendar Atendimento"),
            (2, "Reagendar Atendimento"),
            (3, "Cancelar Atendimento"),
            (4, "Incluir Procedimento em Atendimento"),
            (5, "Registrar Pagamento"),
            (6, "Listar Atendimentos"),
            (7, "Listar Pagamentos de Atendimento"),
            (8, "Alterar Pagamento de Atendimento"),
            (9, "Excluir Pagamento de Atendimento"),
            (10, "Listar Procedimentos de Atendimento"),
            (11, "Excluir Procedimento de Atendimento"),
            (12, "Alterar Dados do Atendimento"),
        ]

        layout = [
            [sg.Text("MENU DE ATENDIMENTOS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Menu de Atendimentos", layout, element_justification="left")

    def tela_opcoes(self) -> int:
        self.init_opcoes()
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Voltar"):
                self.close()
                return 0

            if button == "Confirmar":
                for k, marcado in values.items():
                    if marcado:
                        self.close()
                        return int(k)
                self.mostra_mensagem("Selecione uma opção antes de confirmar!")

    def init_dados_agendamento(self):
        layout = [
            [sg.Text("Dados do Agendamento", font=("Helvetica", 14, "bold"))],
            [sg.Text("Nome da Clínica:", size=(26, 1)), sg.InputText(key="nome_clinica", size=(30, 1))],
            [sg.Text("CPF do Paciente:", size=(26, 1)), sg.InputText(key="cpf_paciente", size=(30, 1))],
            [sg.Text("CPF do Profissional:", size=(26, 1)), sg.InputText(key="cpf_profissional", size=(30, 1))],
            [sg.Text("Código do Tipo Atendimento:", size=(26, 1)), sg.InputText(key="codigo_tipo", size=(30, 1))],
            [sg.Text("Data (DD/MM/AAAA):", size=(26, 1)), sg.InputText(key="data", size=(30, 1))],
            [sg.Text("Horário de Início (HH:MM):", size=(26, 1)), sg.InputText(key="hora_inicio", size=(30, 1))],
            [sg.Text("Horário de Término (HH:MM):", size=(26, 1)), sg.InputText(key="hora_fim", size=(30, 1))],
            [sg.Text("Valor Base (R$):", size=(26, 1)), sg.InputText(key="valor", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Agendar Atendimento", layout)

    def pega_dados_agendamento(self) -> dict:
        self.init_dados_agendamento()
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()

            try:
                nome_clinica = values["nome_clinica"].strip()
                cpf_paciente = values["cpf_paciente"].strip()
                cpf_profissional = values["cpf_profissional"].strip()
                if not nome_clinica or not cpf_paciente or not cpf_profissional:
                    raise ValueError("Preencha clínica, CPF do paciente e CPF do profissional!")

                dados = {
                    "nome_clinica": nome_clinica,
                    "cpf_paciente": cpf_paciente,
                    "cpf_profissional": cpf_profissional,
                    "codigo_tipo": self._parse_int(values["codigo_tipo"], "Código do tipo de atendimento"),
                    "data": self._parse_data(values["data"], "Data do atendimento"),
                    "hora_inicio": self._parse_horario(values["hora_inicio"], "Horário de início"),
                    "hora_fim": self._parse_horario(values["hora_fim"], "Horário de término"),
                    "valor": self._parse_float(values["valor"], "Valor base do atendimento")
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def init_dados_acompanhante(self):
        layout = [
            [sg.Text("Dados do Acompanhante (Paciente Menor)", font=("Helvetica", 13, "bold"))],
            [sg.Text("CPF (000.000.000-00):", size=(28, 1)), sg.InputText(key="cpf", size=(30, 1))],
            [sg.Text("Nome do Acompanhante:", size=(28, 1)), sg.InputText(key="nome", size=(30, 1))],
            [sg.Text("Celular ((00) 00000-0000):", size=(28, 1)), sg.InputText(key="celular", size=(30, 1))],
            [sg.Text("Data Nascimento (DD/MM/AAAA):", size=(28, 1)), sg.InputText(key="data_nascimento", size=(30, 1))],
            [sg.Text("Relação com o Paciente:", size=(28, 1)), sg.InputText(key="relacao_paciente", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastro de Acompanhante", layout)

    def pega_dados_acompanhante(self) -> dict:
        self.init_dados_acompanhante()
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()

            try:
                nome = values["nome"].strip()
                relacao_paciente = values["relacao_paciente"].strip()
                if not nome or not relacao_paciente:
                    raise ValueError("Preencha todos os campos do acompanhante!")

                cpf = self._valida_cpf(values["cpf"], "CPF do acompanhante")
                celular = self._valida_celular(values["celular"], "Celular do acompanhante")
                data_nascimento = self._parse_data(values["data_nascimento"], "Data de nascimento")

                dados = {
                    "cpf": cpf,
                    "nome": nome,
                    "celular": celular,
                    "data_nascimento": data_nascimento,
                    "relacao_paciente": relacao_paciente
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def seleciona_atendimento(self) -> int:
        layout = [
            [sg.Text("Selecionar Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Número do Atendimento:", size=(22, 1)), sg.InputText(key="numero", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Atendimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                num = self._parse_int(values["numero"], "Número do atendimento")
                self.close()
                return num
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def seleciona_procedimento(self) -> str:
        layout = [
            [sg.Text("Incluir Procedimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Descrição do Procedimento:", size=(24, 1)), sg.InputText(key="descricao", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Procedimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            desc = values["descricao"].strip()
            if desc:
                self.close()
                return desc
            self.mostra_mensagem("Informe a descrição do procedimento!")

    def seleciona_indice(self, label: str) -> int:
        layout = [
            [sg.Text(f"Selecionar {label}", font=("Helvetica", 13, "bold"))],
            [sg.Text(f"{label} (índice):", size=(24, 1)), sg.InputText(key="indice", size=(15, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Índice", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                idx = self._parse_int(values["indice"], label)
                self.close()
                return idx
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_reagendamento(self) -> dict:
        layout = [
            [sg.Text("Reagendar Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Nova Data (DD/MM/AAAA):", size=(25, 1)), sg.InputText(key="data", size=(25, 1))],
            [sg.Text("Novo Início (HH:MM):", size=(25, 1)), sg.InputText(key="hora_inicio", size=(25, 1))],
            [sg.Text("Novo Término (HH:MM):", size=(25, 1)), sg.InputText(key="hora_fim", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Reagendamento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                dados = {
                    "data": self._parse_data(values["data"], "Nova data"),
                    "hora_inicio": self._parse_horario(values["hora_inicio"], "Novo horário de início"),
                    "hora_fim": self._parse_horario(values["hora_fim"], "Novo horário de término")
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def seleciona_forma_pagamento(self) -> int:
        layout = [
            [sg.Text("Forma de Pagamento", font=("Helvetica", 13, "bold"))],
            [sg.Radio("1 - Dinheiro", "RD_PAG", key="1", default=True)],
            [sg.Radio("2 - Pix", "RD_PAG", key="2")],
            [sg.Radio("3 - Cartão", "RD_PAG", key="3")],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Forma de Pagamento", layout)
        button, values = self.open()
        self.close()
        if button in (sg.WIN_CLOSED, "Cancelar"):
            return 0
        for k, marcado in values.items():
            if marcado:
                return int(k)
        return 0

    def pega_dados_dinheiro(self) -> dict:
        layout = [
            [sg.Text("Pagamento em Dinheiro", font=("Helvetica", 13, "bold"))],
            [sg.Text("Data (DD/MM/AAAA):", size=(22, 1)), sg.InputText(key="data", size=(25, 1))],
            [sg.Text("Valor (R$):", size=(22, 1)), sg.InputText(key="valor", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Pagamento Dinheiro", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                dados = {
                    "data": self._parse_data(values["data"], "Data do pagamento"),
                    "valor_pagamento": self._parse_float(values["valor"], "Valor do pagamento")
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_pix(self) -> dict:
        layout = [
            [sg.Text("Pagamento via Pix", font=("Helvetica", 13, "bold"))],
            [sg.Text("Data (DD/MM/AAAA):", size=(22, 1)), sg.InputText(key="data", size=(25, 1))],
            [sg.Text("Valor (R$):", size=(22, 1)), sg.InputText(key="valor", size=(25, 1))],
            [sg.Text("CPF do Pagador:", size=(22, 1)), sg.InputText(key="cpf", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Pagamento Pix", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                cpf = values["cpf"].strip()
                if not cpf:
                    raise ValueError("Informe o CPF do pagador!")
                dados = {
                    "data": self._parse_data(values["data"], "Data do pagamento"),
                    "valor_pagamento": self._parse_float(values["valor"], "Valor do pagamento"),
                    "cpf": cpf
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_cartao(self) -> dict:
        bandeiras = ["Visa", "Mastercard", "Elo", "American Express", "Hipercard"]
        layout = [
            [sg.Text("Pagamento com Cartão", font=("Helvetica", 13, "bold"))],
            [sg.Text("Data (DD/MM/AAAA):", size=(22, 1)), sg.InputText(key="data", size=(25, 1))],
            [sg.Text("Valor (R$):", size=(22, 1)), sg.InputText(key="valor", size=(25, 1))],
            [sg.Text("Bandeira:", size=(22, 1)), sg.Combo(bandeiras, default_value="Visa", key="bandeira", size=(23, 1))],
            [sg.Text("Número do Cartão:", size=(22, 1)), sg.InputText(key="numero", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Pagamento Cartão", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                bandeira = str(values["bandeira"]).strip()
                numero = values["numero"].strip()
                if not bandeira or not numero:
                    raise ValueError("Informe a bandeira e o número do cartão!")
                dados = {
                    "data": self._parse_data(values["data"], "Data do pagamento"),
                    "valor_pagamento": self._parse_float(values["valor"], "Valor do pagamento"),
                    "bandeira": bandeira,
                    "numero": numero
                }
                self.close()
                return dados
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_alteracao_pagamento(self) -> dict:
        layout = [
            [sg.Text("Alterar Pagamento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Novo Valor (R$):", size=(20, 1)), sg.InputText(key="valor", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Alterar Pagamento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                valor = self._parse_float(values["valor"], "Novo valor do pagamento")
                self.close()
                return {"valor": valor}
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def mostra_atendimentos(self, lista_dados: list) -> None:
        cabecalhos = ["Nº", "Clínica", "Paciente", "Profissional", "Data", "Horário", "Tipo", "Total", "Restante", "Pago"]
        linhas = [
            [
                d["numero_atendimento"],
                d["clinica"],
                d["paciente"],
                d["profissional"],
                d["data"],
                f"{d['hora_inicio']}-{d['hora_fim']}",
                d["tipo"],
                f"R$ {d['valor_total']:.2f}",
                f"R$ {d['valor_restante']:.2f}",
                d["pago"]
            ]
            for d in lista_dados
        ]
        layout = [
            [sg.Text("Atendimentos Cadastrados", font=("Helvetica", 14, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[5, 16, 16, 16, 11, 12, 14, 10, 10, 6],
                justification="center",
                num_rows=min(max(len(linhas), 4), 15)
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Lista de Atendimentos", layout)
        self.open()
        self.close()

    def mostra_atendimento(self, dados: dict) -> None:
        self.mostra_atendimentos([dados])

    def mostra_pagamentos(self, pagamentos: list) -> None:
        linhas = [[i, str(item)] for i, item in enumerate(pagamentos)]
        layout = [
            [sg.Text("Pagamentos do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=["Índice", "Detalhes do Pagamento"], auto_size_columns=False,
                      col_widths=[8, 55], justification="left", num_rows=min(max(len(linhas), 3), 10))],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Lista de Pagamentos", layout)
        self.open()
        self.close()

    def mostra_procedimentos(self, procedimentos: list) -> None:
        linhas = [[i, str(item)] for i, item in enumerate(procedimentos)]
        layout = [
            [sg.Text("Procedimentos do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(values=linhas, headings=["Índice", "Procedimento"], auto_size_columns=False,
                      col_widths=[8, 55], justification="left", num_rows=min(max(len(linhas), 3), 10))],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Lista de Procedimentos", layout)
        self.open()
        self.close()

    def pega_dados_alteracao(self) -> dict:
        layout = [
            [sg.Text("Alterar Dados do Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("(Deixe em branco os campos que deseja manter)", font=("Helvetica", 9, "italic"))],
            [sg.Text("Novo CPF do Profissional:", size=(28, 1)), sg.InputText(key="cpf_profissional", size=(25, 1))],
            [sg.Text("Novo Código Tipo Atendimento:", size=(28, 1)), sg.InputText(key="codigo_tipo", size=(25, 1))],
            [sg.Text("Novo Valor Base (R$):", size=(28, 1)), sg.InputText(key="valor", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Alterar Atendimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()

            try:
                cpf_prof = values["cpf_profissional"].strip()
                cod_str = values["codigo_tipo"].strip()
                val_str = values["valor"].strip()

                codigo_tipo = self._parse_int(cod_str, "Código do tipo de atendimento") if cod_str else None
                valor = self._parse_float(val_str, "Valor base") if val_str else None

                self.close()
                return {
                    "cpf_profissional": cpf_prof if cpf_prof else None,
                    "codigo_tipo": codigo_tipo,
                    "valor": valor
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))