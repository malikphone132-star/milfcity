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

    # Mobile-friendly sizing & safe layout (1920x1080)
    # Width increased +47% (1116 -> 1640) so long dialogues stay within 3 lines
    # and never overlap the quick menu buttons at the bottom.
    gui.text_size = 34
    gui.name_text_size = 42
    gui.quick_button_text_size = 26
    gui.choice_button_text_size = 34
    gui.choice_button_width = 1600
    gui.textbox_height = 280
    gui.name_xpos = 140
    gui.name_ypos = 14
    gui.dialogue_xpos = 140
    gui.dialogue_ypos = 72
    gui.dialogue_width = 1640

translate None python:
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = "DejaVuSans.ttf"
    gui.choice_button_text_font = "DejaVuSans.ttf"
    config.rtl = False

    # Restore original PC defaults when switching back to English
    gui.text_size = 25
    gui.name_text_size = 34
    gui.quick_button_text_size = 21
    gui.choice_button_text_size = 25
    gui.choice_button_width = 1185
    gui.textbox_height = 170
    gui.name_xpos = 360
    gui.name_ypos = 24
    gui.dialogue_xpos = 402
    gui.dialogue_ypos = 75
    gui.dialogue_width = 1116
