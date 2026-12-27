# Arabic Localization Bootloader for Milfy City
# Developed by V7dt1 / axxx503

init -999 python:
    # Force Arabic as the initial active language
    if not getattr(persistent, "milfy_arabic_v2_set", False):
        persistent.milfy_arabic_v2_set = True
        _preferences.language = "arabic"

init 100 python:
    # Add quick language toggle overlay to menus
    if "arabic_language_toggle" not in config.overlay_screens:
        config.overlay_screens.append("arabic_language_toggle")

screen arabic_language_toggle():
    zorder 200
    if renpy.get_screen("main_menu") or renpy.get_screen("preferences") or renpy.get_screen("navigation"):
        frame:
            xalign 0.98
            yalign 0.02
            background "#000000cc"
            padding (14, 8)
            if _preferences.language == "arabic":
                textbutton "English (إنجليزي)":
                    action Language(None)
                    text_size 20
                    text_color "#ffffff"
                    text_hover_color "#ffcc00"
            else:
                textbutton "العربية (Arabic)":
                    action Language("arabic")
                    text_size 20
                    text_color "#00ff00"
                    text_hover_color "#ffffff"

translate arabic python:
    gui.text_font = "fonts/Tajawal-Medium.ttf"
    gui.name_text_font = "fonts/Tajawal-Bold.ttf"
    gui.interface_text_font = "fonts/Tajawal-Medium.ttf"
    gui.button_text_font = "fonts/Tajawal-Medium.ttf"
    gui.choice_button_text_font = "fonts/Tajawal-Medium.ttf"
    config.rtl = True

translate None python:
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = "DejaVuSans.ttf"
    gui.choice_button_text_font = "DejaVuSans.ttf"
    config.rtl = False
