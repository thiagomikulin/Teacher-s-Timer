from kivy.app import App

from app.interface.botao.srcbutton import SrcButton

#BotaoVerEditar (para levar à tela de edição, com o id da aula)
class BotaoVerEditar(SrcButton):
    def __init__(self, destino, direcao, aula_id, ident_view, **kwargs):
        super().__init__(destino, direcao, **kwargs)
        self.aula_id = aula_id
        self.ident_view = ident_view

        self.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))
        self.halign = 'center'

    def on_press(self):
        app = App.get_running_app()
        #Pega do Screen Manager a tela de edição
        nova_tela = app.root.get_screen(self.destino)

        #ESSE MÉTODO QUE PASSA O ID DA AULA DO BOTÃO PRA TELA
        nova_tela.aula_id = self.aula_id
        nova_tela.ident_view = self.ident_view
        
        super().on_press()
        nova_tela.recarregar_id_view()
