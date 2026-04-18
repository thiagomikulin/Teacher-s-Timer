from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class DescInput(BoxLayout):
    def __init__(self, desc: str, dica: str, **kwargs):
        super().__init__(**kwargs)
        self.descricao = Label(text=desc, size_hint=(0.2,1), font_size=self.height/4)
        self.input = TextInput(
            hint_text=dica, 
            size_hint=(0.8,1), 
            font_size=self.height/4, 
            multiline=False, 
            write_tab=False,
            use_bubble = True,
            use_handles = True
        )
        self.add_widget(self.descricao)
        self.add_widget(self.input)