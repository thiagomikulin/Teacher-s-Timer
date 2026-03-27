from kivy.app import App

import traceback

from app.modelos.veraula import VerAula


class NovaAula(VerAula):
    def __init__(self, **kwargs):
        super().__init__(texto='Criar Aula',**kwargs)
        self.popup.title = 'Criação'
        self.botao_confirma.text += 'criação'
        self.botao_confirma.on_press = self.criar_aula


    #Zera os campos de input da aula
    def on_pre_enter(self):
        super().on_pre_enter()
        self.inicio_input.text=''
        self.titulo_input.text = ''
        self.fim_input.text = ''
        self.cor_input.cor_selecionada = self.cor_input.cores[0]
        self.cor_input.atualizar_botao()
        #Quando for criar uma nova aula, zera a caixasessoes
        self.caixasessoes.reset()



    def criar_aula(self):
        titulo = self.titulo_input.text
        inicio = self.inicio_input.text
        fim = self.fim_input.text
        cor = self.cor_input.cor_selecionada

        try:
            #Verificação se a aula excede o tempo
            self.check_duracao()
            #Método de criação de aula
            novo_id = self.banco.add_aula(titulo, inicio, fim, cor)
            self.caixasessoes.aula_id = novo_id
            #TODO Método de criação de seções

            #Se o tempo estiver acima do tempo total da aula
            self.caixasessoes.preencher_tempo(self.fim_input.text)

            self.caixasessoes.salvar_sessoes()
        except Exception as e:
            self.conteudo_popup.text = f'Falha na criação \n Erro: {e}, {traceback.print_exc()}'
        else:
            self.conteudo_popup.text = 'Criação realizada com sucesso!'
        finally:
            self.popup.open()
            app = App.get_running_app()
            sm = app.root
            sm.current = 'main'
