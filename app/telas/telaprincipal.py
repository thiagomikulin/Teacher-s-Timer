#Kivy
from kivy.core.window import Window
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.widget import Widget

#Interface
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.texto.textoaulas import TextoAulas
from app.interface.botao.botaovereditar import BotaoVerEditar
from app.interface.botao.deleteaula import DeleteAula

#Botões
from app.interface.botao.srcbutton import SrcButton

#Funções
from app.exec.func import hex_to_rgba, duracao_aula, cortar_texto, formatar_duracao

#Responsividade
from app.interface.response.response import fontes_celular, fontes_computador




class TelaPrincipal(Screen):
    def __init__(self, banco, **kwargs):
        self.banco = banco
        super().__init__(**kwargs)

        # Caixas
        # PRINCIPAL
        self.caixa = BoxLayout(
            orientation='vertical'
        )

        # Barra de navegação
        self.navbar = LayoutColor(
            bgcolor=(0,0,1,1), #Cor de fundo
            orientation='horizontal', #Orientação da barra (esquerda - direita)
            padding=15, #Espaçamento dos itens filho
            size_hint=(1, 0.15) #Tamanho (baseado em porcentagem da tela)
        )

        # Aulas existentes
        self.caixa_aulas = BoxLayout(
            orientation='vertical', #Orientação da lista de aulas (cma - baixo)
            padding=8, #Espaço interno de elementos-filho
            spacing=10, #Espaçamento entre aulas
            size_hint_y=None, #Sem controle de altura (para scrollview)
            pos_hint={'top',1} #Posição referente ao topo - 1 (o mais em cima possível)
        )
        # Força o caixa_aulas a ajustar sua altura conforme a quantidade de elementos neste (altura configurada pela altura dos elementos filhos)
        self.caixa_aulas.bind(minimum_height=self.caixa_aulas.setter('height'))
        self.scroll = ScrollView(
            size_hint=(1, 0.8) #Tamanho do Scrollview (80% da tela)
        )
        self.scroll.add_widget(self.caixa_aulas)

    #------------------------------------------------------------------------------------------------------------------------------------

        # Barra de navegação - config
        self.navbar.add_widget(Label(text="Teacher's Timer", size_hint=(0.3, 1),font_size = self.navbar.height/4)) #Título do App
        self.navbar.add_widget(Widget(size_hint=(0.4, 1))) #Widget de espaçamento
        self.add_aula = SrcButton(
            'novaaula', #Caminho da nova janela
            'left', #Direção pela qual vai
            text='Criar nova Aula', #Texto do botão
            size_hint=(0.3, 1), #Tamanho relativo à navbar
            font_size = self.height/5
        )
        self.navbar.add_widget(self.add_aula)

    #------------------------------------------------------------------------------------------------------------------------------------

        #Adição dos blocos no layout principal
        self.caixa.add_widget(self.navbar)
        self.criar_cabecalho() #Cabeçalho fixo acima do add_aulas
        self.caixa.add_widget(self.scroll)

    #------------------------------------------------------------------------------------------------------------------------------------

        #Adição dos bloco principal na tela
        self.add_widget(self.caixa)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    #Antes de entrar na tela, atualiza a lista (só funciona com tela)
    def on_pre_enter(self):
        self.update_lista()

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    def update_lista(self):
        #Limpar lista de aulas (contidas dentro do caixa_aulas)
        self.caixa_aulas.clear_widgets()

        #Buscar do BD por todas as aulas
        self.aulas = self.banco.get_aulas()

        #Se não tiver aulas, adiciona no caixa_aulas um label que não tem aulas cadastradas
        if not self.aulas:
            self.caixa_aulas.add_widget(Label(text='Nenhuma aula cadastrada', font_size = self.caixa_aulas.height/8))
            return
        
        #(Re)cria a listagem de aulas 
        self.criar_aulas(self.aulas)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

    #Criação dos títulos do banco de dados
    def criar_cabecalho(self):
        #Define a caixa onde vão os itens (com cor cinza)
        caixa_chave = LayoutColor(
            bgcolor=(0.3, 0.3, 0.3,0.2),    #Fundo cinza
            color=(1,1,1,1),                #Borda branca
            width=1 ,                       #Largura da borda 1
            orientation='horizontal',       #Orientação da caixa-chave (esquerda - direita)
            size_hint=(1, None),            #
            height=50,
            padding=8, 
        )
        colunas = ['ID', 'Nome', 'Horário', 'Tempo', 'Opções']
        for descricao in colunas:
            #Controle de tamanhos (variável, mas última etapa igual)
            larg = 0.2
            if descricao == 'ID':
                larg = 0.05
            elif descricao == 'Nome':
                larg = 0.3
            elif descricao == 'Horário':
                larg = 0.15
            elif descricao == 'Tempo':
                larg = 0.1
            caixa_chave.add_widget(TextoAulas(text=f'{descricao}', halign='center', size_hint_x=larg, font_size=caixa_chave.height/2.5))
        self.caixa.add_widget(caixa_chave)

#=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/=/

#Criação da listagem de aulas
    def criar_aulas(self, aulas):
        #Id de visualização das aulas - mais fácil de visualizar ao usuário
        id_view = 1
        for aula in aulas:
            #Criação da caixa da aula (com a cor da aula)
            caixa_aula = LayoutColor(bgcolor=hex_to_rgba(aula["Cor"]),orientation='horizontal', size_hint_y=None, height=80)

            #Index da aula
            caixa_aula.add_widget( TextoAulas( text=str(id_view), halign='center', font_size=caixa_aula.height/3, size_hint_x = 0.05 ) )

            #Nome da aula
            caixa_aula.add_widget( TextoAulas( text=cortar_texto(aula['Nome']), font_size=caixa_aula.height/4, size_hint_x = 0.3) )

            #Horários da aula
            caixa_aula.add_widget( TextoAulas (text=f'({aula["Inicio"]} - {aula["Fim"]})', halign='center', font_size=caixa_aula.height/4, size_hint_x = 0.15) )

            #Tempo de aula
            caixa_aula.add_widget( TextoAulas (text=formatar_duracao(duracao_aula(aula["Inicio"], aula["Fim"])), halign='center', font_size=caixa_aula.height/3, size_hint_x = 0.1) )

            #Opções de edição da aula
            opcoes = BoxLayout(orientation='horizontal', size_hint_x = 0.2)
            #Iniciar
            opcoes.add_widget(BotaoVerEditar('startaula', 'left', aula['ID'], id_view, text='Iniciar Aula',font_size = opcoes.height/5))
            #Editar
            opcoes.add_widget(BotaoVerEditar('editaula', 'left', aula['ID'], id_view, text='Editar aula', font_size = opcoes.height/5)) #Precisa ter index no botão, para
            #Excluir
            botao_excluir = DeleteAula(id=aula["ID"], banco=self.banco,text='Excluir', font_size = opcoes.height/5)
            opcoes.add_widget(botao_excluir)

            #Incremento do id do usuário
            id_view += 1

            #Adição dos botões de edição na caixa da aula
            caixa_aula.add_widget(opcoes)

            #Bloco da aula é adicionado na lista vertical de aulas
            self.caixa_aulas.add_widget(caixa_aula)

        