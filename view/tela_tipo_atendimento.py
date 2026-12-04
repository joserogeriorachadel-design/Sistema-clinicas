import FreeSimpleGUI as sg


class TelaTipoAtendimento:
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

    def _valida_codigo(self, codigo_str: str) -> int:
        try:
            codigo = int(codigo_str.strip())
        except (ValueError, AttributeError):
            raise ValueError("Informe um número inteiro válido para o código!")
        if codigo < 0:
            raise ValueError("O código deve ser um número inteiro não negativo!")
        return codigo

    def init_opcoes(self):
        opcoes = [
            (1, "Cadastrar Tipo"),
            (2, "Alterar Tipo"),
            (3, "Listar Tipos"),
            (4, "Excluir Tipo"),
        ]

        layout = [
            [sg.Text("GERENCIAR TIPOS DE ATENDIMENTO", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Gerenciar Tipos de Atendimento", layout, element_justification="left")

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

    def seleciona_tipo(self) -> int:
        layout = [
            [sg.Text("Selecionar Tipo de Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Código do tipo de atendimento:", size=(26, 1)), sg.InputText(key="codigo", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Tipo", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return -1
            try:
                codigo = self._valida_codigo(values["codigo"])
                self.close()
                return codigo
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_tipo(self) -> dict:
        layout = [
            [sg.Text("Dados do Tipo de Atendimento", font=("Helvetica", 14, "bold"))],
            [sg.Text("Código:", size=(16, 1)), sg.InputText(key="codigo", size=(28, 1))],
            [sg.Text("Nome:", size=(16, 1)), sg.InputText(key="nome", size=(28, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastrar Tipo de Atendimento", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                return {
                    "codigo": -1,
                    "nome": ""
                }
            try:
                codigo = self._valida_codigo(values["codigo"])
                nome = values["nome"].strip()
                if not nome:
                    raise ValueError("O nome do tipo de atendimento é obrigatório!")

                self.close()
                return {
                    "codigo": codigo,
                    "nome": nome
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_novo_dado(self, campo: str) -> str:
        layout = [
            [sg.Text(f"Alterar {campo.capitalize()}", font=("Helvetica", 13, "bold"))],
            [sg.Text(f"Novo(a) {campo}:", size=(26, 1)), sg.InputText(key="valor", size=(28, 1))],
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

    def mostra_tipo(self, dados: dict) -> None:
        cabecalhos = ["Código", "Nome"]
        linhas = [[
            dados["codigo"],
            dados["nome"]
        ]]
        layout = [
            [sg.Text("Dados do Tipo de Atendimento", font=("Helvetica", 13, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[12, 32],
                justification="center",
                num_rows=3
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Tipo de Atendimento", layout)
        self.open()
        self.close()