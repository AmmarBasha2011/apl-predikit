Last updated: 2026-12-17

# مكتبة predikit للغة APL

مكتبة predikit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `predikit`.

## التثبيت

```
عمار مكتبة تحميل predikit
```

أو من داخل مشروعك:

```apl
استورد predikit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `predikit`، فلازم تكون متسطبة:

```
pip install predikit
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 31، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بريديكيت_تول_موديل_تول` | `predikit.tool.ModelTool` | دالة |
| `بريديكيت_تول_موديل_تول_إلى_كالابل` | `predikit.tool.ModelTool.to_callable` | دالة |
| `بريديكيت_تول_موديل_تول_إلى_لانجتشين` | `predikit.tool.ModelTool.to_langchain` | دالة |
| `بريديكيت_تول_موديل_تول_إلى_وبيني` | `predikit.tool.ModelTool.to_openai` | دالة |
| `بريديكيت_تول_موديل_تول_ينفوك` | `predikit.tool.ModelTool.ainvoke` | دالة |
| `بريديكيت_تول_موديل_تول_ينفوك_2` | `predikit.tool.ModelTool.invoke` | دالة |
| `بريديكيت_تول_موديل_تول_ينفوك_كثير` | `predikit.tool.ModelTool.ainvoke_many` | دالة |
| `بريديكيت_تول_موديل_تول_ينفوك_كثير_2` | `predikit.tool.ModelTool.invoke_many` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري` | `predikit.registry.ToolRegistry` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري_إلى_لانجتشين` | `predikit.registry.ToolRegistry.to_langchain` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري_إلى_وبيني` | `predikit.registry.ToolRegistry.to_openai` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري_جلب` | `predikit.registry.ToolRegistry.get` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري_عناصر` | `predikit.registry.ToolRegistry.items` | دالة |
| `بريديكيت_ريجيستري_تول_ريجيستري_ناميس` | `predikit.registry.ToolRegistry.names` | دالة |
| `بريديكيت_كويرك_كويرك_قيمة` | `predikit.coerce.coerce_value` | دالة |
| `بريديكيت_كويرك_كويرك_ينبوتس` | `predikit.coerce.coerce_inputs` | دالة |
| `بريديكيت_لوديرس_سنوفلاك_فروم_سنوفلاك` | `predikit.loaders.snowflake.from_snowflake` | دالة |
| `بريديكيت_لوديرس_ملفلو_فروم_ملفلو` | `predikit.loaders.mlflow.from_mlflow` | دالة |
| `بريديكيت_مكب_إنشاء_مكب_سيرفير` | `predikit.mcp.create_mcp_server` | دالة |
| `بريديكيت_يكسبورتيرس_لانجتشين_إلى_لانجتشين_تول` | `predikit.exporters.langchain.to_langchain_tool` | دالة |
| `بريديكيت_يكسبورتيرس_وبيني_إلى_وبيني_ستشيما` | `predikit.exporters.openai.to_openai_schema` | دالة |
| `بريديكيت_يكسيبتيونس_لو_كونفيدينك_خطأ` | `predikit.exceptions.LowConfidenceError` | دالة |
| `بريديكيت_ينتروسبيكت_ينتروسبيكت` | `predikit.introspect.introspect` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل` | `predikit.ensemble.ModelEnsemble` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_كالابل` | `predikit.ensemble.ModelEnsemble.to_callable` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_لانجتشين` | `predikit.ensemble.ModelEnsemble.to_langchain` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_وبيني` | `predikit.ensemble.ModelEnsemble.to_openai` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك` | `predikit.ensemble.ModelEnsemble.ainvoke` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_2` | `predikit.ensemble.ModelEnsemble.invoke` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_كثير` | `predikit.ensemble.ModelEnsemble.ainvoke_many` | دالة |
| `بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_كثير_2` | `predikit.ensemble.ModelEnsemble.invoke_many` | دالة |
| `بريديكيت_يكسبورتيرس_لانجتشين_TYPE_تشيكينج` | `predikit.exporters.langchain.TYPE_CHECKING` | ثابت |
| `بريديكيت_يكسبورتيرس_وبيني_TYPE_تشيكينج` | `predikit.exporters.openai.TYPE_CHECKING` | ثابت |
