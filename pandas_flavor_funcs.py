"""مولّد تلقائياً — مكتبة pandas_flavor لـ APL.

مكتبة pandas_flavor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandas_flavor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PANDAS_FLAVOR_FUNCS = {
    "بانداس_فلافور_ريجيستير_ريجيستير_داتافرام_جراوبي_اكسيسور": "pandas_flavor.register.register_dataframe_groupby_accessor",
    "بانداس_فلافور_ريجيستير_ريجيستير_داتافرام_جراوبي_ميثود": "pandas_flavor.register.register_dataframe_groupby_method",
    "بانداس_فلافور_ريجيستير_ريجيستير_داتافرام_ميثود": "pandas_flavor.register.register_dataframe_method",
    "بانداس_فلافور_ريجيستير_ريجيستير_سيريس_جراوبي_اكسيسور": "pandas_flavor.register.register_series_groupby_accessor",
    "بانداس_فلافور_ريجيستير_ريجيستير_سيريس_جراوبي_ميثود": "pandas_flavor.register.register_series_groupby_method",
    "بانداس_فلافور_ريجيستير_ريجيستير_سيريس_ميثود": "pandas_flavor.register.register_series_method",
    "بانداس_فلافور_ريجيستير_مخزّن_اكسيسور": "pandas_flavor.register.CachedAccessor",
    "بانداس_فلافور_ريجيستير_هاندل_بانداس_يكستينسيون_استدعاء": "pandas_flavor.register.handle_pandas_extension_call",
    "بانداس_فلافور_كساري_ريجيستير_كساري_داتاري_ميثود": "pandas_flavor.xarray.register_xarray_dataarray_method",
    "بانداس_فلافور_كساري_ريجيستير_كساري_داتاسيت_ميثود": "pandas_flavor.xarray.register_xarray_dataset_method",
    "بانداس_فلافور_كساري_ماك_اكسيسور_غلاف": "pandas_flavor.xarray.make_accessor_wrapper",
}

PANDAS_FLAVOR_CONSTS = {
}

IMPORT_MODULES = ['pandas_flavor', 'pandas_flavor.register', 'pandas_flavor.xarray']
IMPORT_CHECK = r"(?<![\w.])(?:pandas_flavor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PANDAS_FLAVOR_HELP = [
    "# pandas_flavor - مكتبة pandas_flavor للغة APL",
]

_PANDAS_FLAVOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pandas_flavor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PANDAS_FLAVOR_CONSTS:
        return PANDAS_FLAVOR_CONSTS[word]
    if word in PANDAS_FLAVOR_FUNCS:
        return PANDAS_FLAVOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PANDAS_FLAVOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PANDAS_FLAVOR_TOKEN.sub(_pandas_flavor_replace, text)
