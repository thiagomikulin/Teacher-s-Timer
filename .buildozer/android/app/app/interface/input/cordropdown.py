from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.clock import Clock

from kivy.properties import StringProperty

#Funções
from app.exec.func import hex_to_rgba


#CorDropDown (exibição das cores disponíveis)
class CorDropDown(BoxLayout):
    
    #Para adicionar como propriedade a ser alterada (e vinculada a bind!!!!)
    cor_selecionada = StringProperty()

    def __init__(self, **kwargs):

        self.cores = ['#FF3D3D','#FF8126','#EBC631','#82F246','#3CE6C6','#3C69E6','#963CE6','#F774F5']

        self.cor_selecionada = self.cores[0]

        super().__init__(**kwargs)

        self.botao = Button(background_normal='')
        self.grid = GridLayout(cols=8)

        self.add_widget(self.botao)
        self.add_widget(self.grid)
        Clock.schedule_once(self.setup_layout)

        self.criar_botoes()
        self.atualizar_botao(self.cor_selecionada)

    def setup_layout(self, *args):
        if self.orientation == 'horizontal':
            self.botao.size_hint = (1, 1)

            self.grid.size_hint = (0, 1)
            self.grid.opacity = 0
            self.grid.disabled = True

            self.botao.bind(on_press=self.toggle_hor)
        else:
            self.botao.size_hint = (1, None)
            self.botao.height = self.height

            self.grid.size_hint = (1, None)
            self.grid.height = 0
            self.grid.opacity = 0
            self.grid.disabled = True

            self.botao.bind(on_press=self.toggle_ver)

    def criar_botoes(self):
        for cor in self.cores:
            opcao_cor = Button(background_color=hex_to_rgba(cor), background_normal='')
            opcao_cor.bind(on_press=lambda inst, c=cor:self.selecionar_cor(c))
            self.grid.add_widget(opcao_cor)
    
    def toggle_hor(self, *args):
        if self.grid.size_hint_x == 0:
            self.botao.size_hint = (0.33, None)  # None para altura fixa
            self.botao.height = self.height
            self.grid.size_hint = (0.67, None)  # None para altura fixa
            self.grid.height = self.height
            self.grid.opacity = 1
            self.grid.disabled = False
        else:
            self.botao.size_hint = (1, None)
            self.botao.height = self.height
            self.grid.size_hint = (0, None)
            self.grid.height = 0
            self.grid.opacity = 0
            self.grid.disabled = True
        
    def toggle_ver(self, *args):
        if self.grid.height == 0:
            self.botao.height = self.height/2
            self.grid.height = self.height/2
            self.grid.opacity = 1
            self.grid.disabled = False
        else:
            self.botao.height = self.height
            self.grid.height = 0
            self.grid.opacity = 0
            self.grid.disabled = True

    def reset_layout(self, *args):
        if self.orientation == 'horizontal':
            #botão colapsado
            self.botao.size_hint = (1,1)

            self.grid.size_hint = (0,0)
            self.grid.opacity = 0
        else:
            #botão colapsado
            self.botao.size_hint = (1,1)

            self.grid.size_hint = (0,0)
            self.grid.opacity = 0

    def selecionar_cor(self, cor):
        self.cor_selecionada = cor
        self.atualizar_botao(self.cor_selecionada)

        if self.orientation == 'horizontal':
            self.toggle_hor()
        else:
            self.toggle_ver()

    def atualizar_botao(self, cor):
        self.cor_selecionada = cor
        self.botao.background_color = hex_to_rgba(self.cor_selecionada)