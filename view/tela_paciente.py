import re
from datetime import datetime, date
import FreeSimpleGUI as sg


class TelaPaciente:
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

    def _valida_celular(self, celular: str, campo: str = "Celular") -> str:
        celular = celular.strip()
        if not re.fullmatch(r"\([0-9]{2}\) [0-9]{5}-[0-9]{4}", celular):
            raise ValueError(f"'{campo}' inválido! Use o formato (00) 00000-0000.")
        return celular

    def _valida_data_nascimento(self, data_str: str) -> date:
        try:
            data = datetime.strptime(data_str.strip(), "%d/%m/%Y").date()
        except (ValueError, AttributeError):
            raise ValueError("Data inválida! Use o formato DD/MM/AAAA.")
        if data > date.today():
            raise ValueError("A data de nascimento não pode ser futura!")
        return data

    def init_opcoes(self):
        opcoes = [
            (1, "Cadastrar Paciente"),
            (2, "Excluir Paciente"),
            (3, "Alterar Nome"),
            (4, "Alterar CPF"),
            (5, "Listar Pacientes"),
            (6, "Alterar Celular"),
            (7, "Alterar Data de Nascimento"),
        ]

        layout = [
            [sg.Text("GERENCIAR PACIENTES", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Gerenciar Pacientes", layout, element_justification="left")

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

    def pega_nova_data_nascimento(self) -> date:
        layout = [
            [sg.Text("Alterar Data de Nascimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Data de nascimento (DD/MM/AAAA):", size=(28, 1)), sg.InputText(key="data", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Data de Nascimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return date.today()
            try:
                data = self._valida_data_nascimento(values["data"])
                self.close()
                return data
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_paciente(self) -> dict:
        layout = [
            [sg.Text("Dados do Paciente", font=("Helvetica", 14, "bold"))],
            [sg.Text("Nome:", size=(28, 1)), sg.InputText(key="nome", size=(30, 1))],
            [sg.Text("CPF (000.000.000-00):", size=(28, 1)), sg.InputText(key="cpf", size=(30, 1))],
            [sg.Text("Celular ((00) 00000-0000):", size=(28, 1)), sg.InputText(key="celular", size=(30, 1))],
            [sg.Text("Data de Nascimento (DD/MM/AAAA):", size=(28, 1)), sg.InputText(key="data_nascimento", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastrar Paciente", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return {
                    "nome": "",
                    "cpf": "",
                    "celular": "",
                    "data_nascimento": date.today()
                }
            try:
                nome = values["nome"].strip()
                if not nome:
                    raise ValueError("O nome do paciente é obrigatório!")

                cpf = self._valida_cpf(values["cpf"])
                celular = self._valida_celular(values["celular"])
                data_nascimento = self._valida_data_nascimento(values["data_nascimento"])

                self.close()
                return {
                    "nome": nome,
                    "cpf": cpf,
                    "celular": celular,
                    "data_nascimento": data_nascimento
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_novo_dado(self, campo: str) -> str:
        dicas = {
            "cpf": "Novo CPF (000.000.000-00):",
            "celular": "Novo celular ((00) 00000-0000):",
            "nome": "Novo nome:"
        }
        rotulo = dicas.get(campo, f"Novo(a) {campo}:")

        layout = [
            [sg.Text(f"Alterar {campo.upper() if campo == 'cpf' else campo.capitalize()}", font=("Helvetica", 13, "bold"))],
            [sg.Text(rotulo, size=(26, 1)), sg.InputText(key="valor", size=(28, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window(f"Alterar {campo.capitalize()}", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            try:
                valor = values["valor"].strip()
                if campo == "cpf":
                    valor = self._valida_cpf(valor, "Novo CPF")
                elif campo == "celular":
                    valor = self._valida_celular(valor, "Novo celular")
                elif not valor:
                    raise ValueError(f"Informe um(a) {campo} válido(a)!")

                self.close()
                return valor
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def mostra_paciente(self, dados: dict) -> None:
        cabecalhos = ["Nome", "CPF", "Celular", "Data de Nascimento"]
        linhas = [[
            dados["nome"],
            dados["cpf"],
            dados["celular"],
            f"{dados['data_nascimento']:%d/%m/%Y}"
        ]]
        layout = [
            [sg.Text("Dados do Paciente", font=("Helvetica", 13, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[24, 16, 18, 18],
                justification="center",
                num_rows=3
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Paciente", layout)
        self.open()
        self.close()

    def seleciona_paciente(self) -> str:
        layout = [
            [sg.Text("Selecionar Paciente", font=("Helvetica", 13, "bold"))],
            [sg.Text("CPF do paciente (000.000.000-00):", size=(28, 1)), sg.InputText(key="cpf", size=(25, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Paciente", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            try:
                cpf = self._valida_cpf(values["cpf"], "CPF do paciente")
                self.close()
                return cpf
            except Exception as erro:
                self.mostra_mensagem(str(erro))