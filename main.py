from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

class Zoya(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", **kw)
        top = BoxLayout(size_hint_y=0.1)
        top.add_widget(Button(text="=", size_hint_x=0.15))
        top.add_widget(Label(text="Zoya", font_size=24))
        self.power = Button(text="OFF", size_hint_x=0.2)
        self.power.bind(on_press=self.toggle)
        top.add_widget(self.power)
        self.add_widget(top)
        self.chat = Label(text="Zoya: Namaste Dev, mai taiyaar hu.\n", valign="top", size_hint_y=None)
        self.chat.bind(texture_size=self.chat.setter("size"))
        scroll = ScrollView()
        scroll.add_widget(self.chat)
        self.add_widget(scroll)
        bottom = BoxLayout(size_hint_y=0.12)
        self.msg = TextInput(hint_text="Zoya ko bolo...", multiline=False)
        send = Button(text="Bhejo", size_hint_x=0.25)
        send.bind(on_press=self.send_msg)
        bottom.add_widget(self.msg)
        bottom.add_widget(send)
        self.add_widget(bottom)

    def toggle(self, btn):
        btn.text = "ON" if btn.text == "OFF" else "OFF"
        self.chat.text += f"\nZoya ka control {btn.text} ho gaya.\n"

    def send_msg(self, btn):
        text = self.msg.text.strip()
        if text:
            self.chat.text += f"\nDev: {text}\nZoya: Samajh gayi, abhi mai seekh rahi hu.\n"
            self.msg.text = ""

class ZoyaApp(App):
    def build(self):
        return Zoya()

if __name__ == "__main__":
    ZoyaApp().run()
