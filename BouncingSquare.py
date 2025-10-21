from kivy.app import App
from kivy.uix.widget import Widget
from kivy.graphics import Rectangle, Color
from kivy.clock import Clock
from kivy.core.window import Window


class BouncingSquare(Widget):
	def __init__(self, **kwargs):
		super().__init__(**kwargs)
		
		self.size_square = 100
		self.pos_x = 100
		self.pos_y = 100
		
		self.vx = 5
		self.vy = 3
		
		with self.canvas:
			Color(0.2, 0.6, 1, 1)
			self.square = Rectangle(pos=(self.pos_x, self.pos_y), size=(self.size_square, self.size_square))
			
		Clock.schedule_interval(self.update, 1/60)
	
	def update(self, dt):
		self.pos_x += self.vx
		self.pos_y += self.vy
		
		if self.pos_x <= 0 or self.pos_x + self.size_square >= Window.width:
			self.vx *= -1
		if self.pos_y <= 0 or self.pos_y + self.size_square >= Window.height:
			self.vy *= -1
			
		self.square.pos = (self.pos_x, self.pos_y)
			

class BouncingApp(App):
	def build(self):
		return BouncingSquare()
		
		
if __name__=='__main__':
	BouncingApp().run()