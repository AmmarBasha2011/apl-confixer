"""مولّد تلقائياً — مكتبة confixer لـ APL.

مكتبة confixer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية confixer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONFIXER_FUNCS = {
    "كونفيكسير_اكسيسور_دوت_إعداد": "confixer.accessor.DotConfig",
    "كونفيكسير_ستشيما_إعداد_ادابتير": "confixer.schema.ConfigAdapter",
    "كونفيكسير_ستشيما_فاليدات_ويث_ستشيما": "confixer.schema.validate_with_schema",
    "كونفيكسير_كلي_شو": "confixer.cli.show",
    "كونفيكسير_كلي_فاليدات": "confixer.cli.validate",
    "كونفيكسير_كلي_ينيت": "confixer.cli.init",
    "كونفيكسير_لودير_لودير": "confixer.loader.Loader",
    "كونفيكسير_لودير_لودير_حمّل": "confixer.loader.Loader.load",
    "كونفيكسير_ميرج_ديب_ميرج": "confixer.merge.deep_merge",
}

CONFIXER_CONSTS = {
}

IMPORT_MODULES = ['confixer', 'confixer.accessor', 'confixer.cli', 'confixer.loader', 'confixer.merge', 'confixer.schema']
IMPORT_CHECK = r"(?<![\w.])(?:confixer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONFIXER_HELP = [
    "# confixer - مكتبة confixer للغة APL",
]

_CONFIXER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _confixer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONFIXER_CONSTS:
        return CONFIXER_CONSTS[word]
    if word in CONFIXER_FUNCS:
        return CONFIXER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONFIXER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONFIXER_TOKEN.sub(_confixer_replace, text)
