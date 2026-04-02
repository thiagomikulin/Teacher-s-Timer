from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

from app.interface.caixa.navbar import Navbar

from app.interface.botao.botaorelatorio import BotaoRelatorio

class ListaRelatorios(Screen):
    def __init__(self, banco, **kwargs):
        super().__init__(**kwargs)
        self.banco = banco
        self.aula_id = None
        self.dados_aula = None
        self.ident_view = None

    def on_pre_enter(self, *args):
        if self.aula_id:
            self.carregar_dados_aula()
            self.carregar_layout()
        
        super().on_enter(*args)

    def carregar_layout(self):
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

        self.topicos = BoxLayout(orientation='horizontal', size_hint=(1, 0.1))
        nomes = ['ID', 'ID da aula', 'Data', 'Tempo Planejado', 'Tempo Total']
        for topic in nomes:
            self.topicos.add_widget(Label(text=topic))

        self.scroll = ScrollView(size_hint=(1,0.75))
        self.caixalista = BoxLayout(orientation='vertical', size_hint=(1,None))
        relatorios_aula = self.banco.get_relatorios_aula(self.aula_id)
        if relatorios_aula:
            for report in relatorios_aula:
                caixa_relatorio = BoxLayout(orientation='horizontal', size_hint=(1, None), height=self.height/13)
                id = Label(text=str(report['id']))
                aula_id = Label(text=str(report['aula_id']))
                data = Label(text=str(report['data']))
                tempo_planejado = Label(text=str(report['tempo_planejado']))
                tempo_total = Label(text=str(report['tempo_total']))
                opcoes = BoxLayout(orientation='horizontal')
                opcoes.add_widget(BotaoRelatorio(
                    self.banco,
                    self.dados_aula, 
                    self.banco.get_relatorio_sessoes(report['id']), 
                    destino='relatorio', 
                    direcao='left'))

                caixa_relatorio.add_widget(id)
                caixa_relatorio.add_widget(aula_id)
                caixa_relatorio.add_widget(data)
                caixa_relatorio.add_widget(tempo_planejado)
                caixa_relatorio.add_widget(tempo_total)
                caixa_relatorio.add_widget(opcoes)

                self.caixalista.add_widget(caixa_relatorio)
        else:
            self.caixalista.add_widget(Label(text='Não há relatórios para esta aula ainda!'))

        self.scroll.add_widget(self.caixalista)

        self.caixa_principal.add_widget(self.navbar)
        self.caixa_principal.add_widget(self.topicos)
        self.caixa_principal.add_widget(self.scroll)
        self.add_widget(self.caixa_principal)
    
    def carregar_dados_aula(self):
        self.dados_aula = self.banco.get_aula_x(self.aula_id)