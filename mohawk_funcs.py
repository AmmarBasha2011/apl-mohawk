"""مولّد تلقائياً — مكتبة mohawk لـ APL.

مكتبة mohawk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mohawk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOHAWK_FUNCS = {
    "موهاوك_أساس_ريساورك": "mohawk.base.Resource",
    "موهاوك_أساس_ريساورك_بارس_ورل": "mohawk.base.Resource.parse_url",
    "موهاوك_أساس_ريساورك_جين_كونتينت_هاش": "mohawk.base.Resource.gen_content_hash",
    "موهاوك_أساس_هاوك_اوثوريتي": "mohawk.base.HawkAuthority",
    "موهاوك_أساس_هاوك_يمبتي_قيمة": "mohawk.base.HawkEmptyValue",
    "موهاوك_بيويت_بارس_بيويت": "mohawk.bewit.parse_bewit",
    "موهاوك_بيويت_بيويتوبل": "mohawk.bewit.bewittuple",
    "موهاوك_بيويت_تشيك_بيويت": "mohawk.bewit.check_bewit",
    "موهاوك_بيويت_جلب_بيويت": "mohawk.bewit.get_bewit",
    "موهاوك_بيويت_ستريب_بيويت": "mohawk.bewit.strip_bewit",
    "موهاوك_ريسيفير_ريسيفير": "mohawk.receiver.Receiver",
    "موهاوك_ريسيفير_ريسيفير_ريسبوند": "mohawk.receiver.Receiver.respond",
    "موهاوك_سيندير_سيندير": "mohawk.sender.Sender",
    "موهاوك_سيندير_سيندير_اكسيبت_ريسبونس": "mohawk.sender.Sender.accept_response",
    "موهاوك_سيندير_سيندير_ريكونفيجور": "mohawk.sender.Sender.reconfigure",
    "موهاوك_وتيل_بارس_اوثوريزاتيون_هيدير": "mohawk.util.parse_authorization_header",
    "موهاوك_وتيل_بارس_كونتينت_نوع": "mohawk.util.parse_content_type",
    "موهاوك_وتيل_بريبار_هيدير_فال": "mohawk.util.prepare_header_val",
    "موهاوك_وتيل_سترينجس_طابق": "mohawk.util.strings_match",
    "موهاوك_وتيل_عشوائي_نص": "mohawk.util.random_string",
    "موهاوك_وتيل_فاليدات_كريدينتيالس": "mohawk.util.validate_credentials",
    "موهاوك_وتيل_فاليدات_هيدير_اتر": "mohawk.util.validate_header_attr",
    "موهاوك_وتيل_كالكولات_بيلود_هاش": "mohawk.util.calculate_payload_hash",
    "موهاوك_وتيل_كالكولات_تس_ماك": "mohawk.util.calculate_ts_mac",
    "موهاوك_وتيل_كالكولات_ماك": "mohawk.util.calculate_mac",
    "موهاوك_وتيل_نورماليز_نص": "mohawk.util.normalize_string",
    "موهاوك_وتيل_نورماليز_هيدير_اتر": "mohawk.util.normalize_header_attr",
    "موهاوك_وتيل_وتك_نو": "mohawk.util.utc_now",
    "موهاوك_يكسك_الريدي_بروسيسيد": "mohawk.exc.AlreadyProcessed",
    "موهاوك_يكسك_باد_هيدير_قيمة": "mohawk.exc.BadHeaderValue",
    "موهاوك_يكسك_توكين_منتهي": "mohawk.exc.TokenExpired",
    "موهاوك_يكسك_كريدينتيالس_لوكوب_خطأ": "mohawk.exc.CredentialsLookupError",
    "موهاوك_يكسك_ماك_ميسماتش": "mohawk.exc.MacMismatch",
    "موهاوك_يكسك_ميس_كومبوتيد_كونتينت_هاش": "mohawk.exc.MisComputedContentHash",
    "موهاوك_يكسك_ميسينج_اوثوريزاتيون": "mohawk.exc.MissingAuthorization",
    "موهاوك_يكسك_ميسينج_كونتينت": "mohawk.exc.MissingContent",
    "موهاوك_يكسك_هاوك_فيل": "mohawk.exc.HawkFail",
    "موهاوك_يكسك_ينفاليد_بيويت": "mohawk.exc.InvalidBewit",
    "موهاوك_يكسك_ينفاليد_كريدينتيالس": "mohawk.exc.InvalidCredentials",
}

MOHAWK_CONSTS = {
    "موهاوك_وتيل_HAWK_VER": "mohawk.util.HAWK_VER",
    "موهاوك_وتيل_MAX_طول": "mohawk.util.MAX_LENGTH",
}

IMPORT_MODULES = ['mohawk', 'mohawk.base', 'mohawk.bewit', 'mohawk.exc', 'mohawk.receiver', 'mohawk.sender', 'mohawk.util']
IMPORT_CHECK = r"(?<![\w.])(?:mohawk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOHAWK_HELP = [
    "# mohawk - مكتبة mohawk للغة APL",
]

_MOHAWK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mohawk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOHAWK_CONSTS:
        return MOHAWK_CONSTS[word]
    if word in MOHAWK_FUNCS:
        return MOHAWK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOHAWK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOHAWK_TOKEN.sub(_mohawk_replace, text)
