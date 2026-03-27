from kivy.app import App

from app.interface.botao.srcbutton import SrcButton

class BotaoRelatorio(SrcButton):
    def __init__(self, dados_relatorio, callback=None, **kwargs):
        super().__init__(**kwargs)
        self.dados_relatorio = dados_relatorio
        self.callback = callback

    def on_press(self):
        if self.callback:
            self.callback()
            
        app = App.get_running_app()
        #Pega do Screen Manager a tela de edição
        nova_tela = app.root.get_screen(self.destino)
        nova_tela.dados_relatorio = self.dados_relatorio

        super().on_press()