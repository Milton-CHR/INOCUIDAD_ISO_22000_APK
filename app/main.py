from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

# =========================
# DATABASE
# =========================

from models.models import init_db


# =========================
# BASE WIDGETS
# =========================

from widgets.custom_card import CustomCard
from widgets.primary_button import PrimaryButton
from widgets.custom_input import CustomInput
from widgets.custom_spinner import CustomSpinner
from widgets.section_container.section_container import SectionContainer
from widgets.status_button.status_button import StatusButton


# =========================
# UI SECTIONS
# =========================

from widgets.toolbar.custom_toolbar import CustomToolbar
from widgets.banner.info_banner import InfoBanner

from widgets.form_section.form_section import FormSection
from widgets.evaluation_section.evaluation_section import EvaluationSection
from widgets.observation_section.observation_section import ObservationSection
from widgets.buttons_section.buttons_section import ButtonsSection


# =========================
# SCREENS
# =========================

from views.home.home_screen import HomeScreen


class InocuidadApp(App):

    def build(self):

        # =========================
        # INICIALIZAR SQLITE
        # =========================

        init_db()

        # =========================
        # SCREEN MANAGER
        # =========================

        sm = ScreenManager()

        sm.add_widget(
            HomeScreen(name="home")
        )

        return sm


if __name__ == "__main__":

    InocuidadApp().run()