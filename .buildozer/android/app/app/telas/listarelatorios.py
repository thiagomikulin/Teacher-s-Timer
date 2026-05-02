from kivy.app import App
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

from app.interface.caixa.listascroll import ListaScroll
from app.interface.caixa.navbar import Navbar
from app.interface.caixa.tabelascroll import TabelaScroll

from app.interface.botao.botaorelatorio import BotaoRelatorio

class ListaRelatorios(Screen):
    def __init__(self, banco, **kwargs):
        super().__init__(**kwargs)
        self.banco = banco
        self.aula_id = None
        self.ident_view = None
        self.dados_aula = None

        self.dados_relatorios = None

    def on_pre_enter(self, *args):
        Window.bind(size=self.carregar_layout)
        if self.aula_id:
            self.carregar_dados_aula()
            self.carregar_layout()
        
        super().on_enter(*args)

    def carregar_layout(self, *args):
        self.clear_widgets()
        self.caixa_principal = BoxLayout(orientation='vertical')

        self.navbar = Navbar(
            f'Relatório da aula {str(self.ident_view)}',
            (0.4,1),
            'main',
            'right',
            'app/resources/voltar.png',
            bgcolor=(0,0,1,1),
            orientation='horizontal', 
            size_hint=(1, 0.15), 
            padding=10
        )

        app = App.get_running_app()
        self.layout = app.get_layout_mode()

        if self.layout == 'desktop':
            self.caixalista = TabelaScroll(
                self.banco, 
                'listarelatorios', 
                False,
                self.cabecalho, 
                self.relatorios_aula, 
                orientation='vertical', 
                )
            self.caixalista.update_lista(self.cabecalho, self.relatorios_aula)
        else:
            self.caixalista = ListaScroll(
                self.banco, 
                'listarelatorios', 
                False,
                None, 
                self.relatorios_aula, 
                orientation='vertical', 
                )
            self.caixalista.update_lista(self.relatorios_aula)
        
            

        self.caixa_principal.add_widget(self.navbar)
        self.caixa_principal.add_widget(self.caixalista)
        self.add_widget(self.caixa_principal)
    
    def carregar_dados_aula(self):
        self.dados_aula = self.banco.get_aula_x(self.aula_id)
        self.cabecalho, self.relatorios_aula = self.banco.get_relatorios_aula(self.aula_id)

    def update_lista(self):
        self.dados_aula = self.banco.get_aula_x(self.aula_id)
        self.cabecalho, self.relatorios_aula = self.banco.get_relatorios_aula(self.aula_id)

        #Recarregar lista
        self.carregar_layout()
