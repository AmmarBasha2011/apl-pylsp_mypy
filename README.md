Last updated: 2026-12-06

# مكتبة pylsp_mypy للغة APL

مكتبة pylsp_mypy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylsp_mypy`.

## التثبيت

```
عمار مكتبة تحميل pylsp_mypy
```

أو من داخل مشروعك:

```apl
استورد pylsp_mypy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylsp_mypy`، فلازم تكون متسطبة:

```
pip install pylsp-mypy
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 36، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلسب_ميبي_باكيند_باكيند` | `pylsp_mypy.backend.Backend` | دالة |
| `بيلسب_ميبي_باكيند_باكيند_إيقاف` | `pylsp_mypy.backend.Backend.stop` | دالة |
| `بيلسب_ميبي_باكيند_باكيند_شغّل` | `pylsp_mypy.backend.Backend.run` | دالة |
| `بيلسب_ميبي_باكيند_باكيند_هوفير` | `pylsp_mypy.backend.Backend.hover` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_API_باكيند` | `pylsp_mypy.backend.DmypyAPIBackend` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_API_باكيند_إيقاف` | `pylsp_mypy.backend.DmypyAPIBackend.stop` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_API_باكيند_ريسيت` | `pylsp_mypy.backend.DmypyAPIBackend.reset` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_API_باكيند_شغّل` | `pylsp_mypy.backend.DmypyAPIBackend.run` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_API_باكيند_هوفير` | `pylsp_mypy.backend.DmypyAPIBackend.hover` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند` | `pylsp_mypy.backend.DmypyCommandBackend` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_إيقاف` | `pylsp_mypy.backend.DmypyCommandBackend.stop` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_ريسيت` | `pylsp_mypy.backend.DmypyCommandBackend.reset` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_شغّل` | `pylsp_mypy.backend.DmypyCommandBackend.run` | دالة |
| `بيلسب_ميبي_باكيند_دميبي_كوماند_باكيند_هوفير` | `pylsp_mypy.backend.DmypyCommandBackend.hover` | دالة |
| `بيلسب_ميبي_باكيند_ميبي_API_باكيند` | `pylsp_mypy.backend.MypyAPIBackend` | دالة |
| `بيلسب_ميبي_باكيند_ميبي_API_باكيند_شغّل` | `pylsp_mypy.backend.MypyAPIBackend.run` | دالة |
| `بيلسب_ميبي_باكيند_ميبي_كوماند_باكيند` | `pylsp_mypy.backend.MypyCommandBackend` | دالة |
| `بيلسب_ميبي_باكيند_ميبي_كوماند_باكيند_شغّل` | `pylsp_mypy.backend.MypyCommandBackend.run` | دالة |
| `بيلسب_ميبي_بلوجين_أغلق_تمبفيل` | `pylsp_mypy.plugin.close_tmpfile` | دالة |
| `بيلسب_ميبي_بلوجين_ابلي_وفيريديس` | `pylsp_mypy.plugin.apply_overrides` | دالة |
| `بيلسب_ميبي_بلوجين_بارس_سطر` | `pylsp_mypy.plugin.parse_line` | دالة |
| `بيلسب_ميبي_بلوجين_بيلسب_سيتينجس` | `pylsp_mypy.plugin.pylsp_settings` | دالة |
| `بيلسب_ميبي_بلوجين_بيلسب_شوتدون` | `pylsp_mypy.plugin.pylsp_shutdown` | دالة |
| `بيلسب_ميبي_بلوجين_بيلسب_كود_اكتيونس` | `pylsp_mypy.plugin.pylsp_code_actions` | دالة |
| `بيلسب_ميبي_بلوجين_بيلسب_لينت` | `pylsp_mypy.plugin.pylsp_lint` | دالة |
| `بيلسب_ميبي_بلوجين_بيلسب_هوفير` | `pylsp_mypy.plugin.pylsp_hover` | دالة |
| `بيلسب_ميبي_بلوجين_جد_إعداد_ملف` | `pylsp_mypy.plugin.findConfigFile` | دالة |
| `بيلسب_ميبي_بلوجين_جلب_دياجنوستيكس` | `pylsp_mypy.plugin.get_diagnostics` | دالة |
| `بيلسب_ميبي_بلوجين_دميبي_إيقاف` | `pylsp_mypy.plugin.dmypy_stop` | دالة |
| `بيلسب_ميبي_بلوجين_ديد_سيتينجس_تشانج` | `pylsp_mypy.plugin.didSettingsChange` | دالة |
| `بيلسب_ميبي_بلوجين_طابق_استثناء_باتيرنس` | `pylsp_mypy.plugin.match_exclude_patterns` | دالة |
| `بيلسب_ميبي_بلوجين_ينيت` | `pylsp_mypy.plugin.init` | دالة |
| `بيلسب_ميبي_نوع_ديفس_نوافذ_علم` | `pylsp_mypy.typeDefs.WindowsFlag` | دالة |
| `بيلسب_ميبي_هوفير_بيلسب_هوفير` | `pylsp_mypy.hover.pylsp_hover_` | دالة |
| `بيلسب_ميبي_هوفير_هوفير` | `pylsp_mypy.hover.hover` | دالة |
| `بيلسب_ميبي_وتيل_جلب_كمد` | `pylsp_mypy.util.get_cmd` | دالة |
