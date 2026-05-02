# Kivy
from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.core.window import Window

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.botao.srcbutton import SrcButton
from app.interface.caixa.listascroll import ListaScroll
from app.interface.caixa.tabelascroll import TabelaScroll
from app.interface.caixa.navbar import Navbar

#Funções
from app.exec.func import format_data, hex_to_rgba, min_to_sec, text_to_min, formatar_duracao_from_min, duracao_aula_to_min, num_to_time, duracao_aula_to_sec, num_to_tempo_total

class Relatorio(Screen):
    def __init__(self, banco, **kwargs):

        self.banco = banco

        self.ident_view = None
        self.id_relatorio = None

        self.dados_relatorio = {}

        self.tela_anterior = ''

        super().__init__(**kwargs)

    def on_pre_enter(self):
        self.clear_widgets()

        Window.bind(size=self.carregar_layout_aula)

        self.carregar_dados_relatorio()
        self.carregar_layout_aula()
        if len(self.dados_relatorio['Sessões']) > 0:
            self.carregar_layout_sessoes()
        else:
            self.view_sessoes.clear_widgets()
            self.view_sessoes.add_widget(Label(text='Não há sessões cadastradas nesta aula'))

#----------------------------------------------------------------------------------------------------------------------------------

    def carregar_dados_relatorio(self):
        dados_relatorio_aula = self.banco.get_relatorio_x(self.id_relatorio)
        self.cabecalho_sessoes, dados_relatorio_sessoes = self.banco.get_relatorio_sessoes(self.id_relatorio)
        
        #Anexa nos dados do relatório
        for info in dados_relatorio_aula:
            self.dados_relatorio[info] = dados_relatorio_aula[info]
        self.dados_relatorio['Sessões'] = []

        #Se tiver sessões, adiciona na lista de sessões do dados_relatório
        if dados_relatorio_sessoes:
            for sessao in dados_relatorio_sessoes:
                self.dados_relatorio['Sessões'].append(sessao)

#----------------------------------------------------------------------------------------------------------------------------------

    def carregar_layout_aula(self, *args):
        self.caixa = BoxLayout(orientation='vertical')

        if self.tela_anterior == 'startaula':
            destino = 'main'
        else:
            destino = 'listarelatorio'

        #Definição da navbar
        self.navbar = Navbar(
            f"Relatório aula {self.ident_view}", 
            (0.4, 1), 
            destino, 
            'right', 
            'app/resources/voltar.png',
            bgcolor=(0,0,1,1), #Cor de fundo
            orientation='horizontal', #Orientação da barra (esquerda - direita)
            padding=15, #Espaçamento dos itens filho
            size_hint=(1, 0.15) #Tamanho (baseado em porcentagem da tela)
            ,)
        
        self.caixa_aula = LayoutColor(
            bgcolor=hex_to_rgba(self.dados_relatorio['Cor']),         
            width=2 ,                       
            orientation='vertical'
            )

        #Definição dos labels a partir dos dados vindos do BD
        self.nome_aula = Label(text=self.dados_relatorio['Nome Aula'])
        self.data_aula = Label(text=format_data(self.dados_relatorio['Data']))
        self.tempo_planejado = Label(
            text=num_to_tempo_total( min_to_sec( self.dados_relatorio['Tempo Planejado (minutos)'] ) )
            )
        self.tempo_total = Label(
            text=num_to_tempo_total(self.dados_relatorio['Tempo Restante (segundos)'])
        )
        self.tempo_diferenca = Label(
            text= num_to_tempo_total(
                    min_to_sec( self.dados_relatorio['Tempo Planejado (minutos)']) - self.dados_relatorio['Tempo Restante (segundos)']
                )
        )
    
        self.view_planejado = BoxLayout(orientation='horizontal')
        self.view_planejado.add_widget(Label(text='Tempo Planejado'))
        self.view_planejado.add_widget(self.tempo_planejado)

        self.view_total = BoxLayout(orientation='horizontal')
        self.view_total.add_widget(Label(text='Tempo Restante'))
        self.view_total.add_widget(self.tempo_total)

        self.view_diferenca = BoxLayout(orientation='horizontal')
        if min_to_sec(self.dados_relatorio['Tempo Planejado (minutos)']) < self.dados_relatorio['Tempo Restante (segundos)']:
            descricao = 'Tempo de Atraso:'
        else:
            descricao = 'Tempo Poupado:'
        self.view_diferenca.add_widget(Label(text=descricao))
        self.view_diferenca.add_widget(self.tempo_diferenca)

        self.caixa_aula.add_widget(self.view_total)
        self.caixa_aula.add_widget(self.view_planejado)
        self.caixa_aula.add_widget(self.view_diferenca)
        
        app = App.get_running_app()
        self.layout = app.get_layout_mode()

        if self.layout == 'desktop':
            self.view_sessoes = TabelaScroll(
                self.banco, 
                'relatorio', 
                False, 
                self.cabecalho_sessoes,
                self.dados_relatorio['Sessões'],
                orientation='vertical')
        else:
            self.view_sessoes = ListaScroll(
                self.banco, 
                'relatorio', 
                False, 
                None,
                self.dados_relatorio['Sessões'],
                orientation='vertical')

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.caixa_aula)
        self.caixa.add_widget(self.view_sessoes)
        self.add_widget(self.caixa)


    def carregar_layout_sessoes(self):
        if type(self.view_sessoes).__name__ == 'TabelaScroll':
            self.view_sessoes.update_lista(self.cabecalho_sessoes, self.dados_relatorio['Sessões'])
        else:
            self.view_sessoes.update_lista(self.dados_relatorio['Sessões'])





