"""مولّد تلقائياً — مكتبة python_codicefiscale لـ APL.

مكتبة codicefiscale للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codicefiscale، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_CODICEFISCALE_FUNCS = {
    "كوديسيفيسكال_بيانات_جلب_بيانات": "codicefiscale.data.get_data",
    "كوديسيفيسكال_بيانات_جلب_بيانات_باسيدير": "codicefiscale.data.get_data_basedir",
    "كوديسيفيسكال_بيانات_جلب_كاونتريس_بيانات": "codicefiscale.data.get_countries_data",
    "كوديسيفيسكال_بيانات_جلب_مونيسيباليتيس_بيانات": "codicefiscale.data.get_municipalities_data",
    "كوديسيفيسكال_بيانات_جلب_ناميس_بيانات": "codicefiscale.data.get_names_data",
    "كوديسيفيسكال_بيانات_جلب_ينديكسيد_بيانات": "codicefiscale.data.get_indexed_data",
    "كوديسيفيسكال_كلي_شغّل": "codicefiscale.cli.run",
    "كوديسيفيسكال_كلي_شغّل_ويث_ارجس": "codicefiscale.cli.run_with_args",
    "كوديسيفيسكال_كوديسيفيسكال_ديكود": "codicefiscale.codicefiscale.decode",
    "كوديسيفيسكال_كوديسيفيسكال_ديكود_راو": "codicefiscale.codicefiscale.decode_raw",
    "كوديسيفيسكال_كوديسيفيسكال_ديكود_فيرستنام": "codicefiscale.codicefiscale.decode_firstname",
    "كوديسيفيسكال_كوديسيفيسكال_هل_فاليد": "codicefiscale.codicefiscale.is_valid",
    "كوديسيفيسكال_كوديسيفيسكال_هل_وموكود": "codicefiscale.codicefiscale.is_omocode",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود": "codicefiscale.codicefiscale.encode",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود_بيرثبلاك": "codicefiscale.codicefiscale.encode_birthplace",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود_بيرثدات": "codicefiscale.codicefiscale.encode_birthdate",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود_سين": "codicefiscale.codicefiscale.encode_cin",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود_فيرستنام": "codicefiscale.codicefiscale.encode_firstname",
    "كوديسيفيسكال_كوديسيفيسكال_ينكود_لاستنام": "codicefiscale.codicefiscale.encode_lastname",
}

PYTHON_CODICEFISCALE_CONSTS = {
}

IMPORT_MODULES = ['codicefiscale', 'codicefiscale.cli', 'codicefiscale.codicefiscale', 'codicefiscale.data']
IMPORT_CHECK = r"(?<![\w.])(?:codicefiscale)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_CODICEFISCALE_HELP = [
    "# python_codicefiscale - مكتبة codicefiscale للغة APL",
]

_PYTHON_CODICEFISCALE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_codicefiscale_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_CODICEFISCALE_CONSTS:
        return PYTHON_CODICEFISCALE_CONSTS[word]
    if word in PYTHON_CODICEFISCALE_FUNCS:
        return PYTHON_CODICEFISCALE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_CODICEFISCALE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_CODICEFISCALE_TOKEN.sub(_python_codicefiscale_replace, text)
