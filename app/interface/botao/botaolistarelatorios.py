from kivy.app import App
from kivy.uix.image import Image

from app.interface.botao.srcbutton import SrcButton

class BotaoListaRelatorio(SrcButton):
    def __init__(self, banco, aula_id, ident_view, **kwargs):
        self.banco = banco
        self.aula_id = aula_id
        self.ident_view = ident_view
        super().__init__(**kwargs)
        self.source = 'app/resources/report.png'
        self.background_color=(1,1,1,1)

        self.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        self.halign = 'center'

    def on_press(self):
        app = App.get_running_app()
        nova_tela = app.root.get_screen(self.destino)
        nova_tela.aula_id = self.aula_id
        nova_tela.ident_view = self.ident_view
        
        
        super().on_press()
