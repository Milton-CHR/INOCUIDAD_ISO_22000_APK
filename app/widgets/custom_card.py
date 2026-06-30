from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "custom_card.kv"
)

Builder.load_file(kv_path)


class CustomCard(BoxLayout):
    pass