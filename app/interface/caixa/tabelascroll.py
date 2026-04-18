
from kivy.app import App
from kivy.properties import NumericProperty
from kivy.core.window import Window
from kivy.metrics import dp, sp
from kivy.uix.scrollview import ScrollView
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup

from app.interface.botao.botaorelatorio import BotaoRelatorio
from app.interface.botao.deleterelatorio import DeleteRelatorio
from app.interface.botao.deletesessao import DeleteSessao
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.input.cordropdown import CorDropDown
from app.interface.texto.textoaulas import TextoAulas
from app.interface.botao.botaolistarelatorios import BotaoListaRelatorio
from app.interface.botao.botaovereditar import BotaoVerEditar
from app.interface.botao.deleteaula import DeleteAula

from app.exec.func import hex_to_rgba, formatar_duracao_from_min, duracao_aula_to_min, cortar_texto, format_data, min_to_sec, num_to_tempo_total, valido

class TabelaScroll(BoxLayout):

    """
    Esta classe deverá ser utilizada apenas na versão desktop do aplicativo.
    Para melhor adaptação à versão mobile, a classe ListaScroll será utilizada, por ter uma estrutura menos blocada.
    """

    #Declarada para ser lida pelo bind da caixasessoes
    soma_tempo_sessoes = NumericProperty(0)

    def __init__(self, banco, tela, editavel, lista_desc, lista, **kwargs):
        super().__init__(**kwargs)

        self.banco = banco
        self.tela = tela
        self.editavel = editavel

        #Específico para mostrat total das sessões
        self.soma_tempo_sessoes = 0
        self.dict_soma_tempo_sessoes = {}

        self.lista_desc = lista_desc
        self.lista = lista

        self.descricao = LayoutColor(
            bgcolor=(0.3, 0.3, 0.3,0.2),    #Fundo cinza
            color=(0.5,0.5,0.5,1),                #Borda branca
            width=2 ,                       #Largura da borda 1
            orientation='horizontal',       #Orientação da caixa-chave (esquerda - direita)
            size_hint=(1, None),            #Sem proporção de altura
            height=dp(56),                  #Altura em density-independent pixels
        )
                
        self.scroll = ScrollView(size_hint=(1, 0.8))

        self.caixa_lista = BoxLayout(orientation='vertical', size_hint=(1, None))
        self.caixa_lista.bind(minimum_height=self.caixa_lista.setter('height'))

        self.scroll.add_widget(self.caixa_lista)
        self.add_widget(self.descricao)
        self.add_widget(self.scroll)

    def update_lista(self, cabecalho, lista):
        self.descricao.clear_widgets()
        self.caixa_lista.clear_widgets()
        self.lista_desc = cabecalho
        self.lista = lista

        self.criar_cabeçalho()
        #Se não tiver aulas, adiciona no caixa_aulas um label que não tem aulas cadastradas
        if not self.lista:
            self.caixa_lista.add_widget(Label(text='Nenhum item cadastrado na lista', font_size=sp(14), pos_hint={'center_y':0.5}))
        else:
            #(Re)cria a listagem de aulas 
            self.criar_lista(self.lista)
            

    def criar_cabeçalho(self, ):
        #A ideia é que a soma de todos os tamanhos SEMPRE feche 1
            #Aula - ID (0.05), Nome(0.4), Horário(0.2), Tempo(0.2), Opções(0.25)
            if 'Horário' in self.lista_desc:
                for desc in self.lista_desc:
                    if desc == 'ID':
                        tamanho = 0.05
                    elif desc == 'Nome':
                        tamanho = 0.4
                    elif desc == 'Horário':
                        tamanho = 0.2
                    elif desc == 'Tempo':
                        tamanho = 0.1
                    elif desc == 'Opções':
                        tamanho = 0.25
                    else:
                        continue
                    self.descricao.add_widget(TextoAulas(wrap=True, bordas=(0.5,0.5,0.5,1),text=desc, halign='center', size_hint_x=tamanho, font_size=sp(14)))

            #Sessões - ID, Nome, Inicio, Fim, Tempo, Cor, Opções
            elif 'Inicio' in self.lista_desc:
                for desc in self.lista_desc:
                    if desc == 'ID':
                        tamanho = 0.05
                    elif desc == 'Nome':
                        tamanho = 0.35
                    elif desc == 'Inicio':
                        tamanho = 0.1
                    elif desc == 'Fim':
                        tamanho = 0.1
                    elif desc == 'Tempo':
                        tamanho = 0.1
                    elif desc == 'Cor':
                        tamanho = 0.15
                    elif desc == 'Opções':
                        tamanho = 0.15
                    else:
                        continue
                    self.descricao.add_widget(TextoAulas(wrap=True, bordas=(0.5,0.5,0.5,1),text=desc, halign='center', size_hint_x=tamanho, font_size=sp(14)))

            #Relatório - ID, Data, Tempo Planejado, Tempo Restante, Opções
            elif 'Data' in self.lista_desc:
                for desc in self.lista_desc:
                    if desc == 'ID':
                        tamanho = 0.05
                    elif desc == 'Data':
                        tamanho = 0.2
                    elif desc == 'Tempo Planejado':
                        tamanho = 0.2
                    elif desc == 'Tempo Restante':
                        tamanho = 0.2
                    elif desc == 'Opções':
                        tamanho = 0.25
                    elif desc == 'Tempo Total':
                        tamanho = 0.2
                    else:
                        continue
                    self.descricao.add_widget(TextoAulas(wrap=True, bordas=(0.5,0.5,0.5,1),text=desc, halign='center', size_hint_x=tamanho, font_size=sp(14)))

            #Relatório - Sessões - ID, Nome, Tempo Planejado, Tempo Restante
            else:
                for desc in self.lista_desc:
                    if desc == 'ID':
                        tamanho = 0.05
                    elif desc == 'Nome':
                        tamanho = 0.4
                    elif desc == 'Tempo Planejado':
                        tamanho = 0.2
                    elif desc == 'Tempo Restante':
                        tamanho = 0.2
                    elif desc == 'Tempo Total':
                        tamanho = 0.2
                    else:
                        continue
                    self.descricao.add_widget(TextoAulas(wrap=True, bordas=(0.5,0.5,0.5,1),text=desc, halign='center', size_hint_x=tamanho, font_size=sp(14)))

            

    def criar_lista(self, lista):
        id_view = 1
        for i, item in enumerate(lista):

#-------------------------------------------------------------------------------------------------------------------------------------------
            #Definição da cor
            if 'Cor' in item and not 'Tempo' in item:
                cor = item['Cor']
            else:
                cor = '#000000'

            caixa_aula = LayoutColor(
                color=(1,1,1,1),
                bgcolor=hex_to_rgba(cor),
                orientation='horizontal', 
                size_hint_y=None, 
                height=dp(56)
            )

#-------------------------------------------------------------------------------------------------------------------------------------------
            #Id do item
            caixa_aula.add_widget(
                TextoAulas(
                    text=str(id_view),
                    halign='center', 
                    font_size=sp(12), 
                    size_hint_x = 0.05
                )
            )

#-------------------------------------------------------------------------------------------------------------------------------------------

            #Nome da aula
            if 'Nome' in item:
                if self.editavel == False:
                    caixa_aula.add_widget( 
                        TextoAulas( 
                            text=cortar_texto(item['Nome']), 
                            font_size=sp(10), 
                            size_hint_x = 0.4
                        ) 
                    )
                else:
                    #Nome da sessão
                    nome = TextInput(
                        text=item["Nome"], 
                        size_hint_x=0.35, 
                        font_size=sp(12), 
                        multiline=False, 
                        write_tab=False,
                        use_bubble = True,
                        use_handles = True
                    )
                    nome.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "Nome", value)) #Atualiza automaticamente na lista sessoes_push
                    caixa_aula.add_widget(nome)
                     
#-------------------------------------------------------------------------------------------------------------------------------------------

            #Data do relatório
            if 'Data' in item:
                caixa_aula.add_widget(
                    TextoAulas(
                        text=format_data(item['Data']),
                        size_hint_x=0.2,
                        font_size=sp(12)
                    )
                )

            if 'Tempo Planejado' in item:
                caixa_aula.add_widget(
                    TextoAulas(
                        text=num_to_tempo_total( min_to_sec( item['Tempo Planejado'] ) ),
                        size_hint_x=0.2,
                        font_size=sp(12)
                    )
                )

            if 'Tempo Restante' in item:
                caixa_aula.add_widget(
                    TextoAulas(
                        text=num_to_tempo_total(item['Tempo Restante']),
                        size_hint_x=0.2,
                        font_size=sp(12)
                    )
                )
                caixa_aula.add_widget(
                    TextoAulas(
                        text=num_to_tempo_total(min_to_sec(item['Tempo Planejado']) - item['Tempo Restante']),
                        size_hint_x=0.2,
                        font_size=sp(12)
                    )
                )
                
    


#-------------------------------------------------------------------------------------------------------------------------------------------

            #Horários da aula e tempo total (só se tiver inicio e fim)
            if all(chave in item for chave in ['Inicio', 'Fim']):
                if self.editavel == False:
                    caixa_aula.add_widget(
                        TextoAulas(
                            text=f'({item["Inicio"]} - {item["Fim"]})', 
                            halign='center', 
                            font_size=sp(12), 
                            size_hint_x = 0.2
                        )
                    )
                    #Tempo de aula
                    caixa_aula.add_widget(
                        TextoAulas(
                            text=formatar_duracao_from_min(duracao_aula_to_min(item["Inicio"], item["Fim"])), 
                            halign='center', 
                            font_size=sp(12), 
                            size_hint_x = 0.1
                        ) 
                    )
                else:

                    #Início da sessão
                    inicio = TextInput(
                        hint_text='00:00', 
                        text=item['Inicio'], 
                        size_hint_x=0.1, 
                        font_size=sp(12), 
                        multiline=False, 
                        write_tab=False,
                        use_bubble = True,
                        use_handles = True
                    )
                    inicio.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "Inicio", value))
                    caixa_aula.add_widget(inicio)

                    #Fim da sessão
                    fim = TextInput(
                        hint_text='00:00', 
                        text=item['Fim'], 
                        size_hint_x=0.1, 
                        font_size=sp(12), 
                        multiline=False, 
                        write_tab=False,
                        use_bubble = True,
                        use_handles = True
                    )
                
                    fim.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "Fim", value))
                    caixa_aula.add_widget(fim)

                    total = Label(text='0h0', size_hint_x=0.1, font_size=sp(12))
                    inicio.bind(text=lambda instance, value, i=i: self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text, 'edit'))
                    fim.bind(text=lambda instance, value, i=i: self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text, 'edit'))
                    caixa_aula.add_widget(total)

                    self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text)
                
                
            
#-------------------------------------------------------------------------------------------------------------------------------------------

            if 'Cor' in item and 'Tempo' in item:
                #Cor da sessão
                cor = CorDropDown(orientation='vertical', size_hint_x=0.15, size_hint_y=None, height=dp(56))
                if not item['Cor']:
                    cor.selecionar_cor(cor.cores[0])
                else:
                    cor.selecionar_cor(item['Cor'])
                cor.reset_layout()
                cor.bind(cor_selecionada=lambda instance, value, i=i: self.atualizar_campo(i, "Cor", value))
                caixa_aula.add_widget(cor)

#-------------------------------------------------------------------------------------------------------------------------------------------

            #Opções de edição da aula
            if 'Opções' in item:
                if len(item['Opções']) < 2:
                    tamanho = 0.15
                else:
                    tamanho = 0.25
                opcoes = BoxLayout(orientation='horizontal', size_hint_x = tamanho)
                #Iniciar
                for opcao in item['Opções']:
                    if 'Iniciar Aula' in opcao:
                        opcoes.add_widget(BotaoVerEditar(
                            item['ID'], 
                            id_view, 
                            destino='startaula', 
                            direcao='left', 
                            source='app/resources/play.png', 
                            height = opcoes.height/6))
                    if 'Editar Aula' in opcao:    
                        #Editar
                        opcoes.add_widget(BotaoVerEditar(
                            item['ID'], 
                            id_view, 
                            destino='editaula', 
                            direcao='left', 
                            source='app/resources/edit.png', 
                            height = opcoes.height/6)) #Precisa ter index no botão, para
                        
                    if 'Relatório Aula' in opcao:
                        #Ver relatórios
                        opcoes.add_widget(BotaoListaRelatorio(
                            self.banco,
                            item['ID'], 
                            id_view, 
                            self.popup_sem_dados,
                            destino='listarelatorio',
                            direcao='left', 
                            height = opcoes.height/6,
                            ))
                    if 'Excluir Aula' in opcao:    
                        #Excluir
                        opcoes.add_widget(DeleteAula(
                            item["ID"], #Só pra excluir do BD 
                            self.banco, 
                            height = opcoes.height/6)
                        )
                    if 'Ver Relatório' in opcao:
                        opcoes.add_widget(BotaoRelatorio(
                                banco=self.banco, 
                                ident_view=id_view, 
                                id_relatorio = item['ID'],
                                destino='relatorio', 
                                direcao='left'
                            )
                        )
                    
                    if 'Excluir Sessão' in opcao:
                        opcoes.add_widget(DeleteSessao(self, i, text='Excluir', font_size=sp(10)))

                    if 'Excluir Relatório' in opcao:
                        opcoes.add_widget(DeleteRelatorio(self.banco, item['ID']))
                
                #Adição dos botões de edição na caixa da aula
                caixa_aula.add_widget(opcoes)

            #Incremento do id do usuário
            id_view += 1

            self.caixa_lista.add_widget(caixa_aula)
    
#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def atualizar_campo(self, index, campo, valor):
        self.lista[index][campo] = valor

#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    
    def atualizar_duracao_total_sessao(self, indice, total, inicio, fim, modo='read', *args):
        
        """
        Atualizar valor da soma de sessões com base na somatória das sessões
        """
        if valido(inicio) and valido(fim):
            duracao = duracao_aula_to_min(inicio, fim)
            duracao_formatada = formatar_duracao_from_min(duracao)
            total.text = duracao_formatada #Total da sessão
            
            #Modifica a soma de tempo da sessão
            self.atualizar_soma_tempo_sessoes(str(indice), duracao, modo)
        else:
            total='0h0'

#=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=

    def atualizar_soma_tempo_sessoes(self, indice, duracao, modo):
        """
        Zera a soma para recalcular toda vez
        Para cada número na lista, soma com o total da soma
        
        Índice = chave que será usada para identificar o total modificado
        Duração = duração em minutos da sessão
        Modo = Edição/adição (para distinguir se o elemento já existe)
        """

        if modo == 'read':
            if indice not in self.dict_soma_tempo_sessoes:
                self.dict_soma_tempo_sessoes[str(indice)] = duracao
                self.soma_tempo_sessoes += duracao
        
        #Senão, se estiver editando
        elif modo == 'edit':
            if indice in self.dict_soma_tempo_sessoes:
                #Subtrai o valor atual no índice do dicionário da soma de tempo das sessões
                self.soma_tempo_sessoes -= self.dict_soma_tempo_sessoes[str(indice)]
            #Adiciona o valor atualizado
            self.dict_soma_tempo_sessoes[str(indice)] = duracao
            #Adiciona o novo valor à soma de tempo das sessões
            self.soma_tempo_sessoes += duracao

    def popup_sem_dados(self):
        self.popup_sem_dados = Popup(title='Sem dados', size_hint=(0.5, 0.5))
        popup_content = BoxLayout(orientation='vertical')
        mensagem = Label(text=f'Esta aula parece não ter relatórios!')
        popup_content.add_widget(mensagem)
        self.popup_sem_dados.content=popup_content
        self.popup_sem_dados.open()

#{'ID': 1, 'Nome':'Aula 1', 'Início': '09:00', 'Fim': '11:00', 'Cor': '#FF3D3D', 'Opções': ['Iniciar', 'Editar', 'Relatórios', 'Excluir']}