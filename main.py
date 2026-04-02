from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from kivy.config import Config
from kivy.core.window import Window
from kivy.utils import platform

if platform == 'win' or platform == 'linux' or platform == 'macosx':
    Window.size = (750, 800)

#Banco
from app.banco.banco import BdAulas

#Telas
from app.telas.telaprincipal import TelaPrincipal;
from app.telas.listarelatorios import ListaRelatorios
from app.telas.novaaula import NovaAula;
from app.telas.editaraula import EditarAula
from app.telas.iniciaraula import IniciarAula
from app.telas.relatorio import Relatorio

#Desabiilita mouse debug
Config.set('input', 'mouse', 'mouse,multitouch_on_demand')

Window.minimum_width = 750
Window.minimum_height = 300

Config.set('graphics', 'resizable', '0')

Window.always_on_top = True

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
    

app = Aplicativo()
app.run()


#Create
#Read
#Update
#Delete
#Start


