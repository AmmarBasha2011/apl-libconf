"""مولّد تلقائياً — مكتبة libconf لـ APL.

مكتبة libconf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية libconf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LIBCONF_FUNCS = {
    "ليبكونف_إعداد_بارس_خطأ": "libconf.ConfigParseError",
    "ليبكونف_إعداد_سيرياليز_خطأ": "libconf.ConfigSerializeError",
    "ليبكونف_اتر_قاموس": "libconf.AttrDict",
    "ليبكونف_بارسير": "libconf.Parser",
    "ليبكونف_بارسير_اري": "libconf.Parser.array",
    "ليبكونف_بارسير_بارس": "libconf.Parser.parse",
    "ليبكونف_بارسير_بولين": "libconf.Parser.boolean",
    "ليبكونف_بارسير_جمّع": "libconf.Parser.group",
    "ليبكونف_بارسير_سكالار_قيمة": "libconf.Parser.scalar_value",
    "ليبكونف_بارسير_سكالار_قيمة_قائمة_ور_يمبتي": "libconf.Parser.scalar_value_list_or_empty",
    "ليبكونف_بارسير_سيتينج": "libconf.Parser.setting",
    "ليبكونف_بارسير_سيتينج_قائمة_ور_يمبتي": "libconf.Parser.setting_list_or_empty",
    "ليبكونف_بارسير_عشري": "libconf.Parser.float",
    "ليبكونف_بارسير_قائمة": "libconf.Parser.list",
    "ليبكونف_بارسير_قيمة": "libconf.Parser.value",
    "ليبكونف_بارسير_قيمة_قائمة_ور_يمبتي": "libconf.Parser.value_list_or_empty",
    "ليبكونف_بارسير_كونفيجوراتيون": "libconf.Parser.configuration",
    "ليبكونف_بارسير_نص": "libconf.Parser.string",
    "ليبكونف_بارسير_هيكس": "libconf.Parser.hex",
    "ليبكونف_بارسير_هيكس_64": "libconf.Parser.hex64",
    "ليبكونف_بارسير_ينتيجير": "libconf.Parser.integer",
    "ليبكونف_بارسير_ينتيجير_64": "libconf.Parser.integer64",
    "ليبكونف_توكين": "libconf.Token",
    "ليبكونف_توكين_تدفق": "libconf.TokenStream",
    "ليبكونف_توكين_تدفق_اطّلع": "libconf.TokenStream.peek",
    "ليبكونف_توكين_تدفق_اكسيبت": "libconf.TokenStream.accept",
    "ليبكونف_توكين_تدفق_خطأ": "libconf.TokenStream.error",
    "ليبكونف_توكين_تدفق_فروم_ملف": "libconf.TokenStream.from_file",
    "ليبكونف_توكين_تدفق_فينيشيد": "libconf.TokenStream.finished",
    "ليبكونف_توكين_تدفق_يكسبيكت": "libconf.TokenStream.expect",
    "ليبكونف_توكينيزير": "libconf.Tokenizer",
    "ليبكونف_توكينيزير_توكينيز": "libconf.Tokenizer.tokenize",
    "ليبكونف_جلب_اري_قيمة_دتيب": "libconf.get_array_value_dtype",
    "ليبكونف_جلب_فرّغ_نوع": "libconf.get_dump_type",
    "ليبكونف_حمّل": "libconf.load",
    "ليبكونف_دومبس": "libconf.dumps",
    "ليبكونف_ديكود_يسكابيس": "libconf.decode_escapes",
    "ليبكونف_صحيح_توكين": "libconf.IntToken",
    "ليبكونف_فرّغ": "libconf.dump",
    "ليبكونف_فرّغ_صحيح": "libconf.dump_int",
    "ليبكونف_فرّغ_قاموس": "libconf.dump_dict",
    "ليبكونف_فرّغ_قيمة": "libconf.dump_value",
    "ليبكونف_فرّغ_كوليكتيون": "libconf.dump_collection",
    "ليبكونف_فرّغ_نص": "libconf.dump_string",
    "ليبكونف_فلت_توكين": "libconf.FltToken",
    "ليبكونف_كومبيل_ريجيكسيس": "libconf.compile_regexes",
    "ليبكونف_لودس": "libconf.loads",
    "ليبكونف_ليبكونف_اري": "libconf.LibconfArray",
    "ليبكونف_ليبكونف_صحيح_64": "libconf.LibconfInt64",
    "ليبكونف_ليبكونف_قائمة": "libconf.LibconfList",
    "ليبكونف_منطقي_توكين": "libconf.BoolToken",
    "ليبكونف_مين": "libconf.main",
    "ليبكونف_نص_توكين": "libconf.StrToken",
    "ليبكونف_هل_لونج_صحيح": "libconf.is_long_int",
    "ليبكونف_يستر": "libconf.isstr",
    "ليبكونف_يسينت": "libconf.isint",
}

LIBCONF_CONSTS = {
    "ليبكونف_SMALL_INT_MAX": "libconf.SMALL_INT_MAX",
    "ليبكونف_SMALL_INT_MIN": "libconf.SMALL_INT_MIN",
}

IMPORT_MODULES = ['libconf']
IMPORT_CHECK = r"(?<![\w.])(?:libconf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LIBCONF_HELP = [
    "# libconf - مكتبة libconf للغة APL",
]

_LIBCONF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _libconf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LIBCONF_CONSTS:
        return LIBCONF_CONSTS[word]
    if word in LIBCONF_FUNCS:
        return LIBCONF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LIBCONF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LIBCONF_TOKEN.sub(_libconf_replace, text)
