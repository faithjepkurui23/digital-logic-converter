from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.snackbar import Snackbar
from kivymd.uix.menu import MDDropdownMenu

KV = '''
MDScreen:
    md_bg_color: app.theme_cls.bg_normal

    MDBoxLayout:
        orientation: "vertical"
        spacing: "20dp"
        padding: "20dp"

        MDLabel:
            text: "🧮 Digital Logic Calculator"
            halign: "center"
            font_style: "H4"
            bold: True
            theme_text_color: "Custom"
            text_color: app.theme_cls.primary_color

        MDTextField:
            id: num_input
            hint_text: "Enter your number"
            mode: "rectangle"
            line_color_focus: app.theme_cls.primary_color
            color_mode: "custom"
            text_color_focus: 1,1,1,1

        MDLabel:
            text: "Select Base:"
            halign: "center"
            theme_text_color: "Secondary"

        MDDropDownItem:
            id: base_menu
            text: "Choose Base"
            pos_hint: {"center_x": .5}
            on_release: app.menu.open()

        MDRaisedButton:
            text: "Convert"
            md_bg_color: app.theme_cls.accent_color
            pos_hint: {"center_x": .5}
            on_release: app.convert(num_input.text, base_menu.text)

        MDSeparator:

        MDLabel:
            id: result_label
            text: "Results will appear here"
            halign: "center"
            font_style: "Body1"
            theme_text_color: "Custom"
            text_color: 1, 1, 1, 1
'''

class CNSAppMD(MDApp):
    def build(self):
        self.title = "CNS Digital Logic Calculator"
        self.theme_cls.material_style = "M3"
        self.theme_cls.theme_style = "Dark"  # Optional
        self.theme_cls.primary_palette = "Custom"
        self.theme_cls.primary_color = (1, 0.768, 0, 1)      # #FFC400
        self.theme_cls.accent_color = (1, 0.247, 0.498, 1)   # #FF3F7F
        self.theme_cls.bg_normal = (0.27, 0.02, 0.58, 1)     # #450693 background
        self.theme_cls.bg_dark = (0.55, 0, 1, 1)             # #8C00FF accent shade

        screen = Builder.load_string(KV)

        menu_items = [
            {"text": "Binary", "on_release": lambda x="Binary": self.set_item(x)},
            {"text": "Octal", "on_release": lambda x="Octal": self.set_item(x)},
            {"text": "Decimal", "on_release": lambda x="Decimal": self.set_item(x)},
            {"text": "Hexadecimal", "on_release": lambda x="Hexadecimal": self.set_item(x)},
        ]
        self.menu = MDDropdownMenu(
            caller=screen.ids.base_menu,
            items=menu_items,
            width_mult=4,
        )
        self.screen = screen
        return screen

    def set_item(self, text_item):
        self.screen.ids.base_menu.set_item(text_item)
        self.menu.dismiss()

    def convert(self, num, base_choice):
        num = num.strip()
        result_label = self.screen.ids.result_label
        try:
            if base_choice == "Binary":
                decimal_value = int(num, 2)
            elif base_choice == "Octal":
                decimal_value = int(num, 8)
            elif base_choice == "Decimal":
                decimal_value = int(num, 10)
            elif base_choice == "Hexadecimal":
                decimal_value = int(num, 16)
            else:
                Snackbar(text="⚠️ Please select a base!").open()
                return

            results = (
                f"Decimal: {decimal_value}\n"
                f"Binary: {bin(decimal_value)[2:]}\n"
                f"Octal: {oct(decimal_value)[2:]}\n"
                f"Hexadecimal: {hex(decimal_value)[2:].upper()}"
            )
            result_label.text = results

        except ValueError:
            result_label.text = "❌ Invalid number for the selected base!"
            Snackbar(text="Invalid number format!").open()


if __name__ == "__main__":
    CNSAppMD().run()
