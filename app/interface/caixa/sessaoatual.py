#Kivy
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

#Interface
from app.interface.caixa.layoutcolor import LayoutColor

#Função
from app.exec.func import hex_to_rgba, formatar_duracao, duracao_aula, num_to_time

class SessaoAtual(LayoutColor):
    def __init__(self, tem_sessao, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.id = None
        self.tem_sessao = tem_sessao

        # Linha de cima (nome + total)
        self.topo = BoxLayout(orientation='horizontal', size_hint=(1, 0.3))

        self.nome = Label(
            text='Sessão',
            halign='left',
            valign='middle',
            font_size='28sp'
        )

        self.tempo_total = Label(
            text='00:00',
            size_hint=(0.3, 1),
            font_size='20sp'
        )

        self.topo.add_widget(self.nome)
        self.topo.add_widget(self.tempo_total)

        # Tempo grande
        self.tempo_restante = Label(
            text='00:00',
            font_size='60sp'  # destaque
        )

        self.add_widget(self.topo)
        self.add_widget(self.tempo_restante)

    def preencher(self, bloco):
        if not bloco:
            return

        if self.tem_sessao:
            self.id = bloco['id']
            self.nome.text = bloco['nome']
            self.tempo_total.text = formatar_duracao(duracao_aula(bloco['inicio'], bloco['fim']))
            self.tempo_restante.text = num_to_time(duracao_aula(bloco['inicio'], bloco['fim']))
            self.set_bgcolor(hex_to_rgba(bloco['cor']))
        else:
            self.nome.text = bloco['nome']
            self.tempo_total.text = formatar_duracao(duracao_aula(bloco['inicio'], bloco['fim']))
            self.tempo_restante.text = num_to_time(duracao_aula(bloco['inicio'], bloco['fim']))
            self.set_bgcolor(hex_to_rgba(bloco['cor']))
