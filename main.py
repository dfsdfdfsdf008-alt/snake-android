from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.clock import Clock
from kivy.core.window import Window
import random

CELL = 20

class SnakeGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.snake = [[10,10],[9,10],[8,10]]
        self.direction = (1,0)
        self.food = [15,15]

        Clock.schedule_interval(self.update, 0.1)

    def on_touch_move(self, touch):
        dx = touch.dx
        dy = touch.dy

        if abs(dx) > abs(dy):
            self.direction = (1,0) if dx > 0 else (-1,0)
        else:
            self.direction = (0,1) if dy > 0 else (0,-1)

    def update(self, dt):
        head = [self.snake[0][0] + self.direction[0],
                self.snake[0][1] + self.direction[1]]

        self.snake.insert(0, head)

        if head == self.food:
            self.food = [random.randint(0,20), random.randint(0,20)]
        else:
            self.snake.pop()

        self.canvas.clear()
        with self.canvas:
            Color(0,1,0)
            for s in self.snake:
                Rectangle(pos=(s[0]*CELL, s[1]*CELL), size=(CELL,CELL))

            Color(1,0,0)
            Rectangle(pos=(self.food[0]*CELL, self.food[1]*CELL),
                      size=(CELL,CELL))

class SnakeApp(App):
    def build(self):
        Window.size = (400, 700)
        return SnakeGame()

SnakeApp().run()
