from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.metrics import sp

from app.interface.botao.srcbutton import SrcButton
from app.interface.caixa.layoutcolor import LayoutColor

class Navbar(LayoutColor):
    def __init__(self, descricao, tam_divisor=(0,0), destino='main', direcao='left', imagem='app/resources/no_image.png', tam_imagem=(0.3,1), **kwargs):
        super().__init__(**kwargs)
        self.padding=10
        self.texto_navbar = Label(text=descricao, size_hint=(0.3, 1), font_size=sp(12))
        # Permitir quebra de linha se o texto ficar pequeno
        self.texto_navbar.bind(size=self._update_text_size)
        if tam_divisor != (0,0):
            self.widget = Widget(size_hint=tam_divisor)
        self.botao = SrcButton(destino=destino, direcao=direcao, source=imagem, size_hint=tam_imagem)
        if direcao=='left':
            self.add_widget(self.texto_navbar)
            if tam_divisor != (0,0):
                self.add_widget(self.widget)
            self.add_widget(self.botao)
        else:
            self.add_widget(self.botao)
            if tam_divisor != (0,0):
                self.add_widget(self.widget)
            self.add_widget(self.texto_navbar)
    
    def _update_text_size(self, instance, value):
        """Atualiza text_size quando o tamanho do Label muda"""
        instance.text_size = (instance.width, None)
