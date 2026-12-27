# Arabic translation hook for the Quest Log strings shown in game_gui.rpy.
# Kept as a standalone file so existing scripts, saves, and tl files stay untouched.

init 999 python:
    _milfy_quest_log_prev_replace_text = config.replace_text

    _milfy_quest_log_ar_map = {
        "Celia": "سيليا",
        "Linda": "ليندا",
        "Time:": "الوقت:",
        "Location:": "الموقع:",
        "Morning": "الصباح",
        "Afternoon": "بعد الظهر",
        "Morning/Afternoon": "الصباح/بعد الظهر",
        "College": "الكلية",
        "Home": "المنزل",
        "Home - Main Bedroom": "المنزل - غرفة النوم الرئيسية",
        "Go to the College": "اذهب إلى الكلية",
        "Go to the Livingroom": "اذهب إلى غرفة المعيشة",
        "Ask Bob for some money": "اطلب من بوب بعض المال",
    }

    def _milfy_quest_log_replace_text(text):
        if _milfy_quest_log_prev_replace_text is not None:
            text = _milfy_quest_log_prev_replace_text(text)

        if not text:
            return text

        if getattr(_preferences, "language", None) == "arabic":
            core = text.strip()
            if core in _milfy_quest_log_ar_map:
                start = text.find(core)
                end = start + len(core)
                return text[:start] + _milfy_quest_log_ar_map[core] + text[end:]

        return text

    config.replace_text = _milfy_quest_log_replace_text
