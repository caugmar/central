from textual.app import App, ComposeResult
from textual.containers import Grid, Vertical
from textual.screen import ModalScreen
from textual.widgets import Header, Footer, Button, Label, Static

# --- Telas Modais ---


class ConfirmacaoModal(ModalScreen):
    """Um segundo nível de modal para confirmação."""

    def compose(self) -> ComposeResult:
        yield Vertical(
            Label("⚠️ Tem certeza que deseja salvar os dados?", id="question"),
            Button("Sim, salvar", variant="success", id="yes"),
            Button("Cancelar", variant="error", id="no"),
            id="dialog"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        # Fecha este modal independente do botão
        self.dismiss()


class CadastroModal(ModalScreen):
    """Tela de cadastro que chama outro modal."""

    def compose(self) -> ComposeResult:
        yield Vertical(
            Label("📖 Cadastro de Novos Livros"),
            Static("Preencha as informações do volume abaixo..."),
            Button("Salvar Registro (Abrir Confirmação)",
                   variant="primary", id="btn_save"),
            Button("Voltar", id="btn_close"),
            id="dialog"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_save":
            self.app.push_screen(ConfirmacaoModal())
        else:
            self.dismiss()


class RelatorioModal(ModalScreen):
    """Tela de visualização de relatórios."""

    def compose(self) -> ComposeResult:
        yield Vertical(
            Label("📊 Relatório de Empréstimos"),
            Static(
                "1. Dom Casmurro - Emprestado\n2. O Alquimista - Disponível\n3. 1984 - Atrasado"),
            Button("Fechar", variant="default", id="close"),
            id="dialog"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss()


class ConfigModal(ModalScreen):
    """Tela de configurações do sistema."""

    def compose(self) -> ComposeResult:
        yield Vertical(
            Label("⚙️ Configurações do Sistema"),
            Static("Ajuste o tema, idioma e permissões de usuário."),
            Button("Fechar", variant="default", id="close"),
            id="dialog"
        )

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss()

# --- Aplicativo Principal ---


class BibliotecaApp(App):
    CSS = """
    #dialog {
        padding: 1 4;
        background: $surface;
        border: thick $primary;
        width: 50;
        height: 15;
        align: center middle;
        margin: 5 10;
    }

    #question {
        column-span: 2;
        height: 1fr;
        content-align: center middle;
        text-style: bold;
    }

    Button {
        width: 100%;
        margin-top: 1;
    }

    Grid {
        grid-size: 1 3;
        align: center middle;
        padding: 2;
    }
    """

    BINDINGS = [("q", "quit", "Sair")]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield Grid(
            Button("Cadastrar Livro", variant="primary", id="cadastrar"),
            Button("Ver Relatórios", variant="error", id="relatorio"),
            Button("Configurações", variant="default", id="config"),
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "cadastrar":
            self.push_screen(CadastroModal())
        elif event.button.id == "relatorio":
            self.push_screen(RelatorioModal())
        elif event.button.id == "config":
            self.push_screen(ConfigModal())


if __name__ == "__main__":
    app = BibliotecaApp()
    app.run()
