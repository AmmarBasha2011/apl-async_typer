"""مولّد تلقائياً — مكتبة async_typer لـ APL.

مكتبة async_typer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية async_typer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASYNC_TYPER_FUNCS = {
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير": "async_typer.async_typer.AsyncTyper",
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير_أضف_يفينت_هاندلير": "async_typer.async_typer.AsyncTyper.add_event_handler",
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير_اسينك_رد_نداء": "async_typer.async_typer.AsyncTyper.async_callback",
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير_اسينك_كوماند": "async_typer.async_typer.AsyncTyper.async_command",
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير_رد_نداء": "async_typer.async_typer.AsyncTyper.callback",
    "اسينك_تيبير_اسينك_تيبير_اسينك_تيبير_كوماند": "async_typer.async_typer.AsyncTyper.command",
}

ASYNC_TYPER_CONSTS = {
}

IMPORT_MODULES = ['async_typer', 'async_typer.async_typer']
IMPORT_CHECK = r"(?<![\w.])(?:async_typer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASYNC_TYPER_HELP = [
    "# async_typer - مكتبة async_typer للغة APL",
]

_ASYNC_TYPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _async_typer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASYNC_TYPER_CONSTS:
        return ASYNC_TYPER_CONSTS[word]
    if word in ASYNC_TYPER_FUNCS:
        return ASYNC_TYPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASYNC_TYPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASYNC_TYPER_TOKEN.sub(_async_typer_replace, text)
