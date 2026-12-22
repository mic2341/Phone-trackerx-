from kivy.app import App
from kivy.core.window import Window
from kivy.lang import Builder
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout

import phonenumbers
from phonenumbers import carrier, geocoder, timezone

KV = r"""
<Root>:
    orientation: "vertical"
    padding: "18dp"
    spacing: "12dp"

    Label:
        text: "PhoneTrackerX"
        font_size: "26sp"
        bold: True
        size_hint_y: None
        height: "48dp"

    Label:
        text: "Check public numbering information"
        font_size: "14sp"
        size_hint_y: None
        height: "28dp"

    TextInput:
        id: phone_input
        hint_text: "International number, e.g. +61412345678"
        multiline: False
        input_filter: None
        size_hint_y: None
        height: "52dp"
        font_size: "16sp"
        on_text_validate: root.lookup_number(self.text)

    Button:
        text: "Check number"
        size_hint_y: None
        height: "50dp"
        on_release: root.lookup_number(phone_input.text)

    ScrollView:
        do_scroll_x: False
        Label:
            text: root.result_text
            text_size: self.width, None
            size_hint_y: None
            height: self.texture_size[1] + dp(24)
            valign: "top"
            halign: "left"
            font_size: "15sp"

    Label:
        text: "This app does not locate or track a device or person."
        font_size: "12sp"
        size_hint_y: None
        height: "34dp"
"""


class Root(BoxLayout):
    result_text = StringProperty(
        "Enter a phone number in international format, including + and country code."
    )

    def lookup_number(self, raw_number):
        number = (raw_number or "").strip()
        if not number:
            self.result_text = "Please enter a phone number."
            return

        try:
            parsed = phonenumbers.parse(number, None)
            if not phonenumbers.is_possible_number(parsed):
                self.result_text = "This number does not appear to be a possible phone number."
                return

            valid = phonenumbers.is_valid_number(parsed)
            region = geocoder.description_for_number(parsed, "en") or "Unavailable"
            provider = carrier.name_for_number(parsed, "en") or "Unavailable"
            zones = timezone.time_zones_for_number(parsed)
            formatted = phonenumbers.format_number(
                parsed, phonenumbers.PhoneNumberFormat.INTERNATIONAL
            )

            self.result_text = (
                f"Formatted number: {formatted}\n\n"
                f"Valid number: {'Yes' if valid else 'Not confirmed'}\n\n"
                f"Region: {region}\n\n"
                f"Carrier: {provider}\n\n"
                f"Time zone(s): {', '.join(zones) if zones else 'Unavailable'}\n\n"
                "Note: Number metadata can be incomplete or outdated. "
                "It does not reveal a person's live location."
            )
        except phonenumbers.NumberParseException as exc:
            self.result_text = f"Could not read that number: {exc}"


class PhoneTrackerXApp(App):
    def build(self):
        Window.softinput_mode = "pan"
        Builder.load_string(KV)
        return Root()


if __name__ == "__main__":
    PhoneTrackerXApp().run()
