from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "buttons_section.kv"
)

Builder.load_file(kv_path)


class ButtonsSection(BoxLayout):
    pass