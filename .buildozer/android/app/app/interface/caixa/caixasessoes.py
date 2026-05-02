#Kivy
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.metrics import dp, sp

#Interface
from app.interface.caixa.listascroll import ListaScroll
from app.interface.canva.borderbehavior import BorderBehavior

from app.interface.input.cordropdown import CorDropDown

from app.interface.botao.deletesessao import DeleteSessao

from app.interface.caixa.layoutcolor import LayoutColor

from app.interface.caixa.tabelascroll import TabelaScroll
from app.interface.caixa.controlesessoes import ControleSessoes

#Funções
from app.exec.func import valido, duracao_aula_to_min, formatar_duracao_from_min, text_to_min


#Bloco Sessões (com borda diferente para distinguir)
class Caixasessoes(BoxLayout, BorderBehavior):
    def __init__(self, banco, aula_id=-1, **kwargs):

        self.banco = banco

        self.aula_id = aula_id
        
        self.cabecalho = []
        self.sessoes_pull = [] #O que ele puxa do banco de dados
        self.sessoes_push = [] #O que ele vai empurrar ao banco de dados
        
        super().__init__(**kwargs)
        self.init_border(color=(0,1,0,1), width=2)

        #Caixas
        self.caixa = BoxLayout(orientation='vertical', pos_hint={'center_y': 1})

        Window.bind(size=self.update_layout)
        self.update_layout()

        self.carrega_lista_sessoes(self.aula_id)

        self.add_widget(self.caixa)


    def update_layout(self, *args):
        self.caixa.clear_widgets()
        app = App.get_running_app()
        self.layout = app.get_layout_mode()

        self.caixa_controle = ControleSessoes(
            callback=self.adicionar_sessao_push,
            orientation='horizontal', 
            size_hint=(1,None), 
            height=dp(56),)
        self.caixa_controle.bind(tempo_planejado=self.update_tempos)

        if self.layout == 'desktop':
            self.caixa_lista = TabelaScroll(
                self.banco, 
                'editaula', 
                True, 
                self.cabecalho, 
                self.sessoes_push, 
                orientation='vertical', 
                size_hint=(1, 1)
            )
        else:
            self.caixa_lista = ListaScroll(
                self.banco, 
                'editaula', 
                True, 
                None, 
                self.sessoes_push, 
                orientation='vertical', 
                size_hint=(1, 1)
            )


        if self.layout == 'desktop':
            self.caixa_lista.update_lista(self.cabecalho, self.sessoes_push)
        else:
            self.caixa_lista.update_lista(self.sessoes_push)

        self.update_tempos()
        self.caixa_lista.bind(soma_tempo_sessoes=self.update_tempos)

        self.caixa.add_widget(self.caixa_controle)
        self.caixa.add_widget(self.caixa_lista)
            
#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=
    
    def carrega_lista_sessoes(self, aula_id):

        self.cabecalho, self.sessoes_pull = self.banco.get_sessoes(aula_id)

        self.sessoes_push = [dict(sessao) for sessao in self.sessoes_pull]

        #Ordena a lista pela chave do inicio (do menor inicio ao maior)
        self.sessoes_push = sorted(self.sessoes_push, key=lambda d: d['Inicio'])
        
        self.caixa_controle.sessao_soma_tempos.text = '0h0'
        
        if self.layout == 'desktop':
            self.caixa_lista.update_lista(self.cabecalho, self.sessoes_push)
        else:
            self.caixa_lista.update_lista(self.sessoes_push)
        

#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def adicionar_sessao_push(self, *args):
        self.sessoes_push.append({
            "ID":None,
            'ID da Aula':self.aula_id,
            "Nome":'',
            'Inicio':'',
            'Fim':'',
            'Tempo':'0h0',
            'Cor':'#FF3D3D',
            'Opções':['Excluir Sessão']
        })
        if self.layout == 'desktop':
            self.caixa_lista.update_lista(self.cabecalho, self.sessoes_push)
        else:
            self.caixa_lista.update_lista(self.sessoes_push)

    
    def preencher_tempo(self, final_da_aula):
        ultimo_horario = self.sessoes_push[-1]
        if self.caixa_lista.soma_tempo_sessoes < self.caixa_controle.tempo_planejado:
            self.sessoes_push.append({
                "ID":None,
                'ID da Aula':self.aula_id,
                "Nome":'Tempo Extra',
                'Inicio':ultimo_horario['Fim'],
                'Fim':final_da_aula,
                'Cor':'#82F246'
            })

#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def reset(self):
        self.aula_id = -1
        self.caixa_controle.tempo_planejado = 0
        self.caixa_lista.soma_tempo_sessoes = 0
        self.sessoes_pull = []
        self.sessoes_push = []
        if self.layout == 'desktop':
            self.caixa_lista.update_lista(self.cabecalho, self.sessoes_push)
        else:
            self.caixa_lista.update_lista(self.sessoes_push)

#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def update_tempos(self, *args):
        self.caixa_controle.sessao_soma_tempos.text=formatar_duracao_from_min(self.caixa_lista.soma_tempo_sessoes)
        self.caixa_controle.aula_tempo_planejado.text = formatar_duracao_from_min(self.caixa_controle.tempo_planejado)
        self.tempo_maior()

    def tempo_maior(self):
        #Se a soma for maior que o total, muda a cor do sessao_soma_tempos para vermelho
        if self.caixa_lista.soma_tempo_sessoes > self.caixa_controle.tempo_planejado:
            self.caixa_controle.sessao_soma_tempos.color = (1,0,0,1)
        else:
            self.caixa_controle.sessao_soma_tempos.color = (1,1,1,1)

#-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def salvar_sessoes(self):
        pull_dict = {s["ID"]: s for s in self.sessoes_pull if s["ID"] is not None}
        push_dict = {s["ID"]: s for s in self.sessoes_push if s["ID"] is not None}

        # -------------------
        # INSERT - se não tiver id principal
        # -------------------
        for sessao in self.sessoes_push:
            if sessao['ID da Aula'] == -1:
                sessao['ID da Aula'] = self.aula_id
            if sessao["ID"] is None:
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
