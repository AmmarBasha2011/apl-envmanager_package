"""مولّد تلقائياً — مكتبة envmanager_package لـ APL.

مكتبة envmanager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية envmanager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENVMANAGER_PACKAGE_FUNCS = {
    "ينفماناجير_كور_ينف_ماناجير": "envmanager.core.EnvManager",
    "ينفماناجير_كور_ينف_ماناجير_أضف": "envmanager.core.EnvManager.add",
    "ينفماناجير_كور_ينف_ماناجير_احذف": "envmanager.core.EnvManager.remove",
    "ينفماناجير_كور_ينف_ماناجير_جينيرات_فروم_تيمبلات": "envmanager.core.EnvManager.generate_from_template",
    "ينفماناجير_كور_ينف_ماناجير_حمّل": "envmanager.core.EnvManager.load",
    "ينفماناجير_كور_ينف_ماناجير_ساف": "envmanager.core.EnvManager.save",
    "ينفماناجير_كور_ينف_ماناجير_فاليدات": "envmanager.core.EnvManager.validate",
}

ENVMANAGER_PACKAGE_CONSTS = {
}

IMPORT_MODULES = ['envmanager', 'envmanager.core']
IMPORT_CHECK = r"(?<![\w.])(?:envmanager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENVMANAGER_PACKAGE_HELP = [
    "# envmanager_package - مكتبة envmanager للغة APL",
]

_ENVMANAGER_PACKAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _envmanager_package_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENVMANAGER_PACKAGE_CONSTS:
        return ENVMANAGER_PACKAGE_CONSTS[word]
    if word in ENVMANAGER_PACKAGE_FUNCS:
        return ENVMANAGER_PACKAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENVMANAGER_PACKAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENVMANAGER_PACKAGE_TOKEN.sub(_envmanager_package_replace, text)
