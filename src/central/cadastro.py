from textual.app import App, ComposeResult
from textual.screen import ModalScreen
from textual.widgets import Header, Footer, Input, Button, Label
from textual.containers import (
    Grid, VerticalScroll, HorizontalGroup
)


class QuitScreen(ModalScreen):

    def compose(self):
        yield Grid(
            Label("Deseja encerrar a sessão?", id="question"),
            Button("Confirmar", variant="primary", id="quit"),
            Button("Cancelar", variant="error", id="cancel"),
            id="dialog",
        )

    def on_button_pressed(self, event):
        if event.button.id == "quit":
            self.dismiss(True)
        else:
            self.dismiss(False)


class FormularioCNPJ(App):
    """Um aplicativo Textual para cadastro de CNPJ."""

    BINDINGS = [("q", "request_quit", "Encerrar")]
    CSS = """
    QuitScreen {
        align: center middle;
    }
    #dialog {
        grid-size: 2;
        grid-gutter: 1 2;
        grid-rows: 1fr 3;
        padding: 0 1;
        width: 60;
        height: 11;
        border: thick $background 80%;
        background: $surface;
    }
    #question {
        column-span: 2;
        height: 1fr;
        width: 1fr;
        content-align: center middle;
    }
    Button {
        width: 100%;
    }
    Screen {
        align: center middle;
    }
    #form-container {
        width: 80%;
        height: auto;
        border: solid green;
        padding: 1 2;
        background: $surface;
    }
    Label {
        margin-top: 1;
        text-style: bold;
        margin-bottom: 1;
    }
    Horizontal {
        margin-bottom: 1;
    }
    Input {
        margin-bottom: 1;
        border: tall $background-lighten-3;
    }
    Input:focus {
        border: tall $accent;
    }
    #btn-salvar {
        margin-top: 2;
        width: 100%;
        background: darkgreen;
    }
    #numero {
        width: 15;
    }
    #complemento {
        width: 35;
    }
    #bairro {
        width: 45;
    }
    #cidade {
        width: 55;
    }
    #uf {
        width: 10;
    }
    #cep {
        width: 20;
    }
    #telefone {
        width: 25;
    }
    #email {
        width: 45;
    }
    """

    def compose(self):
        yield Header(show_clock=True)
        with VerticalScroll(id="form-container"):
            yield Label("Dados da Empresa")
            yield Input(placeholder="Número do CNPJ (00.000.000/0001-00)", id="cnpj")
            yield Input(placeholder="Nome Empresarial (Razão Social)", id="razao_social")
            yield Input(placeholder="Nome Fantasia", id="nome_fantasia")
            yield Label("Atividade Econômica")
            yield Input(placeholder="CNAE Principal (Código e Descrição)", id="cnae")
            yield Label("Endereço")
            yield Input(placeholder="Logradouro (Rua, Av, etc)", id="logradouro")
            with HorizontalGroup():
                yield Input(placeholder="Número", id="numero")
                yield Input(placeholder="Complemento", id="complemento")
                yield Input(placeholder="Bairro", id="bairro")
            with HorizontalGroup():
                yield Input(placeholder="Cidade", id="cidade")
                yield Input(placeholder="UF", id="uf")
                yield Input(placeholder="CEP", id="cep")
            yield Label("Contato")
            with HorizontalGroup():
                yield Input(placeholder="Telefone", id="telefone")
                yield Input(placeholder="E-mail", id="email")
            yield Button("Finalizar Cadastro", variant="success", id="btn-salvar")

        yield Footer()

    def on_button_pressed(self, event):
        if event.button.id == "btn-salvar":
            # Aqui você extrairia os dados: self.query_one("#cnpj").value
            self.notify("Cadastro enviado com sucesso!", title="Sistema CNPJ")

    def action_request_quit(self):
        def check_quit(quit):
            if quit:
                self.exit()
        self.push_screen(QuitScreen(), check_quit)


if __name__ == "__main__":
    app = FormularioCNPJ()
    app.run()
