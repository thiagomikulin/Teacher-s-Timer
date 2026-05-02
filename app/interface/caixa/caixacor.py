from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import dp, sp

from app.interface.input.cordropdown import CorDropDown

class CaixaCor(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.descricao = Label(text='Cor: ', size_hint=(0.20, 1), font_size=sp(10))
        self.input = CorDropDown(size_hint=(0.80, None), height=dp(30), spacing=8)
        self.add_widget(self.descricao)
        self.add_widget(self.input)