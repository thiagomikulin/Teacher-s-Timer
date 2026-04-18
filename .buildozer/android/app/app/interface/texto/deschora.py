from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

from app.interface.input.inputhora import InputHora

class DescHora(BoxLayout):
    def __init__(self, m_atualiza, **kwargs):
        super().__init__(**kwargs)

        self.descricao = Label(
            text='Horário:',
            size_hint=(1,1), 
            font_size=self.height/4)
        
        self.input = InputHora(
            m_atualiza=m_atualiza, 
            orientation='horizontal', 
            size_hint=(1.3,1), 
            padding=(-25,0,0,0), 
            spacing=-5)
        
        self.add_widget(self.descricao)
        self.add_widget(self.input)
