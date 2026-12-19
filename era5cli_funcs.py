"""مولّد تلقائياً — مكتبة era5cli لـ APL.

مكتبة era5cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية era5cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ERA5CLI_FUNCS = {
    "إيرا_5_ارجس_إعداد_أضف_إعداد_ارجس": "era5cli.args.config.add_config_args",
    "إيرا_5_ارجس_إعداد_شغّل_إعداد": "era5cli.args.config.run_config",
    "إيرا_5_ارجس_إعداد_ينبوت_خطأ": "era5cli.args.config.InputError",
    "إيرا_5_ارجس_بيريودس_أضف_بيريود_ارجس": "era5cli.args.periods.add_period_args",
    "إيرا_5_ارجس_بيريودس_ضبط_بيريود_ارجس": "era5cli.args.periods.set_period_args",
    "إيرا_5_ارجس_كومون_أضف_كومون_ارجس": "era5cli.args.common.add_common_args",
    "إيرا_5_ارجس_كومون_كونستروكت_سنة_قائمة": "era5cli.args.common.construct_year_list",
    "إيرا_5_ارجس_معلومات_أضف_معلومات_ارجس": "era5cli.args.info.add_info_args",
    "إيرا_5_ارجس_معلومات_شغّل_معلومات": "era5cli.args.info.run_info",
    "إيرا_5_فيتش_فيتش": "era5cli.fetch.Fetch",
    "إيرا_5_فيتش_فيتش_فيتش": "era5cli.fetch.Fetch.fetch",
    "إيرا_5_كلي_مين": "era5cli.cli.main",
    "إيرا_5_معلومات_معلومات": "era5cli.info.Info",
    "إيرا_5_معلومات_معلومات_فارس": "era5cli.info.Info.vars",
    "إيرا_5_معلومات_معلومات_قائمة": "era5cli.info.Info.list",
    "إيرا_5_مفتاح_ماناجيمينت_اكتب_يرا_5_كلي_إعداد": "era5cli.key_management.write_era5cli_config",
    "إيرا_5_مفتاح_ماناجيمينت_تشيك_يرا_5_كلي_إعداد": "era5cli.key_management.check_era5cli_config",
    "إيرا_5_مفتاح_ماناجيمينت_حمّل_كدسابي_إعداد": "era5cli.key_management.load_cdsapi_config",
    "إيرا_5_مفتاح_ماناجيمينت_حمّل_يرا_5_كلي_إعداد": "era5cli.key_management.load_era5cli_config",
    "إيرا_5_مفتاح_ماناجيمينت_ضبط_إعداد": "era5cli.key_management.set_config",
    "إيرا_5_مفتاح_ماناجيمينت_فاليد_كدسابي_إعداد": "era5cli.key_management.valid_cdsapi_config",
    "إيرا_5_مفتاح_ماناجيمينت_محاولة_كدس_لوجين": "era5cli.key_management.attempt_cds_login",
    "إيرا_5_مفتاح_ماناجيمينت_ينفاليد_ريكويست_خطأ": "era5cli.key_management.InvalidRequestError",
    "إيرا_5_مفتاح_ماناجيمينت_ينفاليد_لوجين_خطأ": "era5cli.key_management.InvalidLoginError",
    "إيرا_5_وتيلس_ألحق_هيستوري": "era5cli.utils.append_history",
    "إيرا_5_وتيلس_اسيرت_اوتبوتفيليس_نوت_يكسيست": "era5cli.utils.assert_outputfiles_not_exist",
    "إيرا_5_وتيلس_برينت_مولتيكولومن": "era5cli.utils.print_multicolumn",
    "إيرا_5_وتيلس_سترتوبول": "era5cli.utils.strtobool",
}

ERA5CLI_CONSTS = {
    "إيرا_5_مفتاح_ماناجيمينت_AUTH_ERR_MSG": "era5cli.key_management.AUTH_ERR_MSG",
    "إيرا_5_مفتاح_ماناجيمينت_NO_DATA_ERR_MSG": "era5cli.key_management.NO_DATA_ERR_MSG",
    "إيرا_5_مفتاح_ماناجيمينت_افتراضي_CDS_URL": "era5cli.key_management.DEFAULT_CDS_URL",
}

IMPORT_MODULES = ['era5cli', 'era5cli.args.common', 'era5cli.args.config', 'era5cli.args.info', 'era5cli.args.periods', 'era5cli.cli', 'era5cli.fetch', 'era5cli.info', 'era5cli.key_management', 'era5cli.utils']
IMPORT_CHECK = r"(?<![\w.])(?:era5cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ERA5CLI_HELP = [
    "# era5cli - مكتبة era5cli للغة APL",
]

_ERA5CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _era5cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ERA5CLI_CONSTS:
        return ERA5CLI_CONSTS[word]
    if word in ERA5CLI_FUNCS:
        return ERA5CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ERA5CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ERA5CLI_TOKEN.sub(_era5cli_replace, text)
