from kivy.uix.togglebutton import ToggleButton
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "status_button.kv"
)

Builder.load_file(kv_path)


class StatusButton(ToggleButton):
    pass