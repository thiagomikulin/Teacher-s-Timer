#Modelos
from app.interface.modelos.veraula import VerAula

#Funções
from app.exec.func import duracao_aula_to_min, formatar_duracao_from_min

class EditarAula(VerAula):
    def __init__(self, **kwargs):

        self.aula_id = None
        self.ident_view = None

        super().__init__(
            texto=f'Editar Aula {self.ident_view}',
            titulo_popup='Atualização', 
            texto_confirma= 'Confirmar edição', 
            metodo_confirma=self.atualizar_aula,
            **kwargs
        )

    def on_pre_enter(self):
        super().on_pre_enter()
        if self.aula_id is not None:
            self.carrega_aula()

    def carrega_aula(self, ):
        self.navbar.texto_navbar.text =f'Editar Aula {self.ident_view}'

        colunas, aula = self.banco.get_aula_x(self.aula_id)

        #Carrega as sessões da aula
        self.caixa_aula_sessoes.carrega_lista_sessoes(self.aula_id)

        self.caixa_aula_titulo.input.text = aula['Nome']
        self.caixa_aula_hora.descinput.input.inicio.text = aula['Inicio']
        self.caixa_aula_hora.descinput.input.fim.text = aula['Fim']
        self.caixa_aula_cor.input.atualizar_botao(aula['Cor'])
        self.caixa_aula_hora.total_hora.text = formatar_duracao_from_min(duracao_aula_to_min(aula["Inicio"], aula['Fim']))

    def atualizar_aula(self):
        titulo = self.caixa_aula_titulo.input.text
        inicio = self.caixa_aula_hora.descinput.input.inicio.text
        fim = self.caixa_aula_hora.descinput.input.fim.text
        cor = self.caixa_aula_cor.input.cor_selecionada

        try:
            #Verifica se aula excede o tempo passado
            self.check_duracao()

            #Atualização da aula no BD
            self.banco.update_aula(self.aula_id, titulo, inicio, fim, cor)

            self.caixa_aula_sessoes.aula_id = self.aula_id

            self.caixa_aula_sessoes.preencher_tempo(self.caixa_aula_hora.descinput.input.fim.text)

            self.caixa_aula_sessoes.salvar_sessoes()
        except Exception as e:
            self.conteudo_popup.text = f'Falha na atualização \n Erro: \n \n {e}'
        else:
            self.conteudo_popup.text = 'Atualização realizada com sucesso!'
        finally:
            self.popup.open()

    



