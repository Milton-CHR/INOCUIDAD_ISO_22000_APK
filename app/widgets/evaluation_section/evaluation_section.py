from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder

import os


kv_path = os.path.join(
    os.path.dirname(__file__),
    "evaluation_section.kv"
)

Builder.load_file(kv_path)


class EvaluationSection(BoxLayout):


    def get_data(self):

        # =========================
        # HIGIENE
        # =========================

        higiene = None

        if self.ids.higiene_ok.state == "down":
            higiene = "cumple"

        elif self.ids.higiene_bad.state == "down":
            higiene = "no cumple"


        # =========================
        # MANIPULACION
        # =========================

        manipulacion = None

        if self.ids.manipulacion_ok.state == "down":
            manipulacion = "cumple"

        elif self.ids.manipulacion_bad.state == "down":
            manipulacion = "no cumple"


        # =========================
        # CONSERVACION
        # =========================

        conservacion = None

        if self.ids.conservacion_ok.state == "down":
            conservacion = "cumple"

        elif self.ids.conservacion_bad.state == "down":
            conservacion = "no cumple"


        return {

            "higiene": higiene,

            "manipulacion": manipulacion,

            "conservacion": conservacion
        }