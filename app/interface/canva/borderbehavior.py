from kivy.graphics import Color
from kivy.graphics import Rectangle
from kivy.graphics import Line

#Borda dos itens
class BorderBehavior:
    def init_border(self, color=(1, 1, 1, 1), bgcolor=(0,0,0,0), width=2, **kwargs):
        with self.canvas.before:

            #Fundo
            self._rect_color = Color(*bgcolor)
            self._rect = Rectangle(size=self.size, pos=self.pos)
            
            #Bordas
            self._border_color = Color(*color)
            self._border = Line(rectangle=(*self.pos, *self.size), width=width)

        self.bind(pos=self._update_rect, size=self._update_rect)

    def _update_rect(self, *args):

        #atualiza fundo
        self._rect.pos = self.pos
        self._rect.size = self.size

        #atualiza borda
        self._border.rectangle = (*self.pos, *self.size)

    def set_bgcolor(self, cor):
        self._rect_color.rgba = cor

    def set_border_color(self, cor):
        self._border_color.rgba = cor