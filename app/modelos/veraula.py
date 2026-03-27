#Kivy
from kivy.uix.screenmanager import Screen
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.widget import Widget
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.caixa.cordropdown import CorDropDown
from app.interface.caixa.caixasessoes import Caixasessoes

from app.interface.botao.srcbutton import SrcButton

#Funções
from app.exec.func import valido, duracao_aula, formatar_duracao

#VerAula - Template de visualização de aula (edição e adição)
class VerAula(Screen):
    def __init__(self, texto, banco, **kwargs):

        #Inicializações-base
        self.banco = banco
        self.texto = texto
        super().__init__(**kwargs)

        #Criação de popup
        self.conteudo_popup = Label(text='', font_size='13sp')
        self.popup = Popup(title='', content=self.conteudo_popup, size_hint=(0.3, 0.3))

        #Caixas
        #PRINCIPAL
        self.caixa = BoxLayout(orientation='vertical')

        #Barra de navegação
        self.navbar = LayoutColor(bgcolor=(0,0,1,1),orientation='horizontal', size_hint=(1, 0.15), padding=10)

        #Adições na Navbar
        self.navbar.add_widget(SrcButton('main', 'right', text='<-- Voltar', size_hint=(0.3, 1), font_size=self.navbar.height/4))
        self.navbar.add_widget(Widget(size_hint=(0.4, 1)))
        self.texto_navbar = Label(
            text=self.texto, 
            size_hint=(0.3, 1), 
            font_size=self.navbar.height/4
            )
        self.navbar.add_widget(self.texto_navbar)
        
        #Espaço para campos da tabela aula e seções
        self.boxaula = BoxLayout(orientation='vertical', size_hint=(1, 0.9), padding=8, spacing=15)

        #Título da aula
        self.caixatitulo = BoxLayout(orientation='horizontal', size_hint=(0.9, 0.1), pos_hint={'center_x': 0.5})
        self.legendatitulo = Label(text='Título:',size_hint=(0.2,1), font_size=self.caixatitulo.height/4 )
        self.titulo_input = TextInput(hint_text='Adicione seu Título',multiline=False, size_hint=(0.8,1), font_size=self.caixatitulo.height/4,)
        self.caixatitulo.add_widget(self.legendatitulo)
        self.caixatitulo.add_widget(self.titulo_input)


        #Horário da aula
        self.caixahora = BoxLayout(orientation='horizontal',size_hint=(0.9, 0.1), pos_hint={'center_x': 0.5}, spacing=8)
        #Descrição
        self.deschora = Label(text='Horário:',size_hint=(1,1), font_size=self.caixahora.height/4)
        #Horas
        self.caixatempos = BoxLayout(orientation='horizontal', size_hint=(1.3,1), padding=(-25,0,0,0), spacing=-5)
        self.inicio_input = TextInput(hint_text='Início',size_hint=(1,1), font_size=self.caixatempos.height/4, multiline=False)
        self.divisao = Label(text=' - ',size_hint=(1,1), font_size=self.caixatempos.height/4)
        self.fim_input = TextInput(hint_text='Fim',size_hint=(1,1), font_size=self.caixatempos.height/4, multiline=False)
        self.caixatempos.add_widget(self.inicio_input)
        self.caixatempos.add_widget(self.divisao)
        self.caixatempos.add_widget(self.fim_input)
        #Total
        self.desctotal = Label(text='Total:', size_hint=(1, 1), font_size=self.caixatempos.height/4)
        self.totalhora = Label(text='0h0',size_hint=(1, 1), font_size=self.caixatempos.height/4)
        self.somahora = Label(text='0h0',size_hint=(1, 1), font_size=self.caixatempos.height/4)

        #bind de controle
        self.inicio_input.bind(text=self.atualizar_duracao)
        self.fim_input.bind(text=self.atualizar_duracao)

        #Adição na box de hora
        self.caixahora.add_widget(self.deschora)
        self.caixahora.add_widget(self.caixatempos)
        self.caixahora.add_widget(self.desctotal)
        self.caixahora.add_widget(self.totalhora) #Total de horas


        #Cor da aula
        self.caixacor = BoxLayout(orientation='horizontal', size_hint=(0.9, 0.1), pos_hint={'center_x': 0.5})
        self.legenda_cor = Label(text='Cor: ', size_hint=(0.20, 1), font_size=self.caixacor.height/4)
        self.cor_input = CorDropDown(size_hint=(0.80, 1), spacing=8)
        self.caixacor.add_widget(self.legenda_cor)
        self.caixacor.add_widget(self.cor_input)

        #Seções da aula
        self.caixasessoes = Caixasessoes(banco=self.banco,orientation='vertical',pos_hint={'top': 1})


        self.botao_confirma = Button(text='Confirmar ', size_hint=(1, 0.2))

        #Adição das caixas no layout do boxaula
        self.boxaula.add_widget(self.caixatitulo) #Título
        self.boxaula.add_widget(self.caixahora) #Horário
        self.boxaula.add_widget(self.caixacor) #Cor da caixa
        self.boxaula.add_widget(self.caixasessoes) #Seções

        #Adição das caixas no layout geral
        self.caixa.add_widget(self.navbar) #Barra de navegação
        self.caixa.add_widget(self.boxaula) #Aulas
        self.caixa.add_widget(self.botao_confirma) #Botão de confirmação
        self.add_widget(self.caixa)


    def atualizar_duracao(self, *args):
        inicio = self.inicio_input.text
        fim = self.fim_input.text

        if valido(inicio) and valido(fim):
            duracao = formatar_duracao(duracao_aula(inicio, fim))
            self.totalhora.text = duracao
            #Toda vez que atualizar as horas no total do layout pai, modifica na caixasessoes
            self.caixasessoes.view_totalhora.text = f'Tempo total: {self.totalhora.text}'
            self.caixasessoes.totalhora += duracao_aula(inicio, fim)
            self.caixasessoes.tempo_maior()
        else:
            self.totalhora.text='0h0'



    def on_pre_enter(self):
        self.cor_input.reset_layout()
        self.caixasessoes.reset()
        self.atualizar_duracao()

    def check_duracao(self):
        cor = self.caixasessoes.view_soma_tempo.color
        if cor == [1,0,0,1]:
            raise TypeError('A soma das sessões \n excede o tempo total \n de aula. Verifique \n e tente novamente!')
        

