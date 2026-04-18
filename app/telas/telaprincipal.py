#Kivy
from kivy.app import App
from kivy.core.window import Window
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.widget import Widget

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.caixa.listascroll import ListaScroll
from app.interface.caixa.tabelascroll import TabelaScroll
from app.interface.texto.textoaulas import TextoAulas
from app.interface.caixa.navbar import Navbar

#Botões
from app.interface.botao.botaovereditar import BotaoVerEditar
from app.interface.botao.deleteaula import DeleteAula
from app.interface.botao.botaolistarelatorios import BotaoListaRelatorio
from app.interface.botao.srcbutton import SrcButton

#Funções
from app.exec.func import hex_to_rgba, duracao_aula_to_min, cortar_texto, formatar_duracao_from_min




class TelaPrincipal(Screen):
    def __init__(self, banco, **kwargs):
        '''
        A inicialização deve servir apenas para:
        - definir os atributos-base (banco principalmente)
        - Definir a base do layout. Estrutura:
            * caixa
            * caixa_aulas
        '''

        self.banco = banco
        super().__init__(**kwargs)

        # Caixas
        # PRINCIPAL
        self.caixa = BoxLayout(
            orientation='vertical'
        )

    #------------------------------------------------------------------------------------------------------------------------------------

        #Adição dos bloco principal na tela
        self.add_widget(self.caixa)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    #Antes de entrar na tela, atualiza a lista (só funciona com tela)
    def on_pre_enter(self):
        Window.bind(size=self.carregar_layout)
        self.carregar_layout()

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    def update_lista(self):
        #Buscar do BD por todas as aulas
        self.cabecalho, self.aulas = self.banco.get_aulas()

        #Recarregar lista
        if self.layout == 'desktop':
            self.caixa_aulas.update_lista(self.cabecalho, self.aulas)
        else:
            self.caixa_aulas.update_lista(self.aulas)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    def carregar_layout(self, *args):
        self.caixa.clear_widgets()
        app = App.get_running_app()
        self.layout = app.get_layout_mode()

        # Barra de navegação - config
        self.navbar = Navbar(
            descricao="Teacher's Timer", 
            tam_divisor=(0.4, 1), 
            destino='novaaula', 
            direcao='left', 
            imagem='app/resources/create_new.png',
            bgcolor=(0,0,1,1), #Cor de fundo
            orientation='horizontal', #Orientação da barra (esquerda - direita)
            padding=15, #Espaçamento dos itens filho
            size_hint=(1, 0.15) #Tamanho (baseado em porcentagem da tela)
            ,)

                # Aulas existentes
        if self.layout == 'desktop':
            self.caixa_aulas = TabelaScroll(
            self.banco, 
            'main', 
            False, 
            [], 
            [], 
            orientation='vertical'
            )
        else:
            self.caixa_aulas = ListaScroll(    
                self.banco, 
                'main', 
                False, 
                [], 
                [], 
                orientation='vertical'
            )

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.caixa_aulas)
        self.update_lista()