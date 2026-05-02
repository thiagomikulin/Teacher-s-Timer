#Kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

#Interface
from app.interface.caixa.navbar import Navbar
from app.interface.caixa.caixacor import CaixaCor
from app.interface.caixa.caixahora import CaixaHora
from app.interface.caixa.caixasessoes import Caixasessoes

#Botões
from app.interface.botao.srcbutton import SrcButton

#Texto
from app.interface.texto.descinput import DescInput


#Funções
from app.exec.func import text_to_min, valido, duracao_aula_to_min, formatar_duracao_from_min

#VerAula - Template de visualização de aula (edição e adição)
class VerAula(Screen):
    def __init__(self, texto, titulo_popup, texto_confirma, metodo_confirma, banco, **kwargs):

        #Inicializações-base
        self.banco = banco

        self.texto = texto
        self.texto_confirma = texto_confirma
        self.metodo_confirma = metodo_confirma

        super().__init__(**kwargs)

        #Criação de popup
        self.conteudo_popup = Label(text='', font_size='13sp')
        self.popup = Popup(title=titulo_popup, content=self.conteudo_popup, size_hint=(0.3, 0.3))

        #Caixas
        #PRINCIPAL
        self.caixa = BoxLayout(orientation='vertical')


    def on_pre_enter(self):
        self.clear_widgets()
        self.caixa.clear_widgets()
        self.carregar_layout()
        self.zerar_campos()

    def carregar_layout(self, *args):

        #Barra de navegação
        self.navbar = Navbar(
            self.texto,
            (0.4,1),
            'main',
            'right',
            'app/resources/voltar.png',
            bgcolor=(0,0,1,1),
            orientation='horizontal', 
            size_hint=(1, 0.15), 
            padding=10)
        
        #Espaço para campos da tabela aula e seções
        self.caixa_aula = BoxLayout(
            orientation='vertical', 
            size_hint=(1, 0.9), 
            padding=8, 
            spacing=15)

        #Título da aula
        self.caixa_aula_titulo = DescInput(
            desc='Título:',
            dica='Adicione seu Título',
            orientation='horizontal', 
            size_hint=(0.9, 0.1), 
            pos_hint={'center_x': 0.5}
            )

        #Input de hora + total e soma das sessões
        self.caixa_aula_hora = CaixaHora(
            m_atualiza=self.atualizar_duracao,
            orientation='horizontal',
            size_hint=(0.9, 0.1), 
            pos_hint={'center_x': 0.5}, 
            spacing=8)


        #Cor da aula
        self.caixa_aula_cor = CaixaCor(
            orientation='horizontal', 
            size_hint=(0.9, 0.1), 
            pos_hint={'center_x': 0.5}
        )


        #Seções da aula
        self.caixa_aula_sessoes = Caixasessoes(
            banco=self.banco,
            orientation='vertical',
            pos_hint={'top': 1}
        )

        self.botao_confirma = Button(text=self.texto_confirma, size_hint=(1, 0.2))
        self.botao_confirma.on_press = self.metodo_confirma

        #Adição das caixas no layout do caixa_aula
        self.caixa_aula.add_widget(self.caixa_aula_titulo) #Título
        self.caixa_aula.add_widget(self.caixa_aula_hora) #Horário
        self.caixa_aula.add_widget(self.caixa_aula_cor) #Cor da caixa
        self.caixa_aula.add_widget(self.caixa_aula_sessoes) #Sessões

        #Adição das caixas no layout geral
        self.caixa.add_widget(self.navbar) #Barra de navegação
        self.caixa.add_widget(self.caixa_aula) #Aulas
        self.caixa.add_widget(self.botao_confirma) #Botão de confirmação

        self.add_widget(self.caixa)




    def atualizar_duracao(self, *args):
        inicio = self.caixa_aula_hora.descinput.input.inicio.text
        fim = self.caixa_aula_hora.descinput.input.fim.text

        if valido(inicio) and valido(fim):
            duracao = formatar_duracao_from_min(duracao_aula_to_min(inicio, fim))
            self.caixa_aula_hora.total_hora.text = duracao
            #Toda vez que atualizar as horas no total do layout pai, modifica na caixa_aula_sessoes
            self.caixa_aula_sessoes.caixa_controle.tempo_planejado = text_to_min(self.caixa_aula_hora.total_hora.text)
            self.caixa_aula_sessoes.tempo_maior()
        else:
            self.caixa_aula_hora.total_hora.text='0min'
            self.caixa_aula_sessoes.caixa_controle.tempo_planejado = 0



    def check_duracao(self):
        cor = self.caixa_aula_sessoes.caixa_controle.sessao_soma_tempos.color
        if cor == [1,0,0,1]:
            raise TypeError('A soma das sessões \n excede o tempo total \n de aula. Verifique \n e tente novamente!')
        

    def zerar_campos(self):
        #Título
        self.caixa_aula_titulo.input.text = ''

        #Horários
        self.caixa_aula_hora.descinput.input.inicio.text=''
        self.caixa_aula_hora.descinput.input.fim.text=''
        self.atualizar_duracao() #Horários

        #Cor
        self.caixa_aula_cor.input.cor_selecionada = self.caixa_aula_cor.input.cores[0]
        self.caixa_aula_cor.input.reset_layout()
        self.caixa_aula_cor.input.atualizar_botao(self.caixa_aula_cor.input.cores[0])

        #Quando for entrar na tela, zera a caixa_aula_sessoes (para preencher com novos dados)
        self.caixa_aula_sessoes.reset()
