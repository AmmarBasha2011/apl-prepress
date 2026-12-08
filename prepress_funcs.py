"""مولّد تلقائياً — مكتبة prepress لـ APL.

مكتبة prepress للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية prepress، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREPRESS_FUNCS = {
    "بريبريس_كلي_بريفيو": "prepress.cli.preview",
    "بريبريس_كلي_بومب": "prepress.cli.bump",
    "بريبريس_كلي_جلب_دريفيرس": "prepress.cli.get_drivers",
    "بريبريس_كلي_ريليس": "prepress.cli.release",
    "بريبريس_كلي_ستاتوس": "prepress.cli.status",
    "بريبريس_كلي_شغّل_كمد": "prepress.cli.run_cmd",
    "بريبريس_كلي_فيرسيون": "prepress.cli.version",
    "بريبريس_كلي_كونفيرم": "prepress.cli.confirm",
    "بريبريس_كلي_مين": "prepress.cli.main",
    "بريبريس_كلي_نوت": "prepress.cli.note",
    "بريبريس_كلي_ينيت": "prepress.cli.init",
}

PREPRESS_CONSTS = {
}

IMPORT_MODULES = ['prepress', 'prepress.cli']
IMPORT_CHECK = r"(?<![\w.])(?:prepress)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREPRESS_HELP = [
    "# prepress - مكتبة prepress للغة APL",
]

_PREPRESS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _prepress_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREPRESS_CONSTS:
        return PREPRESS_CONSTS[word]
    if word in PREPRESS_FUNCS:
        return PREPRESS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREPRESS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREPRESS_TOKEN.sub(_prepress_replace, text)
