from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.metrics import sp

from app.interface.texto.deschora import DescHora

class CaixaHora(BoxLayout):
    def __init__(self, m_atualiza, **kwargs):
        super().__init__(**kwargs)

        self.descinput = DescHora(
            m_atualiza=m_atualiza,
            orientation='horizontal',
            size_hint=(0.5, 1), 
            pos_hint={'center_x': 0.5}, 
            spacing=8
        )

        #Total
        self.desc_total = Label(text='Total:', size_hint=(0.2, 1), font_size=sp(10))
        self.total_hora = Label(text='0min',size_hint=(0.2, 1), font_size=sp(10)) #Total a partir dos inputs

        self.add_widget(self.descinput)
        self.add_widget(self.desc_total)
        self.add_widget(self.total_hora)
        