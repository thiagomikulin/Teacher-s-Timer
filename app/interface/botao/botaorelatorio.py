from kivy.app import App

from app.interface.botao.srcbutton import SrcButton

class BotaoRelatorio(SrcButton):
    def __init__(self, banco, dados_aula, dados_relatorio, tempo_usado=None, callback=None, **kwargs):
        super().__init__(**kwargs)
        self.banco = banco
        self.dados_aula = dados_aula
        self.tempo_total_usado = tempo_usado
        self.dados_relatorio = dados_relatorio
        self.callback = callback

    def on_press(self):

        app = App.get_running_app()
        tela_atual = app.root.current
        #Se estiver saindo da tela de aula (cria um relatório)
        if tela_atual == 'startaula':
            #Adiciona a última sessão na leitura de sessões
            if self.callback:
                if not self.dados_relatorio and len(self.dados_relatorio) < 2:
                    self.callback(self.dados_aula)
                else:
                    self.callback()

            #Cria o relatório da aula
            id_aula_bd = self.banco.criar_relatorio_aula(self.dados_aula, self.tempo_total_usado)

            if self.dados_relatorio and len(self.dados_relatorio) > 1:
                self.banco.get_sessao_x(id_aula_bd)

                #Cria o relatório de sessões no banco (com base na lista de dados_relatorio)
                self.banco.criar_relatorio_sessoes(id_aula_bd,self.dados_relatorio)
                self.dados_relatorio = self.banco.get_relatorio_sessoes(id_aula_bd)

        #Se sair de qualquer outra tela
        nova_tela = app.root.get_screen(self.destino)
        print(self.dados_aula)
        nova_tela.dados_aula = self.dados_aula
        if self.dados_relatorio and len(self.dados_relatorio) > 1:
            nova_tela.dados_relatorio = self.dados_relatorio

        super().on_press()