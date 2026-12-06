"""مولّد تلقائياً — مكتبة flask_seasurf لـ APL.

مكتبة flask_seasurf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_seasurf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_SEASURF_FUNCS = {
    "فلاسك_سيسورف_سي_سورف": "flask_seasurf.SeaSurf",
    "فلاسك_سيسورف_سي_سورف_تضمين": "flask_seasurf.SeaSurf.include",
    "فلاسك_سيسورف_سي_سورف_جينيرات_جديد_توكين": "flask_seasurf.SeaSurf.generate_new_token",
    "فلاسك_سيسورف_سي_سورف_ديسابل_كوكي": "flask_seasurf.SeaSurf.disable_cookie",
    "فلاسك_سيسورف_سي_سورف_سكيب_فاليداتيون": "flask_seasurf.SeaSurf.skip_validation",
    "فلاسك_سيسورف_سي_سورف_ضبط_كوكي": "flask_seasurf.SeaSurf.set_cookie",
    "فلاسك_سيسورف_سي_سورف_فاليدات": "flask_seasurf.SeaSurf.validate",
    "فلاسك_سيسورف_سي_سورف_يكسيمبت": "flask_seasurf.SeaSurf.exempt",
    "فلاسك_سيسورف_سي_سورف_يكسيمبت_ورلس": "flask_seasurf.SeaSurf.exempt_urls",
    "فلاسك_سيسورف_سي_سورف_ينيت_اب": "flask_seasurf.SeaSurf.init_app",
}

FLASK_SEASURF_CONSTS = {
    "فلاسك_سيسورف_ريسون_BAD_TOKEN": "flask_seasurf.REASON_BAD_TOKEN",
    "فلاسك_سيسورف_ريسون_BAD_ريفيرير": "flask_seasurf.REASON_BAD_REFERER",
    "فلاسك_سيسورف_ريسون_NO_CSRF_TOKEN": "flask_seasurf.REASON_NO_CSRF_TOKEN",
    "فلاسك_سيسورف_ريسون_NO_ريفيرير": "flask_seasurf.REASON_NO_REFERER",
    "فلاسك_سيسورف_ريسون_NO_ريكويست": "flask_seasurf.REASON_NO_REQUEST",
}

IMPORT_MODULES = ['flask_seasurf']
IMPORT_CHECK = r"(?<![\w.])(?:flask_seasurf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_SEASURF_HELP = [
    "# flask_seasurf - مكتبة flask_seasurf للغة APL",
]

_FLASK_SEASURF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_seasurf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_SEASURF_CONSTS:
        return FLASK_SEASURF_CONSTS[word]
    if word in FLASK_SEASURF_FUNCS:
        return FLASK_SEASURF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_SEASURF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_SEASURF_TOKEN.sub(_flask_seasurf_replace, text)
