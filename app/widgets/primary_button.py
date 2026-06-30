from kivy.uix.button import Button
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "primary_button.kv"
)

Builder.load_file(kv_path)


class PrimaryButton(Button):
    pass