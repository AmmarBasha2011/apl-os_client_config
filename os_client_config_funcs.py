"""مولّد تلقائياً — مكتبة os_client_config لـ APL.

مكتبة os_client_config للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية os_client_config، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OS_CLIENT_CONFIG_FUNCS = {
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد": "os_client_config.config.OpenStackConfig",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_أقصى_اج": "os_client_config.config.OpenStackConfig.get_cache_max_age",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_ارجومينتس": "os_client_config.config.OpenStackConfig.get_cache_arguments",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_كلاس": "os_client_config.config.OpenStackConfig.get_cache_class",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_مسار": "os_client_config.config.OpenStackConfig.get_cache_path",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون": "os_client_config.config.OpenStackConfig.get_cache_expiration",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون_وقت": "os_client_config.config.OpenStackConfig.get_cache_expiration_time",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_ينتيرفال": "os_client_config.config.OpenStackConfig.get_cache_interval",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_كل_كلاودس": "os_client_config.config.OpenStackConfig.get_all_clouds",
    "وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_واحد_كلاود": "os_client_config.config.OpenStackConfig.get_one_cloud",
    "وس_كلينت_إعداد_جلب_إعداد": "os_client_config.get_config",
    "وس_كلينت_إعداد_ديفاولتس_جلب_ديفاولتس": "os_client_config.defaults.get_defaults",
    "وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد": "os_client_config.cloud_config.CloudConfig",
    "وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_أدرج_وسير_اجينت": "os_client_config.cloud_config.CloudConfig.insert_user_agent",
    "وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون": "os_client_config.cloud_config.CloudConfig.get_cache_expiration",
    "وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ريجيون_اسم": "os_client_config.cloud_config.CloudConfig.get_region_name",
    "وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ليجاسي_كلينت": "os_client_config.cloud_config.CloudConfig.get_legacy_client",
    "وس_كلينت_إعداد_كونستروكتورس_جلب_كونستروكتور_مابينج": "os_client_config.constructors.get_constructor_mapping",
    "وس_كلينت_إعداد_ماك_ريست_كلينت": "os_client_config.make_rest_client",
    "وس_كلينت_إعداد_ماك_سدك": "os_client_config.make_sdk",
    "وس_كلينت_إعداد_ماك_شاد": "os_client_config.make_shade",
    "وس_كلينت_إعداد_ماك_كلينت": "os_client_config.make_client",
    "وس_كلينت_إعداد_يكسيبتيونس_افتح_ستاك_إعداد_فيرسيون_استثناء": "os_client_config.exceptions.OpenStackConfigVersionException",
}

OS_CLIENT_CONFIG_CONSTS = {
    "وس_كلينت_إعداد_إعداد_CACHE_PATH": "os_client_config.config.CACHE_PATH",
    "وس_كلينت_إعداد_إعداد_SITE_إعداد_HOME": "os_client_config.config.SITE_CONFIG_HOME",
    "وس_كلينت_إعداد_إعداد_TYPE_تشيكينج": "os_client_config.config.TYPE_CHECKING",
    "وس_كلينت_إعداد_إعداد_UNIX_SITE_إعداد_HOME": "os_client_config.config.UNIX_SITE_CONFIG_HOME",
    "وس_كلينت_إعداد_إعداد_UNIX_إعداد_HOME": "os_client_config.config.UNIX_CONFIG_HOME",
    "وس_كلينت_إعداد_إعداد_إعداد_HOME": "os_client_config.config.CONFIG_HOME",
}

IMPORT_MODULES = ['os_client_config', 'os_client_config.cloud_config', 'os_client_config.config', 'os_client_config.constructors', 'os_client_config.defaults', 'os_client_config.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:os_client_config)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OS_CLIENT_CONFIG_HELP = [
    "# os_client_config - مكتبة os_client_config للغة APL",
]

_OS_CLIENT_CONFIG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _os_client_config_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OS_CLIENT_CONFIG_CONSTS:
        return OS_CLIENT_CONFIG_CONSTS[word]
    if word in OS_CLIENT_CONFIG_FUNCS:
        return OS_CLIENT_CONFIG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OS_CLIENT_CONFIG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OS_CLIENT_CONFIG_TOKEN.sub(_os_client_config_replace, text)
