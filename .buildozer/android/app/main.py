from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.config import Config
from kivy.core.window import Window
from kivy.utils import platform

#Banco
from app.banco.banco import BdAulas

#Telas
from app.telas.telaprincipal import TelaPrincipal;
from app.telas.listarelatorios import ListaRelatorios
from app.telas.novaaula import NovaAula;
from app.telas.editaraula import EditarAula
from app.telas.iniciaraula import IniciarAula
from app.telas.relatorio import Relatorio

#Se estiver no PC, tamanho da janela fixo
if platform == 'win' or platform == 'linux' or platform == 'macosx':
    dinamico = False
else:
    dinamico = True

#Desabiilita mouse debug
Config.set('input', 'mouse', 'mouse,multitouch_on_demand')


Config.set('graphics','width','360')
Config.set('graphics','height','640')
Config.set('graphics', 'resizable', '0')

#Tela sempre no topo
Window.always_on_top = True


class Aplicativo(App):
    def build(self):
        self.title = "Teacher's timer"

        #Definição do banco de dados
        banco = BdAulas()

        #Config do Screen Manager
        sm = ScreenManager()
        sm.add_widget(TelaPrincipal(name='main', banco=banco))
        sm.add_widget(ListaRelatorios(name='listarelatorio', banco=banco))
        sm.add_widget(NovaAula(name='novaaula', banco=banco))
        sm.add_widget(EditarAula(name='editaula', banco=banco))
        sm.add_widget(IniciarAula(name='startaula', banco=banco))
        sm.add_widget(Relatorio(name='relatorio', banco=banco))
        sm.current = 'main'
        return sm

    def get_layout_mode(*args):
        if Window.width < 1000 or platform in ('android', 'ios'):
            return 'mobile'
        else:
            return 'desktop'
    

app = Aplicativo()
app.run()


#Create
#Read
#Update
#Delete
#Start


