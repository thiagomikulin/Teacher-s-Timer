
from kivy.app import App
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

from app.interface.botao.imagebutton import ImageButton

class DeleteRelatorio(ImageButton):
    def __init__(self, banco, relatorio_id,**kwargs):
        super().__init__(**kwargs)
        self.source = 'app/resources/trash.png'
        self.banco = banco
        self.relatorio_id = relatorio_id

    def on_press(self):
        self.popup_excluir = Popup(title='Excluir?', size_hint=(0.7, 0.7))
        popup_content = BoxLayout(orientation='vertical')
        mensagem = Label(text=f'Deseja realmente excluir o relatório {self.relatorio_id}?')
        caixabotoes = BoxLayout(orientation='horizontal')
        excluir_sim = Button(text='Sim')
        excluir_sim.on_press = self.excluir_relatorio
        excluir_nao = Button(text='Não')
        excluir_nao.bind(on_press=self.popup_excluir.dismiss)
        caixabotoes.add_widget(excluir_sim)
        caixabotoes.add_widget(excluir_nao)
        popup_content.add_widget(mensagem)
        popup_content.add_widget(caixabotoes)
        self.popup_excluir.content=popup_content
        self.popup_excluir.open()

    def excluir_relatorio(self):
        self.popup_excluir.dismiss()
        retorno = Label(text='')
        popup_confirma = Popup(title='', content=retorno, size_hint=(0.7, 0.7))
        try:
            self.banco.delete_relatorio(self.relatorio_id)
        except Exception as e:
            popup_confirma.title = 'Falha na exclusão!'
            retorno.text=f'Não foi possível excluir o relatório. \n Erro: {e}'
        else:
            popup_confirma.title = 'Sucesso na exclusão!'
            retorno.text=f'Exclusão concluída com sucesso!'
            app = App.get_running_app()
            sm = app.root
            tela = sm.get_screen('listarelatorio')
            tela.update_lista()
        finally:
            popup_confirma.open()


        self.banco.delete_relatorio(self.relatorio_id)