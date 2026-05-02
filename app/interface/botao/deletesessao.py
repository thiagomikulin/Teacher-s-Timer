#Kivy
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label


#Deletesessao (para exclusão de seções dentro de aulas)
class DeleteSessao(Button):
    #Id secao = index na lista push
    def __init__(self, caixa_sessoes, id_sessao, **kwargs):
        self.id_sessao = id_sessao
        self.caixa_sessoes = caixa_sessoes
        super().__init__(**kwargs)

    def on_press(self):
        self.popup_excluir = Popup(title='Excluir?', size_hint=(0.7, 0.7))
        popup_content = BoxLayout(orientation='vertical')
        mensagem = Label(text=f'Deseja realmente excluir a sessão {self.id_sessao + 1}?')
        caixabotoes = BoxLayout(orientation='horizontal')
        excluir_sim = Button(text='Sim')
        excluir_sim.on_press = self.excluir_sessao
        excluir_nao = Button(text='Não')
        excluir_nao.bind(on_press=self.popup_excluir.dismiss)
        caixabotoes.add_widget(excluir_sim)
        caixabotoes.add_widget(excluir_nao)
        popup_content.add_widget(mensagem)
        popup_content.add_widget(caixabotoes)
        self.popup_excluir.content=popup_content
        self.popup_excluir.open()

    def excluir_sessao(self):
        self.popup_excluir.dismiss()
        retorno = Label(text='')
        popup_confirma = Popup(title='', content=retorno, size_hint=(0.7, 0.7))
        try:
            self.caixa_sessoes.lista.pop(self.id_sessao)
            print(self.caixa_sessoes.dict_soma_tempo_sessoes)
            try:
                if self.caixa_sessoes.dict_soma_tempo_sessoes[str(self.id_sessao)]:
                    self.caixa_sessoes.soma_tempo_sessoes -= self.caixa_sessoes.dict_soma_tempo_sessoes[str(self.id_sessao)]
                    self.caixa_sessoes.dict_soma_tempo_sessoes.pop(str(self.id_sessao))
            except:
                pass
            

        except Exception as e:
            popup_confirma.title = 'Falha na exclusão!'
            retorno.text=f'Não foi possível excluir a sessão. \n Erro: {e}'
        else:
            popup_confirma.title = 'Sucesso na exclusão!'
            retorno.text=f'Exclusão concluída com sucesso!'
            if type(self.caixa_sessoes).__name__ == 'TabelaScroll':
                self.caixa_sessoes.update_lista(self.caixa_sessoes.lista_desc, self.caixa_sessoes.lista)
            else:
                self.caixa_sessoes.update_lista(self.caixa_sessoes.lista)
        finally:
            popup_confirma.open()
