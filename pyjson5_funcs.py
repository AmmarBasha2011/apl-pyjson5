"""مولّد تلقائياً — مكتبة pyjson5 لـ APL.

مكتبة pyjson5 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyjson5، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYJSON5_FUNCS = {
    "بيجسون_5_بيجسون_5_جسون_5_EOF": "pyjson5.pyjson5.Json5EOF",
    "بيجسون_5_بيجسون_5_جسون_5_استثناء": "pyjson5.pyjson5.Json5Exception",
    "بيجسون_5_بيجسون_5_جسون_5_ديكودير_استثناء": "pyjson5.pyjson5.Json5DecoderException",
    "بيجسون_5_بيجسون_5_جسون_5_نيستينج_تو_ديب": "pyjson5.pyjson5.Json5NestingTooDeep",
    "بيجسون_5_بيجسون_5_جسون_5_ونسترينجيفيابل_نوع": "pyjson5.pyjson5.Json5UnstringifiableType",
    "بيجسون_5_بيجسون_5_جسون_5_يكسترا_بيانات": "pyjson5.pyjson5.Json5ExtraData",
    "بيجسون_5_بيجسون_5_جسون_5_يليجال_تشاراكتير": "pyjson5.pyjson5.Json5IllegalCharacter",
    "بيجسون_5_بيجسون_5_جسون_5_يليجال_نوع": "pyjson5.pyjson5.Json5IllegalType",
    "بيجسون_5_بيجسون_5_جسون_5_ينكودير_استثناء": "pyjson5.pyjson5.Json5EncoderException",
    "بيجسون_5_بيجسون_5_خيارات": "pyjson5.pyjson5.Options",
    "بيجسون_5_بيجسون_5_خيارات_حدّث": "pyjson5.pyjson5.Options.update",
}

PYJSON5_CONSTS = {
    "بيجسون_5_بيجسون_5_افتراضي_MAX_نيستينج_LEVEL": "pyjson5.pyjson5.DEFAULT_MAX_NESTING_LEVEL",
}

IMPORT_MODULES = ['pyjson5', 'pyjson5.pyjson5']
IMPORT_CHECK = r"(?<![\w.])(?:pyjson5)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYJSON5_HELP = [
    "# pyjson5 - مكتبة pyjson5 للغة APL",
]

_PYJSON5_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyjson5_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYJSON5_CONSTS:
        return PYJSON5_CONSTS[word]
    if word in PYJSON5_FUNCS:
        return PYJSON5_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYJSON5_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYJSON5_TOKEN.sub(_pyjson5_replace, text)
