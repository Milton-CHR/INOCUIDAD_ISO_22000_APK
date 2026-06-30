from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder

from datetime import datetime
from kivy.clock import Clock

import os


kv_path = os.path.join(
    os.path.dirname(__file__),
    "form_section.kv"
)

Builder.load_file(kv_path)


class FormSection(BoxLayout):


    data = {

        "FICCT": {

            "236": [
                "Kiosco 1"
            ]
        },


        "FP": {

            "212": [
                "Kiosco 1"
            ]
        },


        "FCET": {

            "224-225": [
                "Kiosco 1"
            ],

            "222": [
                "Kiosco 1"
            ],

            "252": [
                "Kiosco 1"
            ],

            "260-261": [
                "Kiosco 1"
            ],

            "242": [
                "Kiosco 1",
                "Kiosco 2"
            ],

            "232": [
                "Kiosco 1",
                "Kiosco 2"
            ]
        }
    }


    # =========================
    # INIT
    # =========================

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        Clock.schedule_once(
            self.set_current_date
        )


    # =========================
    # FECHA AUTOMATICA
    # =========================

    def set_current_date(self, *args):

        current_date = datetime.now().strftime(
            "%d/%m/%Y"
        )

        self.ids.fecha_input.text = current_date


    # =========================
    # MODULOS
    # =========================

    def update_modules(self, facultad):

        if facultad == "Seleccionar":
            return


        modulos = list(
            self.data[facultad].keys()
        )

        self.ids.modulo_spinner.values = modulos

        self.ids.modulo_spinner.text = "Seleccionar"

        self.ids.kiosco_spinner.values = []

        self.ids.kiosco_spinner.text = "Seleccionar"


    # =========================
    # KIOSCOS
    # =========================

    def update_kioscos(self, modulo):

        facultad = (
            self.ids.facultad_spinner.text
        )

        if (
            facultad == "Seleccionar"
            or
            modulo == "Seleccionar"
        ):
            return


        kioscos = (
            self.data[facultad][modulo]
        )

        self.ids.kiosco_spinner.values = kioscos

        self.ids.kiosco_spinner.text = "Seleccionar"


    # =========================
    # GET DATA
    # =========================

    def get_data(self):

        return {

            "fecha":
                self.ids.fecha_input.text,

            "facultad":
                self.ids.facultad_spinner.text,

            "modulo":
                self.ids.modulo_spinner.text,

            "kiosco":
                self.ids.kiosco_spinner.text
        }