from kivy.properties import NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.metrics import sp

from app.exec.func import formatar_duracao_from_min

class ControleSessoes(BoxLayout):

    tempo_planejado = NumericProperty(0)

    def __init__(self, callback, **kwargs):

        self.tempo_planejado = 0

        super().__init__(**kwargs)
        self.callback = callback
        #Caixa Controle - itens
        self.add_sessao = Button(text='Adicionar', size_hint=(0.4,1), font_size=sp(10))
        self.add_sessao.bind(on_press = self.callback)
        self.caixa_tempos = BoxLayout(size_hint=(0.6,1))
        self.desc_tempo_planejado = Label(text='Tempo total: ', size_hint=(0.3,1), font_size=sp(10))
        self.aula_tempo_planejado = Label(text=formatar_duracao_from_min(self.tempo_planejado), size_hint=(0.3,1), font_size=sp(10))
        self.desc_soma_tempos = Label(text='Tempo somado:', size_hint=(0.3,1), font_size=sp(10))
        self.sessao_soma_tempos = Label(text='0h0', size_hint=(0.3,1), font_size=sp(10))

        #Adições na caixa de controle
        self.add_widget(self.add_sessao)
        self.caixa_tempos.add_widget(self.desc_tempo_planejado)
        self.caixa_tempos.add_widget(self.aula_tempo_planejado)
        self.caixa_tempos.add_widget(self.desc_soma_tempos)
        self.caixa_tempos.add_widget(self.sessao_soma_tempos)
        self.add_widget(self.caixa_tempos)
