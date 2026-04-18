from kivy.uix.label import Label

from app.interface.canva.borderbehavior import BorderBehavior

#Labels das aulas (parecendo tabela)
class TextoAulas(Label, BorderBehavior):
    def __init__(self, bordas=(1,1,1,1), wrap=False, **kwargs):
        # Se não for cabeçalho, trunca texto longo em vez de quebrar
        if wrap:
            kwargs.setdefault('shorten', False)
        else:
            kwargs.setdefault('shorten', True)
            kwargs.setdefault('shorten_from', 'right')

        super().__init__(**kwargs)

        #Define cor da borda
        self.init_border(color=bordas, width=1)

        if wrap:
            self.text_size = (self.width, None)
            self.bind(width=lambda inst, val: setattr(inst, 'text_size', (val, None)))