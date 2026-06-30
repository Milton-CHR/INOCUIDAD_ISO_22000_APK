from kivy.uix.spinner import Spinner
from kivy.lang import Builder
import os

kv_path = os.path.join(
    os.path.dirname(__file__),
    "custom_spinner.kv"
)

Builder.load_file(kv_path)


class CustomSpinner(Spinner):
    pass