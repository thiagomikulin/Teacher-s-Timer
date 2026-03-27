# Kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.botao.srcbutton import SrcButton

class Relatorio(Screen):
    def __init__(self, **kwargs):

        self.dados_relatorio = None

        super().__init__(**kwargs)

    def on_pre_enter(self):
        self.clear_widgets()
        if self.dados_relatorio:
            print('entrou')
            self.carregar_layout()

    def carregar_layout(self):
        self.caixa = BoxLayout(orientation='vertical')

        #Definição da navbar
        self.navbar = LayoutColor(bgcolor=(0,0,1,1),orientation='horizontal', size_hint=(1, 0.1), padding=10)

        #Adições na navbar
        self.navbar.add_widget(SrcButton('main', 'right', text='Voltar ao menu', size_hint=(0.05, 1)))
        self.label_nav = Label(text=f'Aula x', size_hint=(0.4, 1), font_size='20sp')
        self.navbar.add_widget(self.label_nav)

        #Dados do relatório efetivamente
        self.view_dados = BoxLayout(orientation='vertical')
        index = 1
        for dados in self.dados_relatorio:
            caixa_sessao = BoxLayout(orientation='horizontal')

            id = Label(text=str(index))
            index += 1
            nome = Label(text=dados['nome'])
            decorrido = Label(text=dados['decorrido'])

            caixa_sessao.add_widget(id)
            caixa_sessao.add_widget(nome)
            caixa_sessao.add_widget(decorrido)
            self.view_dados.add_widget(caixa_sessao)

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.view_dados)
        self.add_widget(self.caixa)
