from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder

import os


kv_path = os.path.join(
    os.path.dirname(__file__),
    "observation_section.kv"
)

Builder.load_file(kv_path)


class ObservationSection(BoxLayout):

    def get_data(self):

        return {

            "observacion":
                self.ids.observacion_input.text
        }