#Kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.caixa.sessaoatual import SessaoAtual
from app.interface.caixa.pxoximasessao import ProximaSessao

#Botões
from app.interface.botao.srcbutton import SrcButton
from app.interface.botao.botaorelatorio import BotaoRelatorio

#Funções
from app.exec.tempo import Tempo

#Complementares
import time


class IniciarAula(Screen):
    def __init__(self, banco, **kwargs):
        super().__init__(**kwargs)
        self.aula_id = None
        self.ident_view = None
        self.banco = banco
        self.tem_sessao = False
        self.dados_relatorio = []

        self.tempo = None

    #Quando entrar, se tiver id de aula, carrega
    def on_pre_enter(self):
        self.tem_sessao = False
        self.dados_relatorio = []
        if self.aula_id:
            self.carrega_aula()

    #Quando sair da tela, pausa o timer (para não ter processos rodando de fundo)
    def on_leave(self):
        if self.tempo:
            self.tempo.pausar()

    def carregar_layout(self):
        self.caixa = BoxLayout(orientation='vertical')

        #Definição da navbar
        self.navbar = LayoutColor(bgcolor=(0,0,1,1),orientation='horizontal', size_hint=(1, 0.1), padding=10)

        #Adições na navbar
        self.navbar.add_widget(SrcButton('main', 'right', source='app/resources/voltar.png', size_hint=(0.05, 1)))
        self.label_nav = Label(text=f'Aula {self.ident_view} - {self.dados_aula["nome"]} ({self.dados_aula['inicio']}-{self.dados_aula['fim']})', size_hint=(0.4, 1), font_size='20sp')
        self.navbar.add_widget(self.label_nav)

        #Controles de timer (bind estabelecido depois)
        self.controles = BoxLayout(orientation='horizontal', size_hint=(0.2, 1))
        self.botao_iniciar = Button(text='Iniciar!')
        self.botao_pausar = Button(text='Pausar!')

        #Adição nos controles da navbar
        self.controles.add_widget(self.botao_iniciar)
        self.controles.add_widget(self.botao_pausar)
        self.navbar.add_widget(self.controles)

        self.caixasessoes = BoxLayout(orientation='vertical')

        self.sessao_atual = SessaoAtual(self.tem_sessao, size_hint=(1, 0.8))
        if self.tem_sessao and len(self.dados_sessao) > 1:
            self.proxima_sessao = ProximaSessao(size_hint=(1, 0.2))
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual
        else:
            self.proxima_sessao = BotaoRelatorio(
                self.banco, 
                self.dados_aula, 
                self.dados_relatorio,
                0,
                self.salvar_para_relatorio, 
                destino='relatorio', 
                direcao='left', 
                source='app/resources/flag.png',
                size_hint=(1, 0.2))
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual

        self.caixasessoes.add_widget(self.sessao_atual)
        self.caixasessoes.add_widget(self.proxima_sessao)

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.caixasessoes)
        self.add_widget(self.caixa)

    def carrega_aula(self):

        self.dados_aula = self.banco.get_aula_x(self.aula_id)
        self.dados_sessao = self.banco.get_sessoes(self.aula_id)

        #Primeira verificação apenas para o layout
        if self.dados_sessao:
            self.tem_sessao = True
        else:
            self.tem_sessao = False

        #Carrega a base do layout (sem carregar informações ainda)
        self.carregar_layout()

        #Se a aula tiver sessões
        if self.tem_sessao:

            # cria o timer com os tempos de sessão
            self.tempo = Tempo(
                self.dados_sessao,
                on_update=self.atualizar_ui,
                on_troca=self.trocar_ui,
                on_save = self.salvar_para_relatorio
            )

            # primeira sessão
            self.sessao_atual.preencher(self.dados_sessao[self.tempo.index])

            # próxima
            if len(self.dados_sessao) > 1:
                self.proxima_sessao.nome.text = self.dados_sessao[1]["nome"]
                self.proxima_sessao.preencher(self.dados_sessao[1])
                        
            # botões
            self.botao_iniciar.bind(on_press=lambda x: self.tempo.iniciar())
            self.botao_pausar.bind(on_press=lambda x: self.tempo.pausar())

            primeira = self.dados_sessao[0]

            duracao = self.tempo._duracao(primeira)

            self.atualizar_ui(primeira, duracao, self.tempo._formatar_tempo(duracao))
        #Se a aula não tiver sessões, pega os dados da aula
        else:

            #Indica não ter sessão (carregar layout e comandos diferentes de acordo)
            #self.carregar_layout()

            # cria o timer com os tempos de sessão
            self.tempo = Tempo(
                self.dados_aula,
                on_update=self.atualizar_ui,
                on_troca=self.trocar_ui,
                on_save = self.salvar_para_relatorio
            )

            #primeira "sessão"
            self.sessao_atual.preencher(self.dados_aula)
            
            #próxima (Tela relatório)
            self.proxima_sessao = BotaoRelatorio(
                self.banco, 
                self.dados_aula, 
                self.dados_relatorio,
                self.tempo.fim_geral - self.tempo.inicio_geral,
                self.salvar_para_relatorio, 
                destino='relatorio', 
                direcao='left', 
                source='app/resources/no_image.png',
                size_hint=(1, 0.2))
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual

            self.botao_iniciar.bind(on_press=lambda x: self.tempo.iniciar())
            self.botao_pausar.bind(on_press=lambda x: self.tempo.pausar())

            #Informações da aula em si
            aula_unica = self.dados_aula

            #Duração em minutos da aula
            duracao = self.tempo._duracao(aula_unica)

            #Atualiza o texto na tela (e muda de cor se estiver atrasado)
            self.atualizar_ui(aula_unica, duracao, self.tempo._formatar_tempo(duracao))



    #Chamado após atualização do tempo
    def atualizar_ui(self, sessao, restante, tempo_formatado):
        self.sessao_atual.nome.text = sessao["nome"]
        self.sessao_atual.tempo_restante.text = tempo_formatado

        if restante < 0:
            self.sessao_atual.tempo_restante.color = (1,0,0,1)
        else:
            self.sessao_atual.tempo_restante.color = (1,1,1,1)

    def trocar_ui(self, sessao):

        self.sessao_atual.preencher(sessao)

        if self.tempo.index + 1 < len(self.dados_sessao):
            prox = self.dados_sessao[self.tempo.index + 1]
            self.proxima_sessao.nome.text = prox["nome"]
            self.proxima_sessao.preencher(prox)
        elif self.tempo.index + 1 == len(self.dados_sessao):
            self.caixasessoes.remove_widget(self.proxima_sessao)
            self.proxima_sessao = BotaoRelatorio(
                self.banco, 
                self.dados_aula, 
                self.dados_relatorio,
                self.tempo.fim_geral - self.tempo.inicio_geral,
                self.salvar_para_relatorio(sessao), 
                destino='relatorio', 
                direcao='left', 
                source='app/resources/no_image.png',
                size_hint=(1, 0.2))
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual
            self.caixasessoes.add_widget(self.proxima_sessao)


    def proxima_sessao_manual(self):
        if self.tempo:
            self.tempo.proxima()

    #Exibir na barra de navegação o título da aula, com o tempo
    def recarregar_id_view(self):
        self.label_nav.text = f'Aula {self.ident_view} - {self.dados_aula["nome"]} ({self.dados_aula['inicio']}-{self.dados_aula['fim']})'

    def salvar_para_relatorio(self, sessao, *args):
        indice = sessao.get('id', None)
        relatorio_sessao = {"id": sessao['id'],"ID_View": indice, "nome": self.sessao_atual.nome.text, "tempo_total": self.sessao_atual.tempo_restante.text}
        self.dados_relatorio.append(relatorio_sessao)
        if self.tempo.index + 1 > len(self.dados_sessao):
            self.tempo.fim_geral = time.time()
            print(self.tempo.fim_geral)
            print(self.tempo.inicio_geral)
            self.proxima_sessao.tempo_total_usado = self.tempo.inicio_geral - self.tempo.fim_geral