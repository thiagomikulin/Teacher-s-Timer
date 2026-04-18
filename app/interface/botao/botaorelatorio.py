from kivy.app import App

from app.interface.botao.srcbutton import SrcButton

class BotaoRelatorio(SrcButton):
    def __init__(self, banco, ident_view=0, id_relatorio=0, dados_relatorio=None, callback=None, **kwargs):
        super().__init__(**kwargs)
        self.background_color = (0.5,0.5,0.5,0.5)
        self.source = 'app/resources/report.png'
    
        self.banco = banco

        self.ident_view = ident_view
        self.id_relatorio = id_relatorio

        self.dados_relatorio = dados_relatorio
        self.callback = callback

    def on_press(self):

        app = App.get_running_app()
        tela_atual = app.root.current
        #Se estiver saindo da tela de aula (cria um relatório)

        if tela_atual == 'startaula':
            
            #Adiciona o id da aula para busca na tela
            self.ident_view = self.dados_relatorio['id_view']

            #Adiciona a última sessão na leitura de sessões
            if self.callback:
                self.callback()

            #Cria o relatório da aula
            self.id_relatorio = self.banco.criar_relatorio_aula(self.dados_relatorio)

            #Se tiver sessão
            if len(self.dados_relatorio['Sessões']) > 0:

                #Cria o relatório de sessões no banco (com base na lista de dados_relatorio)
                self.banco.criar_relatorio_sessoes(self.id_relatorio,self.dados_relatorio)
                self.retorno_sessoes_relatorio = self.banco.get_relatorio_sessoes(self.id_relatorio)

        #Se sair de qualquer outra tela
        nova_tela = app.root.get_screen(self.destino)
        nova_tela.ident_view = self.ident_view
        nova_tela.id_relatorio = self.id_relatorio
        nova_tela.tela_anterior = tela_atual

        super().on_press()