#Kivy
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.core.window import Window

#Interface
from app.interface.canva.borderbehavior import BorderBehavior

from app.interface.caixa.cordropdown import CorDropDown

from app.interface.botao.deletesessao import DeleteSessao

from app.interface.caixa.layoutcolor import LayoutColor

#Funções
from app.exec.func import valido, duracao_aula, formatar_duracao, text_to_min


#Bloco Sessões (com borda diferente para distinguir)
class Caixasessoes(BoxLayout, BorderBehavior):
    def __init__(self, banco, aula_id=-1, **kwargs):
        self.aula_id = aula_id
        self.banco = banco
        #O que ele puxa do banco de dados
        self.sessoes_pull = []
        #O que ele vai empurrar ao banco de dados
        self.sessoes_push = []

        #Controles de somatória de tempo
        self.listasoma = {}
        self.soma_tempo = 0

        #Controle de total de horas
        self.totalhora = 0
        
        
        super().__init__(**kwargs)
        self.init_border(color=(0,1,0,1), width=2)

        #Caixas
        self.caixa = BoxLayout(orientation='vertical', pos_hint={'center_y': 1})
        self.controle = BoxLayout(orientation='horizontal', size_hint=(1,None), height=50, )

        #Lista de sessões das aulas
        self.listasessoes = BoxLayout(orientation='vertical', size_hint=(1, None))
        self.scroll = ScrollView()
        self.listasessoes.bind(minimum_height=self.listasessoes.setter('height'))
        self.scroll.add_widget(self.listasessoes)

        #Caixa Controle - itens
        self.add_sessao = Button(text='Adicionar', size_hint=(0.4,1), font_size=self.caixa.height/4)
        self.add_sessao.bind(on_press = self.adicionar_sessao_push)
        self.view_totalhora = Label(text='Tempo total: 0h0', size_hint=(0.3,1), font_size=self.caixa.height/4)
        self.view_soma_tempo = Label(text='Tempo somado: 0h0', size_hint=(0.3,1), font_size=self.caixa.height/4)

        self.descricao = BoxLayout(orientation='horizontal', size_hint=(1, None), height=Window.height * 0.06)
        self.desc_texto = ['ID','Título', 'Início', 'Fim', 'Cor', 'Tempo', 'Opções']
        for desc in self.desc_texto:
            tamanho_x = 0.1
            if desc == 'Cor':
                tamanho_x = 0.3
            elif desc == 'Título':
                tamanho_x = 0.2
            else:
                tamanho_x = 0.1
            self.descricao.add_widget(Label(text=desc, size_hint_x=tamanho_x, font_size=self.descricao.height/3))

        self.carrega_lista_sessoes(self.aula_id)

        #Adições na caixa de controle
        self.controle.add_widget(self.add_sessao)
        self.controle.add_widget(self.view_totalhora)
        self.controle.add_widget(self.view_soma_tempo)


        self.caixa.add_widget(self.controle)
        self.caixa.add_widget(self.descricao)
        self.caixa.add_widget(self.scroll)
        self.add_widget(self.caixa)
    
    def carrega_lista_sessoes(self, aula_id):
        if aula_id > 0:
            self.sessoes_pull = self.banco.get_sessoes(aula_id)
        else:
            self.sessoes_pull = []

        self.sessoes_push = [dict(sessao) for sessao in self.sessoes_pull]

        #Ordena a lista pela chave do inicio (do menor inicio ao maior)
        self.sessoes_push = sorted(self.sessoes_push, key=lambda d: d['inicio'])
        
        self.criar_layout()


    def criar_layout(self):
        self.listasessoes.clear_widgets()
        if not self.sessoes_push:
            self.listasessoes.add_widget(Label(text=f'Não há sessões cadastradas para essa aula!', size_hint=(1, 0.9)))
            self.view_soma_tempo.text = '0h0'
        else:
            fonte = Window.height * 0.02
            #Se tiver sessão
            for i, sessao in enumerate(self.sessoes_push):

                #Caixa de cada seção
                nova_sessao = LayoutColor(
                    color=(1,1,1,1), 
                    bgcolor=(0,0,0,0), 
                    orientation='horizontal', 
                    size_hint=(1, None), 
                    height=Window.height * 0.08
                )

                #Índice da sessão
                indice = Label(text=str(i+1), size_hint_x=0.1, font_size=fonte)

                #Nome da sessão
                titulo = TextInput(text=sessao["nome"], size_hint_x=0.2, font_size=fonte)
                titulo.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "nome", value)) #Atualiza automaticamente na lista sessoes_push

                #Início da sessão
                inicio = TextInput(hint_text='00:00', text=sessao['inicio'], size_hint_x=0.1, font_size=fonte)
                inicio.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "inicio", value))

                #Fim da sessão
                fim = TextInput(hint_text='00:00', text=sessao['fim'], size_hint_x=0.1, font_size=fonte)
                fim.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "fim", value))

                total = Label(text='0h0', size_hint_x=0.1, font_size=fonte)
                inicio.bind(text=lambda instance, value, i=i: self.atualizar_duracao(i, total, inicio, fim, 'edit'))
                fim.bind(text=lambda instance, value, i=i: self.atualizar_duracao(i, total, inicio, fim, 'edit'))
                self.atualizar_duracao(i, total, inicio, fim)

                #Cor da sessão
                cor = CorDropDown(orientation='vertical', size_hint=(0.3,None), height=Window.height * 0.08)
                if not sessao['cor']:
                    cor.selecionar_cor(cor.cores[0])
                else:
                    cor.selecionar_cor(sessao['cor'])
                cor.reset_layout()
                cor.bind(cor_selecionada=lambda instance, value, i=i: self.atualizar_campo(i, "cor", value))

                #Opções para a sessão
                opcoes = BoxLayout(orientation='horizontal', size_hint_x=0.1)
                opcoes.add_widget(DeleteSessao(self, i, text='Excluir',font_size=fonte))

                nova_sessao.add_widget(indice)
                nova_sessao.add_widget(titulo)
                nova_sessao.add_widget(inicio)
                nova_sessao.add_widget(fim)
                nova_sessao.add_widget(cor)
                nova_sessao.add_widget(total)
                nova_sessao.add_widget(opcoes)
                self.listasessoes.add_widget(nova_sessao)
    
    def adicionar_sessao_push(self, *args):
        self.sessoes_push.append({
            "id":None,
            'aula_id':self.aula_id,
            "nome":'',
            'inicio':'',
            'fim':'',
            'cor':'#FF3D3D'
        })
        self.criar_layout()

    def salvar_sessoes(self):
        pull_dict = {s["id"]: s for s in self.sessoes_pull if s["id"] is not None}
        push_dict = {s["id"]: s for s in self.sessoes_push if s["id"] is not None}

        # -------------------
        # INSERT - se não tiver id principal
        # -------------------
        for sessao in self.sessoes_push:
            if sessao['aula_id'] == -1:
                sessao['aula_id'] = self.aula_id
            if sessao["id"] is None:
                self.banco.add_sessao(sessao)

        # -------------------
        # UPDATE
        # -------------------
        for sessao_id, sessao_push in push_dict.items():
            sessao_pull = pull_dict.get(sessao_id)

            if sessao_pull and sessao_push != sessao_pull:
                self.banco.update_sessoes(sessao_push)

        # -------------------
        # DELETE
        # -------------------
        for sessao_id in pull_dict:
            if sessao_id not in push_dict:
                self.banco.delete_sessao(sessao_id)
            
    def atualizar_campo(self, index, campo, valor):
        self.sessoes_push[index][campo] = valor

    def reset(self):
        self.aula_id = -1
        self.totalhora = 0
        self.soma_tempo = 0
        self.sessoes_pull = []
        self.sessoes_push = []
        self.listasoma = {}
        self.criar_layout()

    def atualizar_duracao(self, indice, total, inicio, fim, modo='read', *args):
        inicio = inicio.text
        fim = fim.text
        if valido(inicio) and valido(fim):
            duracao = duracao_aula(inicio, fim)
            duracao_formatada = formatar_duracao(duracao)
            total.text = duracao_formatada #Total da sessão
            self.atualizar_totalhora(str(indice), duracao, modo)
            self.listasoma[str(indice)]=duracao_aula(inicio, fim) #Adiciona no dicionário de lista de soma
            self.tempo_maior()
        else:
            total.text='0h0'

    def atualizar_totalhora(self, indice, duracao, modo):
        #Zera a soma para recalcular toda vez        self.soma_tempo = 0
        #Para cada número na lista, soma com o total da soma

        #Se adicionar (não está na lista)
        if indice not in self.listasoma:
            self.listasoma[str(indice)] = duracao
            self.soma_tempo += duracao
        #Senão, se estiver editando
        elif modo == 'edit':
            #Tira o valor atualmente na posição
            self.soma_tempo -= self.listasoma[str(indice)]
            self.listasoma[str(indice)] = duracao
            self.soma_tempo += duracao


    def tempo_maior(self):
        #Se a soma for maior que o total, muda a cor do view_soma para vermelho
        if self.soma_tempo > self.totalhora:
            self.view_soma_tempo.color = (1,0,0,1)
        else:
            self.view_soma_tempo.color = (1,1,1,1)
        self.view_soma_tempo.text = formatar_duracao(self.soma_tempo)

    def preencher_tempo(self, final_da_aula):
        ultimo_horario = self.sessoes_push[-1]
        texto_total = ''.join(self.view_totalhora.text.split()[2:])
        if text_to_min(self.view_soma_tempo.text) < text_to_min(texto_total):
            self.sessoes_push.append({
                "id":None,
                'aula_id':self.aula_id,
                "nome":'Tempo Extra',
                'inicio':ultimo_horario['fim'],
                'fim':final_da_aula,
                'cor':'#82F246'
            })
