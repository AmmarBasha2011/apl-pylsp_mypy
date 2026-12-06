"""مولّد تلقائياً — مكتبة pylsp_mypy لـ APL.

مكتبة pylsp_mypy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylsp_mypy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLSP_MYPY_FUNCS = {
    "بيلسب_ميبي_باكيند_باكيند": "pylsp_mypy.backend.Backend",
    "بيلسب_ميبي_باكيند_باكيند_إيقاف": "pylsp_mypy.backend.Backend.stop",
    "بيلسب_ميبي_باكيند_باكيند_شغّل": "pylsp_mypy.backend.Backend.run",
    "بيلسب_ميبي_باكيند_باكيند_هوفير": "pylsp_mypy.backend.Backend.hover",
    "بيلسب_ميبي_باكيند_دميبي_API_باكيند": "pylsp_mypy.backend.DmypyAPIBackend",
    "بيلسب_ميبي_باكيند_دميبي_API_باكيند_إيقاف": "pylsp_mypy.backend.DmypyAPIBackend.stop",
    "بيلسب_ميبي_باكيند_دميبي_API_باكيند_ريسيت": "pylsp_mypy.backend.DmypyAPIBackend.reset",
    "بيلسب_ميبي_باكيند_دميبي_API_باكيند_شغّل": "pylsp_mypy.backend.DmypyAPIBackend.run",
    "بيلسب_ميبي_باكيند_دميبي_API_باكيند_هوفير": "pylsp_mypy.backend.DmypyAPIBackend.hover",
    "بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند": "pylsp_mypy.backend.DmypyCommandBackend",
    "بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_إيقاف": "pylsp_mypy.backend.DmypyCommandBackend.stop",
    "بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_ريسيت": "pylsp_mypy.backend.DmypyCommandBackend.reset",
    "بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_شغّل": "pylsp_mypy.backend.DmypyCommandBackend.run",
    "بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_هوفير": "pylsp_mypy.backend.DmypyCommandBackend.hover",
    "بيلسب_ميبي_باكيند_ميبي_API_باكيند": "pylsp_mypy.backend.MypyAPIBackend",
    "بيلسب_ميبي_باكيند_ميبي_API_باكيند_شغّل": "pylsp_mypy.backend.MypyAPIBackend.run",
    "بيلسب_ميبي_باكيند_ميبي_كوماند_باكيند": "pylsp_mypy.backend.MypyCommandBackend",
    "بيلسب_ميبي_باكيند_ميبي_كوماند_باكيند_شغّل": "pylsp_mypy.backend.MypyCommandBackend.run",
    "بيلسب_ميبي_بلوجين_أغلق_تمبفيل": "pylsp_mypy.plugin.close_tmpfile",
    "بيلسب_ميبي_بلوجين_ابلي_وفيريديس": "pylsp_mypy.plugin.apply_overrides",
    "بيلسب_ميبي_بلوجين_بارس_سطر": "pylsp_mypy.plugin.parse_line",
    "بيلسب_ميبي_بلوجين_بيلسب_سيتينجس": "pylsp_mypy.plugin.pylsp_settings",
    "بيلسب_ميبي_بلوجين_بيلسب_شوتدون": "pylsp_mypy.plugin.pylsp_shutdown",
    "بيلسب_ميبي_بلوجين_بيلسب_كود_اكتيونس": "pylsp_mypy.plugin.pylsp_code_actions",
    "بيلسب_ميبي_بلوجين_بيلسب_لينت": "pylsp_mypy.plugin.pylsp_lint",
    "بيلسب_ميبي_بلوجين_بيلسب_هوفير": "pylsp_mypy.plugin.pylsp_hover",
    "بيلسب_ميبي_بلوجين_جد_إعداد_ملف": "pylsp_mypy.plugin.findConfigFile",
    "بيلسب_ميبي_بلوجين_جلب_دياجنوستيكس": "pylsp_mypy.plugin.get_diagnostics",
    "بيلسب_ميبي_بلوجين_دميبي_إيقاف": "pylsp_mypy.plugin.dmypy_stop",
    "بيلسب_ميبي_بلوجين_ديد_سيتينجس_تشانج": "pylsp_mypy.plugin.didSettingsChange",
    "بيلسب_ميبي_بلوجين_طابق_استثناء_باتيرنس": "pylsp_mypy.plugin.match_exclude_patterns",
    "بيلسب_ميبي_بلوجين_ينيت": "pylsp_mypy.plugin.init",
    "بيلسب_ميبي_نوع_ديفس_نوافذ_علم": "pylsp_mypy.typeDefs.WindowsFlag",
    "بيلسب_ميبي_هوفير_بيلسب_هوفير": "pylsp_mypy.hover.pylsp_hover_",
    "بيلسب_ميبي_هوفير_هوفير": "pylsp_mypy.hover.hover",
    "بيلسب_ميبي_وتيل_جلب_كمد": "pylsp_mypy.util.get_cmd",
}

PYLSP_MYPY_CONSTS = {
}

IMPORT_MODULES = ['pylsp_mypy', 'pylsp_mypy.backend', 'pylsp_mypy.hover', 'pylsp_mypy.plugin', 'pylsp_mypy.typeDefs', 'pylsp_mypy.util']
IMPORT_CHECK = r"(?<![\w.])(?:pylsp_mypy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLSP_MYPY_HELP = [
    "# pylsp_mypy - مكتبة pylsp_mypy للغة APL",
]

_PYLSP_MYPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylsp_mypy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLSP_MYPY_CONSTS:
        return PYLSP_MYPY_CONSTS[word]
    if word in PYLSP_MYPY_FUNCS:
        return PYLSP_MYPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLSP_MYPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLSP_MYPY_TOKEN.sub(_pylsp_mypy_replace, text)
