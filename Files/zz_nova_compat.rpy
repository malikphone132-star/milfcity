# Compatibility for the original Milfy City 1.0b data.
init 990 python:
    import operator as _nova_operator
    import re as _nova_re
    _nova_original_sort = sorted
    def _nova_order(items, *args, **kwargs):
        key = kwargs.get("key")
        if type(key) is _nova_operator.attrgetter and key.__reduce__()[1] == ("number",):
            seq = list(items)
            vals = [key(x) for x in seq]
            if any(isinstance(v, int) for v in vals) and any(isinstance(v, str) for v in vals) and all(isinstance(v, (int, str)) for v in vals):
                def _natural(item):
                    value = str(key(item)).strip()
                    matched = _nova_re.match(r"^([0-9]{1,12})(.*)$", value)
                    if matched:
                        return (0, int(matched.group(1)), matched.group(2))
                    return (1, 0, value)
                kwargs["key"] = _natural
            items = seq
        return _nova_original_sort(items, *args, **kwargs)
    import sys as _nova_sys
    if _nova_sys.version_info[0] >= 3:
        sorted = _nova_order

init 991 python hide:
    import renpy.loader
    aliases = {
        'images/lir2/ass//turn her/1.jpg': 'images/LiR2/Ass/TURN HER/1.jpg',
        'images/lir2/ass//turn her/2.jpg': 'images/LiR2/Ass/TURN HER/2.jpg',
        'images/a_home//inside/kitchen/m/scenes/fridge/1.jpg': 'images/a_home/Inside/Kitchen/M/scenes/Fridge/1.jpg',
        'images/a_home//inside/kitchen/m/scenes/fridge/2.jpg': 'images/a_home/Inside/Kitchen/M/scenes/Fridge/2.jpg',
        'images/a_home//inside/kitchen/m/scenes/fridge/3.jpg': 'images/a_home/Inside/Kitchen/M/scenes/Fridge/3.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/1.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/1.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/2.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/2.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/3.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/3.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/4.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/4.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/5.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/5.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/6.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/6.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/7.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/7.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/8.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/8.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/9.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/9.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/10.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/10.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/11.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/11.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/12.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/12.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/13.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/13.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/14.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/14.jpg',
        'images/home/caroline_room/morning/scenes/cr4_ms1//blowjob/15.jpg': 'images/home/caroline_room/morning/scenes/CR4_MS1/Blowjob/15.jpg',
    }
    renpy.loader.lower_map.update(aliases)
