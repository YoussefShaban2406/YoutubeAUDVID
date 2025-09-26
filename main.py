from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.filemanager import MDFileManager
from kivymd.toast import toast
from kivy.core.window import Window
import pytube


class Main(MDApp):
	def build(self):
		Window.size = (Window.width,Window.height)
		kv = Builder.load_file("Design.kv")
		self.theme_cls.theme_style = "Dark"
		self.theme_cls.primary_palette = "Red"
		return kv

	def VidDown(self):
		try:
			yt = pytube.YouTube(self.root.ids.Link.text)
			self.root.ids.thumbnail.color = 1,1,1,1
			self.root.ids.thumbnail.source = yt.thumbnail_url
			if self.root.ids.low.color == [.21176470535294, .098039627451, 1, 1]:
				print("low")
				yt.streams.first().download()
			elif self.root.ids.mid.color == [.21176470535294, .098039627451, 1, 1]:
				print("mid")
				yt.streams.filter(progressive = True, file_extension = "mp4").get_lowest_resolution().download()
			elif self.root.ids.high.color == [.21176470535294, .098039627451, 1, 1]:
				print("high")
				yt.streams.filter(progressive = True, file_extension = "mp4").get_highest_resolution().download()
			elif self.root.ids.audio.color == [.21176470535294, .098039627451, 1, 1]:
				print("audio")
				downloaded_file = yt.streams.filter(only_audio = True, subtype='webm', abr='160kbps').first().download()
		except:
			print("Error")
	def reset(self):
		self.root.ids.low.color = [255/255,0/255,40/255,1]
		self.root.ids.mid.color = [255/255,0/255,40/255,1]
		self.root.ids.high.color = [255/255,0/255,40/255,1]
		self.root.ids.audio.color = [255/255,0/255,40/255,1]


Main().run()