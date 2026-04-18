#Kivy
import math

from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

#Interface
from app.exec.func import duracao_aula_to_min, duracao_aula_to_sec
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.caixa.navbar import Navbar
from app.interface.caixa.sessaoatual import SessaoAtual
from app.interface.caixa.proximasessao import ProximaSessao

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

        """
        O que será enviado ao banco de dados de relatório após a aula
        Estrutura:
        ######## id (do relatório)
        - aula_id
        - data (em que o relatório ocorreu)
        - tempo_total = tempo em que a aula ocorreu (em segundos) - tempo ao finalizar - tempo ao iniciar
        - tempo_planejado = tempo da aula que foi planejado antes (em minutos)
        - sessões:
            - id (da sessão-relatório)
            - relatorio_id
            - sessao_id
            - tempo_total = tempo que a sessão ocorreu (em segundos)
            - tempo planejado = tempo planejado para a aula anteriormente (em minutos)

        """
        self.dados_relatorio = {}

        self.dados_aula = None
        self.dados_sessao = None
        self.dados_gerais = {}

        #self.dados_tempo

        self.tempo = None

#-----------------------------------------------------------------------------------------------------------------------------------

    #Quando entrar, se tiver id de aula, carrega
    def on_pre_enter(self):
        self.dados_relatorio = {}
        self.dados_gerais = {}
        if self.aula_id:
            self.carrega_aula()

    #Quando sair da tela, pausa o timer (para não ter processos rodando de fundo)
    def on_leave(self):
        if self.tempo:
            self.tempo.pausar()
        self.caixasessoes.clear_widgets()

#-----------------------------------------------------------------------------------------------------------------------------------

    def carrega_aula(self):

        colunas, self.dados_aula = self.banco.get_aula_x(self.aula_id)
        colunas, self.dados_sessao = self.banco.get_sessoes(self.aula_id)

        #Dados gerais armazena TUDO que vem do BD
        for chave in self.dados_aula:
            self.dados_gerais[chave] = self.dados_aula[chave]
        self.dados_gerais['Sessões'] = self.dados_sessao #Cria um novo campo com os dados da sessão
        
        #Definição dos dados da aula
        self.dados_relatorio = {
            'id_view':self.ident_view,
            'ID da Aula':self.dados_gerais['ID'], 
            'Tempo Planejado':duracao_aula_to_min(self.dados_gerais['Inicio'], self.dados_gerais['Fim']),
            'Sessões':[]
            }

        #Se tiver sessões, o tempo do timer será o da sessão, senão será o da aula
        if len(self.dados_gerais['Sessões']) > 0:
            dados_tempo = self.dados_gerais['Sessões'] #Lista - SESSÕES
        else:
            dados_tempo = self.dados_gerais #Dicionário - AULA

        # cria o timer com os tempos passados
        self.tempo = Tempo(
            dados_tempo,
            on_update=self.atualizar_ui,
            on_troca=self.trocar_ui,
            on_save = self.salvar_para_relatorio
        )

        #Carrega a base do layout (sem carregar informações ainda)
        self.carregar_layout()

        #Se a aula tiver sessões
        if self.dados_gerais['Sessões']:

            # primeira sessão
            self.sessao_atual.preencher(self.dados_gerais['Sessões'][self.tempo.index])

            # próxima
            if len(self.dados_gerais['Sessões']) > 1:
                self.proxima_sessao.preencher(self.dados_gerais['Sessões'][self.tempo.index+1])
                        
            #Pega a sessão atual
            primeira = self.dados_gerais['Sessões'][self.tempo.index]

            #Pega a duração da sessão atual
            duracao = self.tempo._duracao(primeira)

            self.atualizar_ui(primeira, duracao, self.tempo._formatar_tempo(duracao))
        
        #Se a aula não tiver sessões, pega os dados da aula
        else:

            #primeira "sessão"
            self.sessao_atual.preencher(self.dados_gerais)
            
            #próxima (Tela relatório)
            self.proxima_sessao = BotaoRelatorio(
                banco=self.banco, 
                dados_relatorio=self.dados_relatorio,
                callback=self.salvar_para_relatorio, 
                destino='relatorio', 
                direcao='left', 
                source='app/resources/no_image.png',
                size_hint=(1, 0.2))
            
            #TODO ainda precisa aqui?
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual

            #Informações da aula em si
            aula_unica = self.dados_aula

            #Duração em minutos da aula
            duracao = self.tempo._duracao(aula_unica)

            #Atualiza o texto na tela (e muda de cor se estiver atrasado)
            self.atualizar_ui(aula_unica, duracao, self.tempo._formatar_tempo(duracao))
        
        self.botao_iniciar.bind(on_press=lambda x: self.tempo.iniciar())
        self.botao_pausar.bind(on_press=lambda x: self.tempo.pausar())

    def carregar_layout(self):
        self.caixa = BoxLayout(orientation='vertical')

        #Definição da navbar
        self.navbar = Navbar(
            f"Aula {self.ident_view} - {self.dados_gerais['Nome']} ({self.dados_gerais['Inicio']}-{self.dados_gerais['Fim']})",
            (0,0),
            'main',
            'right',
            'app/resources/voltar.png',
            (0.2,1),
            size_hint=(1, 0.1),
            bgcolor=(0,0,1,1)
        )

        #Controles de timer (bind estabelecido depois)
        self.controles = BoxLayout(orientation='horizontal', size_hint=(0.2, 1))
        self.botao_iniciar = Button(text='Iniciar!')
        self.botao_pausar = Button(text='Pausar!')

        #Adição nos controles da navbar
        self.controles.add_widget(self.botao_iniciar)
        self.controles.add_widget(self.botao_pausar)
        self.navbar.add_widget(self.controles)

        self.caixasessoes = BoxLayout(orientation='vertical')

        self.sessao_atual = SessaoAtual(size_hint=(1, 0.8))
        #Se tiver sessão e tiver extensão maior que 1 (considerar sessões em sequência)
        if len(self.dados_sessao) > 1:
            self.proxima_sessao = ProximaSessao(size_hint=(1, 0.2))
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual

        #Se não tiver mais sessões ("próximo" já seria o final do timer)
        else:
            self.proxima_sessao = BotaoRelatorio(
                banco=self.banco,  
                dados_relatorio=self.dados_relatorio,
                callback=self.salvar_para_relatorio, 
                destino='relatorio', 
                direcao='left', 
                size_hint=(1, 0.2))
            #TODO nesse caso teria ainda?
            self.proxima_sessao.on_swipe = self.proxima_sessao_manual
            self.proxima_sessao.on_click = self.proxima_sessao_manual

        self.caixasessoes.add_widget(self.sessao_atual)
        self.caixasessoes.add_widget(self.proxima_sessao)

        self.caixa.add_widget(self.navbar)
        self.caixa.add_widget(self.caixasessoes)
        self.add_widget(self.caixa)



    #Chamado após atualização do tempo
    def atualizar_ui(self, bloco, restante, tempo_formatado):
        self.sessao_atual.nome.text = bloco["Nome"]
        self.sessao_atual.tempo_restante.text = tempo_formatado

        if restante < 0:
            self.sessao_atual.tempo_restante.color = (1,0,0,1)
        else:
            self.sessao_atual.tempo_restante.color = (1,1,1,1)

    def trocar_ui(self, sessao):

        self.sessao_atual.preencher(sessao)

        if self.tempo.index + 1 < len(self.dados_sessao):
            prox = self.dados_sessao[self.tempo.index + 1]
            self.proxima_sessao.nome.text = prox["Nome"]
            self.proxima_sessao.preencher(prox)
        elif self.tempo.index + 1 == len(self.dados_sessao):
            self.caixasessoes.remove_widget(self.proxima_sessao)
            self.proxima_sessao = BotaoRelatorio(
                banco=self.banco, 
                dados_relatorio=self.dados_relatorio,
                callback=self.salvar_para_relatorio, 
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

    def salvar_para_relatorio(self, *args):
        if self.dados_gerais['Sessões']:
            relatorio_sessao = {
                "ID Sessão": self.sessao_atual.id, 
                "Nome": self.sessao_atual.nome.text,
                "Tempo Restante": duracao_aula_to_sec(self.sessao_atual.tempo_restante.text), 
                'Tempo Planejado':duracao_aula_to_min(
                    self.dados_gerais['Sessões'][self.tempo.index]['Inicio'],
                    self.dados_gerais['Sessões'][self.tempo.index]['Fim'],
                    ),
                "Cor": self.sessao_atual.cor,
                }
            self.dados_relatorio['Sessões'].append(relatorio_sessao)
        else:
            pass
        if self.tempo.index +1 >= len(self.dados_sessao):
            self.tempo.fim_geral = time.time()
            self.dados_relatorio['Tempo Restante'] = math.ceil(self.tempo.fim_geral - self.tempo.inicio_geral)