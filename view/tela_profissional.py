import re
import FreeSimpleGUI as sg


class TelaProfissional:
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

    def init_opcoes(self):
        opcoes = [
            (1, "Cadastrar Profissional"),
            (2, "Excluir Profissional"),
            (3, "Alterar Especialidade"),
            (4, "Alterar Registro Profissional"),
            (5, "Alterar Nome"),
            (6, "Alterar CPF"),
            (7, "Listar Profissionais"),
            (8, "Alterar Celular"),
        ]

        layout = [
            [sg.Text("GERENCIAR PROFISSIONAIS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Gerenciar Profissionais", layout, element_justification="left")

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

    def pega_dados_profissional(self) -> dict:
        layout = [
            [sg.Text("Dados do Profissional", font=("Helvetica", 14, "bold"))],
            [sg.Text("Nome:", size=(26, 1)), sg.InputText(key="nome", size=(30, 1))],
            [sg.Text("CPF (000.000.000-00):", size=(26, 1)), sg.InputText(key="cpf", size=(30, 1))],
            [sg.Text("Celular ((00) 00000-0000):", size=(26, 1)), sg.InputText(key="celular", size=(30, 1))],
            [sg.Text("Especialidade:", size=(26, 1)), sg.InputText(key="especialidade", size=(30, 1))],
            [sg.Text("Registro Profissional:", size=(26, 1)), sg.InputText(key="registro_profissional", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastrar Profissional", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return {
                    "nome": "",
                    "cpf": "",
                    "celular": "",
                    "especialidade": "",
                    "registro_profissional": ""
                }
            try:
                nome = values["nome"].strip()
                especialidade = values["especialidade"].strip()
                registro = values["registro_profissional"].strip()
                if not nome or not especialidade or not registro:
                    raise ValueError("Todos os campos são obrigatórios!")

                cpf = self._valida_cpf(values["cpf"])
                celular = self._valida_celular(values["celular"])

                self.close()
                return {
                    "nome": nome,
                    "cpf": cpf,
                    "celular": celular,
                    "especialidade": especialidade,
                    "registro_profissional": registro
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_novo_dado(self, campo: str) -> str:
        dicas = {
            "cpf": "Novo CPF (000.000.000-00):",
            "celular": "Novo celular ((00) 00000-0000):",
            "registro": "Novo registro profissional:",
            "especialidade": "Nova especialidade:",
            "nome": "Novo nome:"
        }
        rotulo = dicas.get(campo, f"Novo(a) {campo}:")
        titulo = campo.upper() if campo == "cpf" else campo.capitalize()

        layout = [
            [sg.Text(f"Alterar {titulo}", font=("Helvetica", 13, "bold"))],
            [sg.Text(rotulo, size=(26, 1)), sg.InputText(key="valor", size=(28, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window(f"Alterar {titulo}", layout)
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

    def mostra_profissional(self, dados: dict) -> None:
        cabecalhos = ["Nome", "CPF", "Celular", "Especialidade", "Registro"]
        linhas = [[
            dados["nome"],
            dados["cpf"],
            dados["celular"],
            dados["especialidade"],
            dados["registro_profissional"]
        ]]
        layout = [
            [sg.Text("Dados do Profissional", font=("Helvetica", 13, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[22, 16, 18, 18, 14],
                justification="center",
                num_rows=3
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Profissional", layout)
        self.open()
        self.close()

    def seleciona_profissional(self, tipo: str = "CPF") -> str:
        eh_cpf = tipo.upper() == "CPF"
        rotulo = "CPF do profissional (000.000.000-00):" if eh_cpf else f"Digite o {tipo} do profissional:"

        layout = [
            [sg.Text("Selecionar Profissional", font=("Helvetica", 13, "bold"))],
            [sg.Text(rotulo, size=(32, 1)), sg.InputText(key="identificador", size=(24, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Profissional", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return ""
            try:
                identificador = values["identificador"].strip()
                if eh_cpf:
                    identificador = self._valida_cpf(identificador, "CPF do profissional")
                elif not identificador:
                    raise ValueError(f"Informe o {tipo} do profissional!")

                self.close()
                return identificador
            except Exception as erro:
                self.mostra_mensagem(str(erro))