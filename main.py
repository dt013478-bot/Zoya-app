from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.clock import Clock
import threading, urllib.request, urllib.parse

Window.softinput_mode = "below_target"
Window.clearcolor = (0, 0, 0, 1)

def offline_jawab(m):
    m = m.lower()
    if "namste" in m or "namaste" in m or "hello" in m:
        return "Namaste Dev, kaise ho tum?"
    if "kesi ho" in m or "kaisi ho" in m or "kaise ho" in m:
        return "Mai bilkul theek hu Dev, tum batao?"
    if "tumhara naam" in m:
        return "Mera naam Zoya hai, tumne banaya hai mujhe."
    return "Dev, internet band lag raha hai. Internet chalu karo, fir har sawal ka jawab dungi."

def internet_jawab(msg):
    prompt = ("Tum Zoya ho, Dev ki dost. Hamesha asaan Hindi me, "
              "chhota aur sahi jawab do. Sawal: " + msg)
    url = "https://text.pollinations.ai/" + urllib.parse.quote(prompt)
    req = urllib.request.Request(url, headers={"User-Agent": "ZoyaApp"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8").strip()

class Zoya(BoxLayout):
    def __init__(self, **kw):
        super().__init__(orientation="vertical", **kw)
        top = BoxLayout(size_hint_y=None, height=60)
        top.add_widget(Button(text="=", size_hint_x=0.15))
        top.add_widget(Label(text="Zoya", font_size=24))
        self.power = Button(text="OFF", size_hint_x=0.2)
        self.power.bind(on_press=self.toggle)
        top.add_widget(self.power)
        self.add_widget(top)

        self.chat = Label(text="Zoya: Namaste Dev, mai taiyaar hu.\n",
                          size_hint_y=None, valign="top", halign="left",
                          font_size=20, padding=(15, 15))
        self.chat.bind(texture_size=self.chat.setter("size"))
        self.chat.bind(width=lambda s, w: setattr(s, "text_size", (w, None)))
        self.scroll = ScrollView()
        self.scroll.add_widget(self.chat)
        self.add_widget(self.scroll)

        bottom = BoxLayout(size_hint_y=None, height=70)
        self.msg = TextInput(hint_text="Zoya ko bolo...", multiline=False, font_size=20)
        self.msg.bind(on_text_validate=self.send)
        bottom.add_widget(self.msg)
        send = Button(text="Bhejo", size_hint_x=0.25, font_size=20)
        send.bind(on_press=self.send)
        bottom.add_widget(send)
        self.add_widget(bottom)

    def toggle(self, btn):
        btn.text = "ON" if btn.text == "OFF" else "OFF"
        self.chat.text += f"\nZoya ka control {btn.text} ho gaya.\n"

    def dikhao(self, text):
        def kaam(dt):
            self.chat.text += text
            self.scroll.scroll_y = 0
        Clock.schedule_once(kaam)

    def send(self, *args):
        text = self.msg.text.strip()
        if not text:
            return
        self.msg.text = ""
        self.chat.text += f"\nDev: {text}\nZoya: soch rahi hu...\n"
        self.scroll.scroll_y = 0
        def kaam():
            try:
                jawab = internet_jawab(text)
                if not jawab:
                    jawab = offline_jawab(text)
            except Exception:
                jawab = offline_jawab(text)
            self.dikhao(f"Zoya: {jawab}\n")
        threading.Thread(target=kaam, daemon=True).start()

class ZoyaApp(App):
    def build(self):
        return Zoya()

if __name__ == "__main__":
    ZoyaApp().run()
