from kivy.app import App
from kivy.uix.button import Button

#SrcButton (para mudança de tela)
class SrcButton(Button):
    def __init__(self, destino, direcao, **kwargs):
        super().__init__(**kwargs)
        self.destino = destino
        self.direcao = direcao

    def on_press(self):
        app = App.get_running_app()
        sm = app.root

        sm.transition.direction = self.direcao
        sm.current = self.destino