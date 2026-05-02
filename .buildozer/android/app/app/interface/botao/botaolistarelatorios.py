from kivy.app import App
from kivy.uix.image import Image

from app.interface.botao.srcbutton import SrcButton

#BotaoListaRelatorio (para ver os relatórios associados a esta aula)
class BotaoListaRelatorio(SrcButton):
    def __init__(self, banco, aula_id, ident_view, callback, **kwargs):
        super().__init__(**kwargs)
        self.banco = banco
        self.aula_id = aula_id
        self.ident_view = ident_view

        self.callback = callback

        #Diferente do BotaoVerEditar, aqui é fixo com essa imagem
        self.source = 'app/resources/report.png'
        self.background_color=(1,1,1,1)

        self.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        self.halign = 'center'

    def on_press(self):
        #Verificação inicial se tem relatório
        cab, tem_relatorio = self.banco.get_relatorios_aula(self.aula_id)
        if not tem_relatorio:
            if self.callback:
                self.callback()
            return

        app = App.get_running_app()
        #Pega do Screen Manager a tela de edição
        nova_tela = app.root.get_screen(self.destino)

        #ESSE MÉTODO QUE PASSA O ID DA AULA DO BOTÃO PRA TELA
        nova_tela.aula_id = self.aula_id
        nova_tela.ident_view = self.ident_view
        
        super().on_press()
