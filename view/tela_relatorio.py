import FreeSimpleGUI as sg


class TelaRelatorio:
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

    def init_opcoes(self):
        opcoes = [
            (1, "Clínicas com Maior Número de Atendimentos"),
            (2, "Atendimentos Mais Caros e Mais Baratos"),
            (3, "Procedimentos Mais Realizados (Populares)"),
            (4, "Procedimentos Mais Caros e Mais Baratos"),
        ]

        layout = [
            [sg.Text("RELATÓRIOS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Voltar", size=(12, 1))
        ])

        self.__window = sg.Window("Relatórios", layout, element_justification="left")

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

    def mostra_relatorio(self, titulo: str, dados: list) -> None:
        linhas = [[item] for item in dados]
        largura = min(max((len(item) for item in dados), default=50) + 4, 110)

        layout = [
            [sg.Text(titulo, font=("Helvetica", 14, "bold"), justification="center", expand_x=True)],
            [sg.Table(
                values=linhas,
                headings=["Resultado"],
                auto_size_columns=False,
                col_widths=[largura],
                justification="left",
                num_rows=min(max(len(linhas), 4), 15)
            )],
            [sg.Button("Fechar", size=(12, 1), bind_return_key=True)]
        ]
        self.__window = sg.Window(titulo, layout)
        self.open()
        self.close()