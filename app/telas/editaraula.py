#Modelos
from app.modelos.veraula import VerAula

#Funções
from app.exec.func import duracao_aula, formatar_duracao

class EditarAula(VerAula):
    def __init__(self, **kwargs):
        self.aula_id = None
        self.ident_view = None
        super().__init__(texto=f'Editar Aula {self.ident_view}', **kwargs)
        self.popup.title = 'Atualização'
        self.botao_confirma.text += 'edição'
        self.botao_confirma.on_press = self.atualizar_aula


    def carrega_aula(self, ):
        aula = self.banco.get_aula_x(self.aula_id)

        #Carrega sessões
        #Carrega as sessões da aula
        self.caixasessoes.carrega_lista_sessoes(self.aula_id)

        self.titulo_input.text = aula['nome']
        self.inicio_input.text = aula['inicio']
        self.fim_input.text = aula['fim']
        self.cor_input.cor_selecionada = aula['cor']
        self.cor_input.atualizar_botao()
        self.totalhora.text = formatar_duracao(duracao_aula(aula["inicio"], aula['fim']))

    def on_pre_enter(self):
        super().on_pre_enter()
        if self.aula_id is not None:
            self.carrega_aula()

    def atualizar_aula(self):
        titulo = self.titulo_input.text
        inicio = self.inicio_input.text
        fim = self.fim_input.text
        cor = self.cor_input.cor_selecionada

        try:
            #Verifica se aula excede o tempo passado
            self.check_duracao()

            # Se for nova aula
            if self.aula_id is None or self.aula_id <= 0:
                self.aula_id = self.banco.add_aula(titulo, inicio, fim, cor)
            else:
                #  Se já existe
                self.banco.update_aula(self.aula_id, titulo, inicio, fim, cor)

            self.caixasessoes.aula_id = self.aula_id

            self.caixasessoes.preencher_tempo(self.fim_input.text)

            self.caixasessoes.salvar_sessoes()
        except Exception as e:
            self.conteudo_popup.text = f'Falha na atualização \n Erro: \n \n {e}'
        else:
            self.conteudo_popup.text = 'Atualização realizada com sucesso!'
        finally:
            self.popup.open()

    def recarregar_id_view(self):
        self.navbar.texto_navbar.text =f'Editar Aula {self.ident_view}'

    



