from kivy.uix.screenmanager import Screen
from kivy.lang import Builder
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from controllers.report_controller import ReportController

import os


kv_path = os.path.join(
    os.path.dirname(__file__),
    "home_screen.kv"
)

Builder.load_file(kv_path)


class HomeScreen(Screen):

    def show_popup(self, message):

        popup = Popup(

            title="Sistema",

            content=Label(
                text=message
            ),

            size_hint=(0.75, 0.3),

            auto_dismiss=True
        )

        popup.open()

    def save_report(self):

        form_data = (
            self.ids.form_section.get_data()
        )

        evaluation_data = (
            self.ids.evaluation_section.get_data()
        )

        observation_data = (
            self.ids.observation_section.get_data()
        )


        # =========================
        # VALIDACION FORMULARIO
        # =========================

        required_fields = [

            form_data["fecha"],
            form_data["facultad"],
            form_data["modulo"],
            form_data["kiosco"]
        ]


        if (
            "" in required_fields
            or
            "Seleccionar" in required_fields
        ):

            self.show_popup(
                "Complete todos los campos obligatorios"
            )

            return


        # =========================
        # VALIDACION CRITERIOS
        # =========================

        if evaluation_data["higiene"] is None:

            self.show_popup(
                "Seleccione estado de higiene"
            )

            return


        if evaluation_data["manipulacion"] is None:

            self.show_popup(
                "Seleccione estado de manipulación"
            )

            return


        if evaluation_data["conservacion"] is None:

            self.show_popup(
                "Seleccione estado de conservación"
            )

            return


        # =========================
        # UNIR DATOS
        # =========================

        report_data = {}

        report_data.update(form_data)

        report_data.update(evaluation_data)

        report_data.update(observation_data)


        # =========================
        # ENVIAR A SUPABASE
        # =========================



        success = ReportController.save_report(
            report_data
        )


        # =========================
        # RESULTADO
        # =========================

        if success:

            self.show_popup(
                "Reporte enviado correctamente"
            )

            self.clear_form()

        else:

            self.show_popup(
                "Error enviando reporte"
            )

    def clear_form(self):

        # =========================
        # FORMULARIO
        # =========================

        form = self.ids.form_section.ids

        self.ids.form_section.set_current_date()

        form.facultad_spinner.text = "Seleccionar"

        form.modulo_spinner.text = "Seleccionar"

        form.kiosco_spinner.text = "Seleccionar"


        # =========================
        # OBSERVACIONES
        # =========================

        observation = (
            self.ids.observation_section.ids
        )

        observation.observacion_input.text = ""


        # =========================
        # EVALUACION
        # =========================

        evaluation = (
            self.ids.evaluation_section.ids
        )

        evaluation.higiene_ok.state = "normal"
        evaluation.higiene_bad.state = "normal"

        evaluation.manipulacion_ok.state = "normal"
        evaluation.manipulacion_bad.state = "normal"

        evaluation.conservacion_ok.state = "normal"
        evaluation.conservacion_bad.state = "normal"