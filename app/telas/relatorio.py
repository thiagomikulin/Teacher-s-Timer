# Kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.botao.srcbutton import SrcButton
from app.interface.caixa.navbar import Navbar

#Funções
from app.exec.func import text_to_min, formatar_duracao, duracao_aula, num_to_time

class Relatorio(Screen):
    def __init__(self, banco, **kwargs):

        self.dados_relatorio = None
        self.dados_aula = None
        self.banco = banco
        self.aula = None

        super().__init__(**kwargs)

    def on_pre_enter(self):
        self.clear_widgets()
        print(self.dados_relatorio)
        self.carregar_layout_aula()
        if self.dados_relatorio:
            self.carregar_layout_relatorio()
        

    def carregar_layout_aula(self):
        self.caixa = BoxLayout(orientation='vertical')

        #Definição da navbar
        self.navbar = Navbar(
            f"Relatório aula {self.dados_aula['id']}", 
            (0.4, 1), 
            'main', 
            'right', 
            'app/resources/voltar.png',
            bgcolor=(0,0,1,1), #Cor de fundo
            orientation='horizontal', #Orientação da barra (esquerda - direita)
            padding=15, #Espaçamento dos itens filho
            size_hint=(1, 0.15) #Tamanho (baseado em porcentagem da tela)
            ,)
        
        self.caixa_aula = BoxLayout(orientation='vertical')
        
        
        self.topicos = BoxLayout(orientation='horizontal', size_hint=(1, 0.1))
        self.view_dados = LayoutColor(color=(0,1,0,1), orientation='vertical')

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.topicos)
        self.topicos.add_widget(Label(text='Esta aula não possui sessões'))
        self.add_widget(self.caixa)


    def carregar_layout_relatorio(self):
        self.topicos.clear_widgets()
        nomes = ['ID', 'ID view', 'Data', 'Tempo Planejado', 'Tempo Total']
        for topic in nomes:
            self.topicos.add_widget(Label(text=topic))


        #Dados do relatório efetivamente
        index = 1
        print(self.dados_relatorio)
        for dados in self.dados_relatorio:

            caixa_sessao = LayoutColor(color=(1,1,1,1), orientation='horizontal')


            id_interno = Label(text=str(dados['id']))
            id = Label(text=str(index))
            index += 1
            nome = Label(text=dados['nome'])
            decorrido = Label(text=dados['tempo_total'])
            #tempo_decorrido = dados
            #FIX ajuste para que o tempo total da criação das aulas inclua o tempo normal das aulas (início e fim)
            tempo_total = duracao_aula(dados['inicio'], dados['fim'])
            tempo = Label(text=num_to_time(tempo_total))

            caixa_sessao.add_widget(id_interno)
            caixa_sessao.add_widget(id)
            caixa_sessao.add_widget(nome)
            caixa_sessao.add_widget(decorrido)
            caixa_sessao.add_widget(tempo)
            self.view_dados.add_widget(caixa_sessao)

        self.caixa.add_widget(self.view_dados)



