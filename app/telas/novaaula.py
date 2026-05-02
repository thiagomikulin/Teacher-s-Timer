from kivy.app import App

import traceback

from app.interface.modelos.veraula import VerAula


class NovaAula(VerAula):
    def __init__(self, **kwargs):
        super().__init__(
            texto='Criar Aula',
            titulo_popup='Criação',
            texto_confirma='Confirmar criação',
            metodo_confirma=self.criar_aula,
            **kwargs
        )

    def criar_aula(self):
        titulo = self.caixa_aula_titulo.input.text
        inicio = self.caixa_aula_hora.descinput.input.inicio.text
        fim = self.caixa_aula_hora.descinput.input.fim.text
        cor = self.caixa_aula_cor.input.cor_selecionada

        try:
            #Verificação se a aula excede o tempo
            self.check_duracao()

            #Método de criação de aula
            novo_id = self.banco.add_aula(titulo, inicio, fim, cor)

            self.caixa_aula_sessoes.aula_id = novo_id

            #Se o tempo estiver acima do tempo total da aula
            self.caixa_aula_sessoes.preencher_tempo(self.caixa_aula_hora.descinput.input.fim.text)

            self.caixa_aula_sessoes.salvar_sessoes()
        except Exception as e:
            self.conteudo_popup.text = f'Falha na criação \n Erro: {e}, {traceback.print_exc()}'
        else:
            self.conteudo_popup.text = 'Criação realizada com sucesso!'
        finally:
            self.popup.open()
            app = App.get_running_app()
            sm = app.root
            sm.current = 'main'
