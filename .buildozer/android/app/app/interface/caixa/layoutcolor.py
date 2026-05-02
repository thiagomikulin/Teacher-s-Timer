from kivy.uix.boxlayout import BoxLayout

from app.interface.canva.borderbehavior import BorderBehavior

class LayoutColor(BoxLayout, BorderBehavior):

    def __init__(self, **kwargs):
        self.bgcolor = kwargs.pop('bgcolor', (1,0,0,1))
        color = kwargs.pop('color', (0,0,0,0))
        width = kwargs.pop('width', 2)
        super().__init__(**kwargs)
        self.init_border(color=color,bgcolor=self.bgcolor, width=width)