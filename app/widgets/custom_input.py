from kivy.uix.textinput import TextInput
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "custom_input.kv"
)

Builder.load_file(kv_path)


class CustomInput(TextInput):
    pass