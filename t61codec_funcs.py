"""مولّد تلقائياً — مكتبة t61codec لـ APL.

مكتبة t61codec للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية t61codec، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

T61CODEC_FUNCS = {
    "ت_61_كوديك_تدفق_ريدير": "t61codec.StreamReader",
    "ت_61_كوديك_تدفق_ريدير_اقرأ": "t61codec.StreamReader.read",
    "ت_61_كوديك_تدفق_ريدير_ديكود": "t61codec.StreamReader.decode",
    "ت_61_كوديك_تدفق_وريتير": "t61codec.StreamWriter",
    "ت_61_كوديك_جيتريجينتري": "t61codec.getregentry",
    "ت_61_كوديك_ريجيستير": "t61codec.register",
    "ت_61_كوديك_سيرتش_فونكتيون": "t61codec.search_function",
    "ت_61_كوديك_كوديك": "t61codec.Codec",
    "ت_61_كوديك_كوديك_ديكود": "t61codec.Codec.decode",
    "ت_61_كوديك_كوديك_ينكود": "t61codec.Codec.encode",
    "ت_61_كوديك_ينكريمينتال_ديكودير": "t61codec.IncrementalDecoder",
    "ت_61_كوديك_ينكريمينتال_ينكودير": "t61codec.IncrementalEncoder",
    "ت_61_كوديك_ينكريمينتال_ينكودير_ينكود": "t61codec.IncrementalEncoder.encode",
}

T61CODEC_CONSTS = {
    "ت_61_كوديك_TYPE_تشيكينج": "t61codec.TYPE_CHECKING",
}

IMPORT_MODULES = ['t61codec']
IMPORT_CHECK = r"(?<![\w.])(?:t61codec)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

T61CODEC_HELP = [
    "# t61codec - مكتبة t61codec للغة APL",
]

_T61CODEC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _t61codec_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in T61CODEC_CONSTS:
        return T61CODEC_CONSTS[word]
    if word in T61CODEC_FUNCS:
        return T61CODEC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def T61CODEC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _T61CODEC_TOKEN.sub(_t61codec_replace, text)
