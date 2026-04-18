from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.metrics import sp

class InputHora(BoxLayout):
    def __init__(self, m_atualiza, **kwargs):
        super().__init__(**kwargs)
        self.inicio = TextInput(
            hint_text='Início',
            size_hint=(1,1), 
            font_size=sp(10), 
            multiline=False, 
            write_tab=False,
            use_bubble = True,
            use_handles = True
        )
        
        self.divisao = Label(
            text=' - ',
            size_hint=(1,1), 
            font_size=sp(10))
        
        self.fim = TextInput(
            hint_text='Fim',
            size_hint=(1,1), 
            font_size=sp(10), 
            multiline=False, 
            write_tab=False,
            use_bubble = True,
            use_handles = True
        )

        self.inicio.bind(text=m_atualiza)
        self.fim.bind(text=m_atualiza)

        self.add_widget(self.inicio)
        self.add_widget(self.divisao)
        self.add_widget(self.fim)