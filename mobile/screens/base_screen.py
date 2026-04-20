from kivy.clock import Clock
from kivy.uix.screenmanager import Screen
from kivy.graphics import Color, Rectangle, Ellipse

class BaseScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        with self.canvas.before:
            Color(1, 1, 1, 1)
            self._bg_rect = Rectangle(pos=self.pos, size=self.size)

            Color(0.72, 0.93, 1, 1)
            self._top_curve = Ellipse(
                pos=(self.x - self.width * 0.18, self.y + self.height * 0.58),
                size=(self.width * 1.35, self.height * 0.62),
            )

            Color(0.85, 0.96, 1, 0.45)
            self._top_glow = Ellipse(
                pos=(self.x - self.width * 0.35, self.y + self.height * 0.68),
                size=(self.width * 1.7, self.height * 0.55),
            )

            Color(0.05, 0.55, 0.28, 1)
            self._bottom_curve = Ellipse(
                pos=(self.x - self.width * 0.15, self.y - self.height * 0.24),
                size=(self.width * 1.3, self.height * 0.48),
            )

        self.bind(pos=self._update_background, size=self._update_background)
        Clock.schedule_once(self._update_background, 0)

    def _update_background(self, *args):
        self._bg_rect.pos = self.pos
        self._bg_rect.size = self.size

        self._top_curve.pos = (self.x - self.width * 0.18, self.y + self.height * 0.58)
        self._top_curve.size = (self.width * 1.35, self.height * 0.62)

        self._top_glow.pos = (self.x - self.width * 0.35, self.y + self.height * 0.68)
        self._top_glow.size = (self.width * 1.7, self.height * 0.55)

        self._bottom_curve.pos = (self.x - self.width * 0.15, self.y - self.height * 0.24)
        self._bottom_curve.size = (self.width * 1.3, self.height * 0.48)
