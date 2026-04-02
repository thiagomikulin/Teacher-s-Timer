from kivy.uix.label import Label
from kivy.uix.widget import Widget

from app.interface.botao.srcbutton import SrcButton
from app.interface.caixa.layoutcolor import LayoutColor

class Navbar(LayoutColor):
    def __init__(self, descricao, tam_divisor=(0,0), destino='main', direcao='left', imagem='app/resources/no_image.png', tam_imagem=(0.3,1), **kwargs):
        super().__init__(**kwargs)
        self.padding=10
        self.texto_navbar = Label(text=descricao, size_hint=(0.3, 1),font_size = self.height/4)
        self.widget = Widget(size_hint=tam_divisor)
        self.botao = SrcButton(destino=destino, direcao=direcao, source=imagem, size_hint=tam_imagem)
        if direcao=='left':
            self.add_widget(self.texto_navbar)
            self.add_widget(self.widget)
            self.add_widget(self.botao)
        else:
            self.add_widget(self.botao)
            self.add_widget(self.widget)
            self.add_widget(self.texto_navbar)
