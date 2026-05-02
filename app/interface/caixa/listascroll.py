from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.metrics import sp, dp
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup

from app.exec.func import duracao_aula_to_min, format_data, formatar_duracao_from_min, hex_to_rgba, min_to_sec, num_to_tempo_total, valido
from app.interface.botao.botaolistarelatorios import BotaoListaRelatorio
from app.interface.botao.botaorelatorio import BotaoRelatorio
from app.interface.botao.botaovereditar import BotaoVerEditar
from app.interface.botao.deleteaula import DeleteAula
from app.interface.botao.deleterelatorio import DeleteRelatorio
from app.interface.botao.deletesessao import DeleteSessao
from app.interface.caixa.layoutcolor import LayoutColor
from app.interface.input.cordropdown import CorDropDown
from app.interface.texto.textoaulas import TextoAulas
from kivy.properties import NumericProperty

class ListaScroll(BoxLayout):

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
    
        self.scroll = ScrollView(size_hint=(1, 0.8))

        self.caixa_lista = BoxLayout(orientation='vertical', size_hint=(1, None))
        self.caixa_lista.bind(minimum_height=self.caixa_lista.setter('height'))

        self.scroll.add_widget(self.caixa_lista)
        self.add_widget(self.scroll)        
    
    def update_lista(self, lista):
        self.caixa_lista.clear_widgets()
        self.lista = lista

        #Se não tiver aulas, adiciona no caixa_aulas um label que não tem aulas cadastradas
        if not self.lista:
            self.caixa_lista.add_widget(Label(text='Nenhum item cadastrado na lista', font_size=sp(14), pos_hint={'center_y':0.5}))
        else:
            #(Re)cria a listagem de aulas 
            self.criar_lista(self.lista)

    def criar_lista(self, lista):
        id_view = 1
        for i, item in enumerate(lista):
            
            #Definição da cor
            if 'Cor' in item and not 'Tempo' in item:
                cor = item['Cor']
            else:
                cor = '#000000'

            caixa_aula = LayoutColor(
                color=(1,1,1,1),
                bgcolor=hex_to_rgba(cor),
                orientation='vertical', 
                size_hint_y=None, 
                height=dp(120)
            )

#----------------------------------------------------------------------------------------------------------------------------------
            #Caixa 1 - ID e Nome
            caixa_identificador = BoxLayout(orientation='horizontal')

            #ID
            caixa_id = TextoAulas(
                        text=f'{str(id_view)}',
                        halign='center',
                        size_hint=(0.3, 1)
                    )
            caixa_identificador.add_widget(caixa_id)

            if 'Nome' in item:
                if self.editavel == False:
                    caixa_id.text += f' - {item["Nome"]}'
                else:
                    #Nome da sessão
                    nome = TextInput(
                        text=item["Nome"], 
                        size_hint=(0.3, 1), 
                        hint_text='Título da sessão',
                        multiline=False, 
                        write_tab=False,
                        use_bubble = True,
                        use_handles = True
                    )
                    nome.bind(text=lambda instance, value, i=i: self.atualizar_campo(i, "Nome", value)) #Atualiza automaticamente na lista sessoes_push
                    nome.bind(focus=self.on_textinput_focus)  # Novo binding
                    caixa_identificador.add_widget(nome)

                        #Data do relatório
            if 'Data' in item:
                caixa_id.text += f' - {format_data(item["Data"])}'

            caixa_aula.add_widget(caixa_identificador)

#-----------------------------------------------------------------------------------------------------------------------------------            

            #Caixa 2 - Horários, tempo planejado, tempo restante
            caixa_horarios = BoxLayout(orientation='horizontal')

            if 'Tempo Planejado' in item:
                caixa_horarios.add_widget(
                    TextoAulas(
                        text=f'Tempo Planejado: {num_to_tempo_total( min_to_sec( item["Tempo Planejado"] ))}',
                        size_hint_x=0.3,
                        font_size=sp(12)
                    )
                )

            if 'Tempo Restante' in item:
                caixa_horarios.add_widget(
                    TextoAulas(
                        text=f'Tempo Restante: {num_to_tempo_total( item["Tempo Restante"] )}',
                        size_hint_x=0.3,
                        font_size=sp(12)
                    )
                )
                caixa_horarios.add_widget(
                    TextoAulas(
                        text=f'Tempo Utilizado: {num_to_tempo_total(min_to_sec(item["Tempo Planejado"]) - item["Tempo Restante"])}',
                        size_hint_x=0.2,
                        font_size=sp(12)
                    )
                )
            
            #Horários da aula & tempo total (só se tiver inicio e fim) 
            #Tempo de aula
            if all(chave in item for chave in ['Inicio', 'Fim']):
                if self.editavel == False:
                    caixa_horarios.add_widget(
                        TextoAulas(
                            text=f'{item["Inicio"]} - {item["Fim"]} - ({formatar_duracao_from_min(duracao_aula_to_min(item["Inicio"], item["Fim"]))})', 
                            halign='center', 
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
                    inicio.bind(focus=self.on_textinput_focus)  # Novo binding
                    caixa_horarios.add_widget(inicio)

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
                    fim.bind(focus=self.on_textinput_focus)  # Novo binding
                    caixa_horarios.add_widget(fim)

                    total = Label(text='0h0', size_hint_x=0.1, font_size=sp(12))
                    inicio.bind(text=lambda instance, value, i=i: self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text, 'edit'))
                    fim.bind(text=lambda instance, value, i=i: self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text, 'edit'))
                    caixa_horarios.add_widget(total)

                    self.atualizar_duracao_total_sessao(i, total, inicio.text, fim.text)
                
            caixa_aula.add_widget(caixa_horarios)

#-----------------------------------------------------------------------------------------------------------------------------------            

            if 'Cor' in item and 'Tempo' in item:
                #Cor da sessão
                cor = CorDropDown(orientation='horizontal', size_hint_x=1, size_hint_y=None, height=dp(30))
                if not item['Cor']:
                    cor.selecionar_cor(cor.cores[0])
                else:
                    cor.selecionar_cor(item['Cor'])
                cor.reset_layout()
                cor.bind(cor_selecionada=lambda instance, value, i=i: self.atualizar_campo(i, "Cor", value))
                caixa_aula.add_widget(cor)

#-----------------------------------------------------------------------------------------------------------------------------------

            #Opções de edição da aula
            if 'Opções' in item:
                opcoes = BoxLayout(orientation='horizontal')
                #Iniciar
                for opcao in item['Opções']:
                    if 'Iniciar Aula' in opcao:
                        opcoes.add_widget(BotaoVerEditar(
                            item['ID'], 
                            id_view, 
                            destino='startaula', 
                            direcao='left', 
                            source='app/resources/play.png', 
                            height = opcoes.height))
                    if 'Editar Aula' in opcao:    
                        #Editar
                        opcoes.add_widget(BotaoVerEditar(
                            item['ID'], 
                            id_view, 
                            destino='editaula', 
                            direcao='left', 
                            source='app/resources/edit.png', 
                            height = opcoes.height)) #Precisa ter index no botão, para
                        
                    if 'Relatório Aula' in opcao:
                        #Ver relatórios
                        opcoes.add_widget(BotaoListaRelatorio(
                            self.banco,
                            item['ID'], 
                            id_view, 
                            self.popup_sem_dados,
                            destino='listarelatorio',
                            direcao='left', 
                            height = opcoes.height,
                            ))
                    if 'Excluir Aula' in opcao:    
                        #Excluir
                        opcoes.add_widget(DeleteAula(
                            item["ID"], #Só pra excluir do BD 
                            self.banco, 
                            height = opcoes.height)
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


#-----------------------------------------------------------------------------------------------------------------------------------            
            #Adição dos itens na lista
            self.caixa_lista.add_widget(caixa_aula)
            id_view += 1
    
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

    def on_textinput_focus(self, instance, value):
        if not value:  # Quando o TextInput perde o foco
            self.scroll.do_scroll_x = True  # Reativa o scroll horizontal
        else:
            self.scroll.do_scroll_x = False  # Desativa o scroll horizontal para evitar conflitos com o TextInput