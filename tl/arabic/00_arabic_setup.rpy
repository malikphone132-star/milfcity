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
    gui.textbox_height = 260
    gui.name_xpos = 140
    gui.name_ypos = 12
    gui.dialogue_xpos = 140
    gui.dialogue_ypos = 68
    gui.dialogue_width = 1640

    # Lighter semi-transparent textbox (~40% black) with soft text outlines
    # so characters stay clearly visible while text stays sharp on bright scenes.
    style.window.background = Solid("#00000066")
    style.say_dialogue.outlines = [(2, "#000000aa", 0, 0)]
    style.say_label.outlines = [(2, "#000000aa", 0, 0)]
    style.quick_button_text.outlines = [(1, "#000000cc", 0, 0)]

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
    style.window.background = Image("gui/textbox.png", xalign=0.5, yalign=1.0)
    style.say_dialogue.outlines = []
    style.say_label.outlines = []
    style.quick_button_text.outlines = []
