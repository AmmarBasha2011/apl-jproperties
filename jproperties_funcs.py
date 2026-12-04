"""مولّد تلقائياً — مكتبة jproperties لـ APL.

مكتبة jproperties للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jproperties، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JPROPERTIES_FUNCS = {
    "جبروبيرتيس_بارس_خطأ": "jproperties.ParseError",
    "جبروبيرتيس_بروبيرتي_خطأ": "jproperties.PropertyError",
    "جبروبيرتيس_بروبيرتي_صف": "jproperties.PropertyTuple",
    "جبروبيرتيس_بروبيرتيس": "jproperties.Properties",
    "جبروبيرتيس_بروبيرتيس_امسح": "jproperties.Properties.clear",
    "جبروبيرتيس_بروبيرتيس_جيتميتا": "jproperties.Properties.getmeta",
    "جبروبيرتيس_بروبيرتيس_حمّل": "jproperties.Properties.load",
    "جبروبيرتيس_بروبيرتيس_ريسيت": "jproperties.Properties.reset",
    "جبروبيرتيس_بروبيرتيس_ستور": "jproperties.Properties.store",
    "جبروبيرتيس_بروبيرتيس_سيتميتا": "jproperties.Properties.setmeta",
    "جبروبيرتيس_بروبيرتيس_قائمة": "jproperties.Properties.list",
    "جبروبيرتيس_مين": "jproperties.main",
}

JPROPERTIES_CONSTS = {
}

IMPORT_MODULES = ['jproperties']
IMPORT_CHECK = r"(?<![\w.])(?:jproperties)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JPROPERTIES_HELP = [
    "# jproperties - مكتبة jproperties للغة APL",
]

_JPROPERTIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jproperties_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JPROPERTIES_CONSTS:
        return JPROPERTIES_CONSTS[word]
    if word in JPROPERTIES_FUNCS:
        return JPROPERTIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JPROPERTIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JPROPERTIES_TOKEN.sub(_jproperties_replace, text)
