from kivy.uix.label import Label

from app.interface.canva.borderbehavior import BorderBehavior

#Labels das aulas (parecendo tabela)
class TextoAulas(Label, BorderBehavior):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        #Define cor da borda
        self.init_border(color=(1,1,1,1), width=1)

        self.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))