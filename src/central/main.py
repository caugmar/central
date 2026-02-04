from textual.app import App
from textual.containers import HorizontalGroup, VerticalScroll, VerticalGroup
from textual.widgets import (
    Button, Digits, Footer, Header, Input, MaskedInput, Label, Placeholder
)


class CentralApp(App):
    CSS_PATH = "main.tcss"
    BINDINGS = [("f1", "ajuda", "Ajuda"),
                ("ctrl+q", "quit", "Sair"),
                ("ctrl+t", "toggle_dark", "Mudar tema")]

    def compose(self):
        """Create child widgets for the app."""
        yield Header()
        with VerticalGroup(classes="principal"):
            with HorizontalGroup():
                yield Label("Nome: ")
                yield Input(placeholder="Nome completo", classes="nome")
            with HorizontalGroup():
                yield Label("Celular: ")
                yield Input(placeholder="Seu telefone", classes="celular")
                yield Label("E-mail: ")
                yield Input(placeholder="Seu melhor e-mail", classes="email")
            with HorizontalGroup():
                yield Label("CPF: ")
                yield MaskedInput(template="999.999.999-99", classes="cpf")
            with HorizontalGroup(classes="botoes"):
                yield Button("Salvar", variant="success")
                yield Button("Cancelar", variant="error")
        yield Footer()

        def on_button_pressed(self, event):
            self.exit(event.button)

        def action_ajuda(self):
            self.notify("Em breve teremos o manual de ajuda.")


if __name__ == "__main__":
    app = CentralApp()
    app.run()
