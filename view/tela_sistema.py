import FreeSimpleGUI as sg


class TelaSistema:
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
            (1, "Gerenciar Clínicas"),
            (2, "Gerenciar Pacientes"),
            (3, "Gerenciar Profissionais"),
            (4, "Gerenciar Tipos de Atendimento"),
            (5, "Gerenciar Procedimentos"),
            (6, "Gerenciar Atendimentos"),
            (7, "Relatórios"),
        ]

        layout = [
            [sg.Text("SISTEMA DE CLÍNICAS", font=("Helvetica", 16, "bold"), justification="center", expand_x=True)],
            [sg.HorizontalSeparator()],
        ]
        for codigo, texto in opcoes:
            layout.append([sg.Radio(f"{codigo} - {texto}", "RD_OPCAO", key=str(codigo), font=("Helvetica", 11))])

        layout.append([sg.HorizontalSeparator()])
        layout.append([
            sg.Button("Confirmar", size=(12, 1), bind_return_key=True),
            sg.Button("Encerrar", size=(12, 1))
        ])

        self.__window = sg.Window("Sistema de Clínicas", layout, element_justification="left")

    def tela_opcoes(self) -> int:
        self.init_opcoes()
        while True:
            button, values = self.open()
            if button in (sg.WIN_CLOSED, "Encerrar"):
                self.close()
                return 0

            if button == "Confirmar":
                for k, marcado in values.items():
                    if marcado:
                        self.close()
                        return int(k)
                self.mostra_mensagem("Selecione uma opção antes de confirmar!")