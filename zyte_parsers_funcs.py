"""مولّد تلقائياً — مكتبة zyte_parsers لـ APL.

مكتبة zyte_parsers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zyte_parsers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZYTE_PARSERS_FUNCS = {
    "زيت_بارسيرس_ابي_ينبوت_إلى_سيليكتور": "zyte_parsers.api.input_to_selector",
    "زيت_بارسيرس_ابي_ينبوت_إلى_يليمينت": "zyte_parsers.api.input_to_element",
    "زيت_بارسيرس_اجريجات_راتينج_اجريجات_راتينج": "zyte_parsers.aggregate_rating.AggregateRating",
    "زيت_بارسيرس_اجريجات_راتينج_يكستراكت_راتينج": "zyte_parsers.aggregate_rating.extract_rating",
    "زيت_بارسيرس_براند_يكستراكت_براند_اسم": "zyte_parsers.brand.extract_brand_name",
    "زيت_بارسيرس_براند_يكستراكت_يماج_نص": "zyte_parsers.brand.extract_image_text",
    "زيت_بارسيرس_بريدكرومبس_بريدكرومب": "zyte_parsers.breadcrumbs.Breadcrumb",
    "زيت_بارسيرس_بريدكرومبس_يكستراكت_بريدكرومبس": "zyte_parsers.breadcrumbs.extract_breadcrumbs",
    "زيت_بارسيرس_بريك_يكستراكت_بريك": "zyte_parsers.price.extract_price",
    "زيت_بارسيرس_جتين_جتين": "zyte_parsers.gtin.Gtin",
    "زيت_بارسيرس_جتين_جتين_كلاسيفيكاتيون": "zyte_parsers.gtin.gtin_classification",
    "زيت_بارسيرس_جتين_يكستراكت_جتين": "zyte_parsers.gtin.extract_gtin",
    "زيت_بارسيرس_جتين_يكستراكت_جتين_يد": "zyte_parsers.gtin.extract_gtin_id",
    "زيت_بارسيرس_ريفيو_نورماليز_إلى_صحيح": "zyte_parsers.review.normalize_to_int",
    "زيت_بارسيرس_ريفيو_يكستراكت_ريفيو_عدد": "zyte_parsers.review.extract_review_count",
    "زيت_بارسيرس_ريفيو_يكستراكت_ريفيو_عدد_فروم_نص": "zyte_parsers.review.extract_review_count_from_text",
    "زيت_بارسيرس_ستار_راتينج_يكستراكت_راتينج_ستارس": "zyte_parsers.star_rating.extract_rating_stars",
    "زيت_بارسيرس_وتيلس_أول_ساتيسفينج": "zyte_parsers.utils.first_satisfying",
    "زيت_بارسيرس_وتيلس_خذ": "zyte_parsers.utils.take",
    "زيت_بارسيرس_وتيلس_ستريب_ورلجوين": "zyte_parsers.utils.strip_urljoin",
    "زيت_بارسيرس_وتيلس_هل_جس_ورل": "zyte_parsers.utils.is_js_url",
    "زيت_بارسيرس_وتيلس_يتيروالك_ليميتيد": "zyte_parsers.utils.iterwalk_limited",
    "زيت_بارسيرس_وتيلس_يكستراكت_لينك": "zyte_parsers.utils.extract_link",
    "زيت_بارسيرس_وتيلس_يكستراكت_نص": "zyte_parsers.utils.extract_text",
}

ZYTE_PARSERS_CONSTS = {
    "زيت_بارسيرس_براند_TYPE_تشيكينج": "zyte_parsers.brand.TYPE_CHECKING",
    "زيت_بارسيرس_بريدكرومبس_SEP_REG_STR": "zyte_parsers.breadcrumbs.SEP_REG_STR",
    "زيت_بارسيرس_بريك_TYPE_تشيكينج": "zyte_parsers.price.TYPE_CHECKING",
    "زيت_بارسيرس_ستار_راتينج_BEST_راتينج": "zyte_parsers.star_rating.BEST_RATING",
    "زيت_بارسيرس_ستار_راتينج_N_CHILD_STARS": "zyte_parsers.star_rating.N_CHILD_STARS",
    "زيت_بارسيرس_وتيلس_TYPE_تشيكينج": "zyte_parsers.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['zyte_parsers', 'zyte_parsers.aggregate_rating', 'zyte_parsers.api', 'zyte_parsers.brand', 'zyte_parsers.breadcrumbs', 'zyte_parsers.gtin', 'zyte_parsers.price', 'zyte_parsers.review', 'zyte_parsers.star_rating', 'zyte_parsers.utils']
IMPORT_CHECK = r"(?<![\w.])(?:zyte_parsers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZYTE_PARSERS_HELP = [
    "# zyte_parsers - مكتبة zyte_parsers للغة APL",
]

_ZYTE_PARSERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zyte_parsers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZYTE_PARSERS_CONSTS:
        return ZYTE_PARSERS_CONSTS[word]
    if word in ZYTE_PARSERS_FUNCS:
        return ZYTE_PARSERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZYTE_PARSERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZYTE_PARSERS_TOKEN.sub(_zyte_parsers_replace, text)
