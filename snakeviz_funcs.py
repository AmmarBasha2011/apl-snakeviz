"""مولّد تلقائياً — مكتبة snakeviz لـ APL.

مكتبة snakeviz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية snakeviz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SNAKEVIZ_FUNCS = {
    "سناكيفيز_إحصاءات_تابل_روس": "snakeviz.stats.table_rows",
    "سناكيفيز_إحصاءات_جسون_إحصاءات": "snakeviz.stats.json_stats",
    "سناكيفيز_كلي_SV_ارجومينت_بارسير": "snakeviz.cli.SVArgumentParser",
    "سناكيفيز_كلي_SV_ارجومينت_بارسير_خطأ": "snakeviz.cli.SVArgumentParser.error",
    "سناكيفيز_كلي_بويلد_بارسير": "snakeviz.cli.build_parser",
    "سناكيفيز_كلي_عشوائي_بورتس": "snakeviz.cli.random_ports",
    "سناكيفيز_كلي_مين": "snakeviz.cli.main",
    "سناكيفيز_مين_فيز_هاندلير": "snakeviz.main.VizHandler",
    "سناكيفيز_مين_فيز_هاندلير_جلب": "snakeviz.main.VizHandler.get",
    "سناكيفيز_يبيماجيك_افتح_سناكيفيز_اند_ديسبلي_ين_نوتيبوك": "snakeviz.ipymagic.open_snakeviz_and_display_in_notebook",
    "سناكيفيز_يبيماجيك_حمّل_يبيثون_يكستينسيون": "snakeviz.ipymagic.load_ipython_extension",
    "سناكيفيز_يبيماجيك_سناكيفيز_ماجيك": "snakeviz.ipymagic.SnakevizMagic",
    "سناكيفيز_يبيماجيك_سناكيفيز_ماجيك_سناكيفيز": "snakeviz.ipymagic.SnakevizMagic.snakeviz",
    "سناكيفيز_يبيماجيك_سناكيفيز_ماجيك_سناكيفيز_إعداد": "snakeviz.ipymagic.SnakevizMagic.snakeviz_config",
}

SNAKEVIZ_CONSTS = {
    "سناكيفيز_فيرسيون": "snakeviz.VERSION",
    "سناكيفيز_كلي_فيرسيون": "snakeviz.cli.VERSION",
    "سناكيفيز_يبيماجيك_افتراضي_HOST": "snakeviz.ipymagic.DEFAULT_HOST",
    "سناكيفيز_يبيماجيك_جوبيتير_HTML_تيمبلات": "snakeviz.ipymagic.JUPYTER_HTML_TEMPLATE",
}

IMPORT_MODULES = ['snakeviz', 'snakeviz.cli', 'snakeviz.ipymagic', 'snakeviz.main', 'snakeviz.stats']
IMPORT_CHECK = r"(?<![\w.])(?:snakeviz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SNAKEVIZ_HELP = [
    "# snakeviz - مكتبة snakeviz للغة APL",
]

_SNAKEVIZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _snakeviz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SNAKEVIZ_CONSTS:
        return SNAKEVIZ_CONSTS[word]
    if word in SNAKEVIZ_FUNCS:
        return SNAKEVIZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SNAKEVIZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SNAKEVIZ_TOKEN.sub(_snakeviz_replace, text)
