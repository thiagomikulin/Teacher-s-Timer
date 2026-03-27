#Kivy
from kivy.uix.label import Label

#Interface
from app.interface.caixa.layoutcolor import LayoutColor

#Funções
from app.exec.func import hex_to_rgba

class ProximaSessao(LayoutColor):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        self.nome = Label(font_size='18sp')
        self.add_widget(self.nome)

        self._touch_start_x = None
        self._move_detected = False
    
    def preencher(self, sessao):
        if sessao:
            self.nome.text = sessao['nome']
            self.set_bgcolor(hex_to_rgba(sessao['cor']))
        else:
            self.nome.text = ''

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self._touch_start_x = touch.x
            self._move_detected = False
            return True
        return super().on_touch_down(touch)
    
    def on_touch_move(self, touch):
        if self._touch_start_x is not None:
            if abs(touch.x - self._touch_start_x) > 10:
                self._move_detected = True
            return True
        return super().on_touch_move(touch)

    def on_touch_up(self, touch):
        if self._touch_start_x is not None:
            dx = touch.x - self._touch_start_x

            # 👉 SWIPE
            if self._move_detected and dx < -50:
                if hasattr(self, 'on_swipe'):
                    self.on_swipe()

            # 👉 CLICK
            elif not self._move_detected:
                if hasattr(self, 'on_click'):
                    self.on_click()

            self._touch_start_x = None
            return True

        return super().on_touch_up(touch)
