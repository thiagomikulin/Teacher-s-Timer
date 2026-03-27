#Kivy
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label


#Deletesessao (para exclusão de seções dentro de aulas)
class DeleteSessao(Button):
                    #Id secao = index na lista push
    def __init__(self, caixasecoes, id_secao, **kwargs):
        self.id_secao = id_secao
        self.caixasecoes = caixasecoes
        super().__init__(**kwargs)

    def on_press(self):
        self.popup_excluir = Popup(title='Excluir?', size_hint=(0.7, 0.7))
        popup_content = BoxLayout(orientation='vertical')
        mensagem = Label(text=f'Deseja realmente excluir a seção {self.id_secao + 1}?')
        caixabotoes = BoxLayout(orientation='horizontal')
        excluir_sim = Button(text='Sim')
        excluir_sim.on_press = self.excluir_secao
        excluir_nao = Button(text='Não')
        excluir_nao.bind(on_press=self.popup_excluir.dismiss)
        caixabotoes.add_widget(excluir_sim)
        caixabotoes.add_widget(excluir_nao)
        popup_content.add_widget(mensagem)
        popup_content.add_widget(caixabotoes)
        self.popup_excluir.content=popup_content
        self.popup_excluir.open()

    def excluir_secao(self):
        self.popup_excluir.dismiss()
        retorno = Label(text='')
        popup_confirma = Popup(title='', content=retorno, size_hint=(0.7, 0.7))
        try:
            self.caixasecoes.sessoes_push.pop(self.id_secao)
        except Exception as e:
            popup_confirma.title = 'Falha na exclusão'
            retorno.text=f'Não foi possível excluir a aula \n Erro: {e}'
        else:
            popup_confirma.title = 'Sucesso na exclusão'
            retorno.text=f'Exclusão concluída com sucesso'
            self.caixasecoes.criar_layout()
        finally:
            popup_confirma.open()
