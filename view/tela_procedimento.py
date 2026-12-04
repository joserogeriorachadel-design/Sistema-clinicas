import math
import re
import FreeSimpleGUI as sg


class TelaProcedimento:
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

    def mostra_mensagem(self, msg: str) -> None:
        if msg and msg.strip():
            sg.Popup("Aviso", msg, font=("Helvetica", 11))

    def _valida_cpf(self, cpf: str, campo: str = "CPF") -> str:
        cpf = cpf.strip()
        if not re.fullmatch(r"[0-9]{3}\.[0-9]{3}\.[0-9]{3}-[0-9]{2}", cpf):
            raise ValueError(f"'{campo}' inválido! Use o formato 000.000.000-00.")
        return cpf

    def _valida_custo(self, custo_str: str) -> float:
        try:
            custo = float(custo_str.strip().replace(",", "."))
        except (ValueError, AttributeError):
            raise ValueError("Custo inválido! Digite um número válido.")
        if not (0 <= custo < math.inf):
            raise ValueError("Informe um custo não negativo e finito!")
        return custo

    def init_opcoes(self):
        opcoes = [
            (1, "Cadastrar Procedimento"),
            (2, "Excluir Procedimento"),
            (3, "Alterar Descrição"),
            (4, "Alterar Custo"),
            (5, "Alterar Profissional"),
            (6, "Listar Procedimentos"),
        ]

        layout = [
            [sg.Text("GERENCIAR PROCEDIMENTOS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Gerenciar Procedimentos", layout, element_justification="left")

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

    def pega_novo_dado(self, campo: str) -> str:
        layout = [
            [sg.Text(f"Alterar {campo.capitalize()}", font=("Helvetica", 13, "bold"))],
            [sg.Text(f"Novo(a) {campo}:", size=(20, 1)), sg.InputText(key="valor", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window(f"Alterar {campo.capitalize()}", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            valor = values["valor"].strip()
            if valor:
                self.close()
                return valor
            self.mostra_mensagem(f"Informe um(a) {campo} válido(a)!")

    def pega_custo(self) -> float:
        layout = [
            [sg.Text("Informar Custo", font=("Helvetica", 13, "bold"))],
            [sg.Text("Custo (R$):", size=(18, 1)), sg.InputText(key="custo", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Custo do Procedimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return -1.0
            try:
                custo = self._valida_custo(values["custo"])
                self.close()
                return custo
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_procedimento(self) -> dict:
        layout = [
            [sg.Text("Dados do Procedimento", font=("Helvetica", 14, "bold"))],
            [sg.Text("Descrição:", size=(18, 1)), sg.InputText(key="descricao", size=(32, 1))],
            [sg.Text("Custo (R$):", size=(18, 1)), sg.InputText(key="custo", size=(32, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastrar Procedimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return {
                    "descricao": "",
                    "custo": -1.0
                }
            try:
                descricao = values["descricao"].strip()
                if not descricao:
                    raise ValueError("A descrição do procedimento é obrigatória!")

                custo = self._valida_custo(values["custo"])
                self.close()
                return {
                    "descricao": descricao,
                    "custo": custo
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def seleciona_procedimento(self) -> str:
        layout = [
            [sg.Text("Selecionar Procedimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Descrição do procedimento:", size=(24, 1)), sg.InputText(key="descricao", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Procedimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            descricao = values["descricao"].strip()
            if descricao:
                self.close()
                return descricao
            self.mostra_mensagem("Informe a descrição do procedimento!")

    def seleciona_profissional(self) -> str:
        layout = [
            [sg.Text("Selecionar Profissional Responsável", font=("Helvetica", 13, "bold"))],
            [sg.Text("CPF (000.000.000-00):", size=(22, 1)), sg.InputText(key="cpf", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Profissional", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            try:
                cpf = self._valida_cpf(values["cpf"], "CPF do profissional responsável")
                self.close()
                return cpf
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def mostra_procedimento(self, dados: dict) -> None:
        cabecalhos = ["Descrição", "Custo", "Profissional Responsável"]
        linhas = [[
            dados["descricao"],
            f"R$ {dados['custo']:.2f}",
            dados["profissional"]
        ]]
        layout = [
            [sg.Text("Dados do Procedimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[28, 14, 24],
                justification="center",
                num_rows=3
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Procedimento", layout)
        self.open()
        self.close()