from datetime import datetime, time
import FreeSimpleGUI as sg


class OperacaoCanceladaException(Exception):
    def __init__(self):
        super().__init__("")


class TelaClinica:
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

    def _parse_horario(self, hora_str: str, nome_campo: str = "Horário") -> time:
        try:
            return datetime.strptime(hora_str.strip(), "%H:%M").time()
        except (ValueError, AttributeError):
            raise ValueError(f"'{nome_campo}' inválido! Use o formato HH:MM.")

    def init_opcoes(self):
        opcoes = [
            (1, "Cadastrar Clínica"),
            (2, "Excluir Clínica"),
            (3, "Alterar Horário"),
            (4, "Listar Clínicas Abertas"),
            (5, "Listar Todas as Clínicas"),
            (6, "Alterar Nome"),
            (7, "Alterar Cidade"),
            (8, "Alterar Descrição"),
        ]

        layout = [
            [sg.Text("GERENCIAR CLÍNICAS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Gerenciar Clínicas", layout, element_justification="left")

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

    def pega_horario(self, campo: str) -> time:
        layout = [
            [sg.Text(campo, font=("Helvetica", 13, "bold"))],
            [sg.Text(f"{campo} (HH:MM):", size=(25, 1)), sg.InputText(key="horario", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window(campo, layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                hora = self._parse_horario(values["horario"], campo)
                self.close()
                return hora
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_novos_horarios(self) -> dict:
        layout = [
            [sg.Text("Horário de Funcionamento", font=("Helvetica", 13, "bold"))],
            [sg.Text("Horário de abertura (HH:MM):", size=(27, 1)), sg.InputText(key="abertura", size=(20, 1))],
            [sg.Text("Horário de fechamento (HH:MM):", size=(27, 1)), sg.InputText(key="fechamento", size=(20, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Alterar Horário", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                abertura = self._parse_horario(values["abertura"], "Horário de abertura")
                fechamento = self._parse_horario(values["fechamento"], "Horário de fechamento")
                if abertura >= fechamento:
                    raise ValueError("O fechamento deve ser posterior à abertura!")
                self.close()
                return {
                    "abertura": abertura,
                    "fechamento": fechamento
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

    def pega_dados_clinica(self) -> dict:
        layout = [
            [sg.Text("Dados da Clínica", font=("Helvetica", 14, "bold"))],
            [sg.Text("Nome:", size=(27, 1)), sg.InputText(key="nome", size=(30, 1))],
            [sg.Text("Cidade:", size=(27, 1)), sg.InputText(key="cidade", size=(30, 1))],
            [sg.Text("Descrição:", size=(27, 1)), sg.InputText(key="descricao", size=(30, 1))],
            [sg.Text("Horário de abertura (HH:MM):", size=(27, 1)), sg.InputText(key="abertura", size=(30, 1))],
            [sg.Text("Horário de fechamento (HH:MM):", size=(27, 1)), sg.InputText(key="fechamento", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Cadastrar Clínica", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            try:
                nome = values["nome"].strip()
                cidade = values["cidade"].strip()
                descricao = values["descricao"].strip()
                if not nome or not cidade:
                    raise ValueError("Nome e cidade são obrigatórios!")

                abertura = self._parse_horario(values["abertura"], "Horário de abertura")
                fechamento = self._parse_horario(values["fechamento"], "Horário de fechamento")
                if abertura >= fechamento:
                    raise ValueError("O fechamento deve ser posterior à abertura!")

                self.close()
                return {
                    "nome": nome,
                    "cidade": cidade,
                    "descricao": descricao,
                    "abertura": abertura,
                    "fechamento": fechamento
                }
            except Exception as erro:
                self.mostra_mensagem(str(erro))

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
                raise OperacaoCanceladaException()
            valor = values["valor"].strip()
            if valor:
                self.close()
                return valor
            self.mostra_mensagem(f"Informe um(a) {campo} válido(a)!")

    def mostra_clinica(self, dados: dict) -> None:
        cabecalhos = ["Nome", "Cidade", "Descrição", "Abertura", "Fechamento"]
        linhas = [[
            dados["nome"],
            dados["cidade"],
            dados["descricao"],
            f"{dados['abertura']:%H:%M}",
            f"{dados['fechamento']:%H:%M}"
        ]]
        layout = [
            [sg.Text("Dados da Clínica", font=("Helvetica", 13, "bold"))],
            [sg.Table(
                values=linhas,
                headings=cabecalhos,
                auto_size_columns=False,
                col_widths=[18, 16, 25, 10, 11],
                justification="center",
                num_rows=3
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window("Clínica", layout)
        self.open()
        self.close()

    def seleciona_clinica(self) -> str:
        layout = [
            [sg.Text("Selecionar Clínica", font=("Helvetica", 13, "bold"))],
            [sg.Text("Nome da clínica:", size=(18, 1)), sg.InputText(key="nome", size=(30, 1))],
            [sg.Button("Confirmar", size=(12, 1), bind_return_key=True), sg.Button("Cancelar", size=(12, 1))]
        ]
        self.__window = sg.Window("Selecionar Clínica", layout)
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Cancelar"):
                self.close()
                raise OperacaoCanceladaException()
            nome = values["nome"].strip()
            if nome:
                self.close()
                return nome
            self.mostra_mensagem("Informe o nome da clínica!")