init -100 python:
    # Set default language if not explicitly chosen by user
    if _preferences.language is None:
        _preferences.language = "arabic"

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
