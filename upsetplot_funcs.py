"""مولّد تلقائياً — مكتبة upsetplot لـ APL.

مكتبة upsetplot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية upsetplot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UPSETPLOT_FUNCS = {
    "وبسيتبلوت_بلوتينج_بلوت": "upsetplot.plotting.plot",
    "وبسيتبلوت_بلوتينج_وب_ضبط": "upsetplot.plotting.UpSet",
    "وبسيتبلوت_بلوتينج_وب_ضبط_أضف_ستاكيد_بارس": "upsetplot.plotting.UpSet.add_stacked_bars",
    "وبسيتبلوت_بلوتينج_وب_ضبط_أضف_كاتبلوت": "upsetplot.plotting.UpSet.add_catplot",
    "وبسيتبلوت_بلوتينج_وب_ضبط_بلوت": "upsetplot.plotting.UpSet.plot",
    "وبسيتبلوت_بلوتينج_وب_ضبط_بلوت_توتالس": "upsetplot.plotting.UpSet.plot_totals",
    "وبسيتبلوت_بلوتينج_وب_ضبط_بلوت_شادينج": "upsetplot.plotting.UpSet.plot_shading",
    "وبسيتبلوت_بلوتينج_وب_ضبط_بلوت_ماتريكس": "upsetplot.plotting.UpSet.plot_matrix",
    "وبسيتبلوت_بلوتينج_وب_ضبط_بلوت_ينتيرسيكتيونس": "upsetplot.plotting.UpSet.plot_intersections",
    "وبسيتبلوت_بلوتينج_وب_ضبط_ستيل_سوبسيتس": "upsetplot.plotting.UpSet.style_subsets",
    "وبسيتبلوت_بلوتينج_وب_ضبط_ستيل_كاتيجوريس": "upsetplot.plotting.UpSet.style_categories",
    "وبسيتبلوت_بلوتينج_وب_ضبط_ماك_جريد": "upsetplot.plotting.UpSet.make_grid",
    "وبسيتبلوت_بيانات_جينيرات_بيانات": "upsetplot.data.generate_data",
    "وبسيتبلوت_بيانات_جينيرات_سامبليس": "upsetplot.data.generate_samples",
    "وبسيتبلوت_بيانات_جينيرات_كاونتس": "upsetplot.data.generate_counts",
    "وبسيتبلوت_بيانات_فروم_كونتينتس": "upsetplot.data.from_contents",
    "وبسيتبلوت_بيانات_فروم_ميمبيرشيبس": "upsetplot.data.from_memberships",
    "وبسيتبلوت_بيانات_فروم_ينديكاتورس": "upsetplot.data.from_indicators",
    "وبسيتبلوت_ريفورمات_كويري": "upsetplot.reformat.query",
    "وبسيتبلوت_ريفورمات_كويري_نتيجة": "upsetplot.reformat.QueryResult",
    "وبسيتبلوت_وتيل_إلى_جديد_بوس_فورمات": "upsetplot.util.to_new_pos_format",
    "وبسيتبلوت_وتيل_إلى_جديد_ناميد_فورمات": "upsetplot.util.to_new_named_format",
}

UPSETPLOT_CONSTS = {
    "وبسيتبلوت_بلوتينج_رينديرير_يمبورتيد": "upsetplot.plotting.RENDERER_IMPORTED",
    "وبسيتبلوت_بلوتينج_وب_ضبط_DPI": "upsetplot.plotting.UpSet.DPI",
    "وبسيتبلوت_وتيل_EVEN_كرر_باتيرن": "upsetplot.util.EVEN_REPEAT_PATTERN",
    "وبسيتبلوت_وتيل_ODD_كرر_باتيرن": "upsetplot.util.ODD_REPEAT_PATTERN",
    "وبسيتبلوت_وتيل_سبيسيفير_باتيرن": "upsetplot.util.SPECIFIER_PATTERN",
}

IMPORT_MODULES = ['upsetplot', 'upsetplot.data', 'upsetplot.plotting', 'upsetplot.reformat', 'upsetplot.util']
IMPORT_CHECK = r"(?<![\w.])(?:upsetplot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UPSETPLOT_HELP = [
    "# upsetplot - مكتبة upsetplot للغة APL",
]

_UPSETPLOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _upsetplot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UPSETPLOT_CONSTS:
        return UPSETPLOT_CONSTS[word]
    if word in UPSETPLOT_FUNCS:
        return UPSETPLOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UPSETPLOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UPSETPLOT_TOKEN.sub(_upsetplot_replace, text)
