"""مولّد تلقائياً — مكتبة c2cciutils لـ APL.

مكتبة c2cciutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية c2cciutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

C2CCIUTILS_FUNCS = {
    "ك_2_كسيوتيلس_أضف_اوثوريزاتيون_هيدير": "c2cciutils.add_authorization_header",
    "ك_2_كسيوتيلس_برينت_فيرسيونس": "c2cciutils.print_versions",
    "ك_2_كسيوتيلس_تشيك_ريسبونس": "c2cciutils.check_response",
    "ك_2_كسيوتيلس_جرافقل": "c2cciutils.graphql",
    "ك_2_كسيوتيلس_جلب_إعداد": "c2cciutils.get_config",
    "ك_2_كسيوتيلس_جلب_ريبوسيتوري": "c2cciutils.get_repository",
    "ك_2_كسيوتيلس_جلب_ماستير_برانتش": "c2cciutils.get_master_branch",
    "ك_2_كسيوتيلس_جوباس": "c2cciutils.gopass",
    "ك_2_كسيوتيلس_خطأ": "c2cciutils.error",
    "ك_2_كسيوتيلس_سكريبتس_دوكير_لوجس_مين": "c2cciutils.scripts.docker_logs.main",
    "ك_2_كسيوتيلس_سكريبتس_ك_8_س_انتظار_مين": "c2cciutils.scripts.k8s.wait.main",
    "ك_2_كسيوتيلس_سكريبتس_ك_8_س_دب_مين": "c2cciutils.scripts.k8s.db.main",
    "ك_2_كسيوتيلس_سكريبتس_ك_8_س_لوجس_مين": "c2cciutils.scripts.k8s.logs.main",
    "ك_2_كسيوتيلس_سكريبتس_ك_8_س_ينستال_مين": "c2cciutils.scripts.k8s.install.main",
    "ك_2_كسيوتيلس_سكريبتس_مين_مين": "c2cciutils.scripts.main.main",
    "ك_2_كسيوتيلس_سكريبتس_ينف_مين": "c2cciutils.scripts.env.main",
    "ك_2_كسيوتيلس_كونفيجوراتيون_K_3_D_كونفيجوراتيون": "c2cciutils.configuration.K3DConfiguration",
    "ك_2_كسيوتيلس_كونفيجوراتيون_K_8_S_كونفيجوراتيون": "c2cciutils.configuration.K8SConfiguration",
    "ك_2_كسيوتيلس_كونفيجوراتيون_برينت_فيرسيونس": "c2cciutils.configuration.PrintVersions",
    "ك_2_كسيوتيلس_كونفيجوراتيون_دب_كونفيجوراتيون": "c2cciutils.configuration.DbConfiguration",
    "ك_2_كسيوتيلس_كونفيجوراتيون_كونفيجوراتيون": "c2cciutils.configuration.Configuration",
    "ك_2_كسيوتيلس_ينف_برينت_إعداد": "c2cciutils.env.PrintConfig",
    "ك_2_كسيوتيلس_ينف_برينت_بيثون_باكاج_فيرسيون": "c2cciutils.env.print_python_package_version",
    "ك_2_كسيوتيلس_ينف_برينت_جيثوب_يفينت_ملف": "c2cciutils.env.print_github_event_file",
    "ك_2_كسيوتيلس_ينف_برينت_جيثوب_يفينت_وبجيكت": "c2cciutils.env.print_github_event_object",
    "ك_2_كسيوتيلس_ينف_برينت_ديبيان_باكاج_فيرسيون": "c2cciutils.env.print_debian_package_version",
    "ك_2_كسيوتيلس_ينف_برينت_فيرسيونس": "c2cciutils.env.PrintVersions",
    "ك_2_كسيوتيلس_ينف_برينت_نود_باكاج_فيرسيون": "c2cciutils.env.print_node_package_version",
    "ك_2_كسيوتيلس_ينف_برينت_ينفيرونمينت": "c2cciutils.env.print_environment",
    "ك_2_كسيوتيلس_ينف_برينت_ينفيرونمينت_فاريابليس": "c2cciutils.env.print_environment_variables",
}

C2CCIUTILS_CONSTS = {
}

IMPORT_MODULES = ['c2cciutils', 'c2cciutils.configuration', 'c2cciutils.env', 'c2cciutils.scripts.docker_logs', 'c2cciutils.scripts.env', 'c2cciutils.scripts.k8s.db', 'c2cciutils.scripts.k8s.install', 'c2cciutils.scripts.k8s.logs', 'c2cciutils.scripts.k8s.wait', 'c2cciutils.scripts.main']
IMPORT_CHECK = r"(?<![\w.])(?:c2cciutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

C2CCIUTILS_HELP = [
    "# c2cciutils - مكتبة c2cciutils للغة APL",
]

_C2CCIUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _c2cciutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in C2CCIUTILS_CONSTS:
        return C2CCIUTILS_CONSTS[word]
    if word in C2CCIUTILS_FUNCS:
        return C2CCIUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def C2CCIUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _C2CCIUTILS_TOKEN.sub(_c2cciutils_replace, text)
