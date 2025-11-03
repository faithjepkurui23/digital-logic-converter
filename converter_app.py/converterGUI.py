# converter_app.py
# -------------------------------------------
# A simple Digital Logic Converter using Kivy
# -------------------------------------------

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner  # For choosing base
from kivy.uix.button import Button

class ConverterLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=20, spacing=10, **kwargs)

        # Title
        self.add_widget(Label(text="Digital Logic Calculator", font_size=24, bold=True))

        # Base selector
        self.base_selector = Spinner(
            text="Select Base",
            values=("Binary", "Octal", "Decimal", "Hexadecimal"),
            size_hint=(1, None),
            height=44
        )
        self.add_widget(self.base_selector)

        # Input field
        self.input_num = TextInput(
            hint_text="Enter your number here",
            multiline=False,
            size_hint=(1, None),
            height=44
        )
        self.add_widget(self.input_num)

        # Convert button
        self.convert_btn = Button(text="Convert", size_hint=(1, None), height=44)
        self.convert_btn.bind(on_press=self.convert_number)
        self.add_widget(self.convert_btn)

        # Result labels
        self.result_label = Label(text="Results will appear here...", font_size=18)
        self.add_widget(self.result_label)

    def convert_number(self, instance):
        num = self.input_num.text.strip()
        base_choice = self.base_selector.text
        try:
            # Convert input based on base
            if base_choice == "Binary":
                decimal_value = int(num, 2)
            elif base_choice == "Octal":
                decimal_value = int(num, 8)
            elif base_choice == "Decimal":
                decimal_value = int(num, 10)
            elif base_choice == "Hexadecimal":
                decimal_value = int(num, 16)
            else:
                self.result_label.text = "⚠️ Please select a base!"
                return

            # Display conversion results
            result_text = (
                f"Decimal: {decimal_value}\n"
                f"Binary: {bin(decimal_value)[2:]}\n"
                f"Octal: {oct(decimal_value)[2:]}\n"
                f"Hexadecimal: {hex(decimal_value)[2:].upper()}"
            )
            self.result_label.text = result_text

        except ValueError:
            self.result_label.text = "❌ Invalid number for the selected base!"

class ConverterApp(App):
    def build(self):
        return ConverterLayout()

# Run the app
if __name__ == "__main__":
    ConverterApp().run()
