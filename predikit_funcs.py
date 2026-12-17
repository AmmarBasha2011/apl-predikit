"""مولّد تلقائياً — مكتبة predikit لـ APL.

مكتبة predikit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية predikit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PREDIKIT_FUNCS = {
    "بريديكيت_تول_موديل_تول": "predikit.tool.ModelTool",
    "بريديكيت_تول_موديل_تول_إلى_كالابل": "predikit.tool.ModelTool.to_callable",
    "بريديكيت_تول_موديل_تول_إلى_لانجتشين": "predikit.tool.ModelTool.to_langchain",
    "بريديكيت_تول_موديل_تول_إلى_وبيني": "predikit.tool.ModelTool.to_openai",
    "بريديكيت_تول_موديل_تول_ينفوك": "predikit.tool.ModelTool.ainvoke",
    "بريديكيت_تول_موديل_تول_ينفوك_2": "predikit.tool.ModelTool.invoke",
    "بريديكيت_تول_موديل_تول_ينفوك_كثير": "predikit.tool.ModelTool.ainvoke_many",
    "بريديكيت_تول_موديل_تول_ينفوك_كثير_2": "predikit.tool.ModelTool.invoke_many",
    "بريديكيت_ريجيستري_تول_ريجيستري": "predikit.registry.ToolRegistry",
    "بريديكيت_ريجيستري_تول_ريجيستري_إلى_لانجتشين": "predikit.registry.ToolRegistry.to_langchain",
    "بريديكيت_ريجيستري_تول_ريجيستري_إلى_وبيني": "predikit.registry.ToolRegistry.to_openai",
    "بريديكيت_ريجيستري_تول_ريجيستري_جلب": "predikit.registry.ToolRegistry.get",
    "بريديكيت_ريجيستري_تول_ريجيستري_عناصر": "predikit.registry.ToolRegistry.items",
    "بريديكيت_ريجيستري_تول_ريجيستري_ناميس": "predikit.registry.ToolRegistry.names",
    "بريديكيت_كويرك_كويرك_قيمة": "predikit.coerce.coerce_value",
    "بريديكيت_كويرك_كويرك_ينبوتس": "predikit.coerce.coerce_inputs",
    "بريديكيت_لوديرس_سنوفلاك_فروم_سنوفلاك": "predikit.loaders.snowflake.from_snowflake",
    "بريديكيت_لوديرس_ملفلو_فروم_ملفلو": "predikit.loaders.mlflow.from_mlflow",
    "بريديكيت_مكب_إنشاء_مكب_سيرفير": "predikit.mcp.create_mcp_server",
    "بريديكيت_يكسبورتيرس_لانجتشين_إلى_لانجتشين_تول": "predikit.exporters.langchain.to_langchain_tool",
    "بريديكيت_يكسبورتيرس_وبيني_إلى_وبيني_ستشيما": "predikit.exporters.openai.to_openai_schema",
    "بريديكيت_يكسيبتيونس_لو_كونفيدينك_خطأ": "predikit.exceptions.LowConfidenceError",
    "بريديكيت_ينتروسبيكت_ينتروسبيكت": "predikit.introspect.introspect",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل": "predikit.ensemble.ModelEnsemble",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_كالابل": "predikit.ensemble.ModelEnsemble.to_callable",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_لانجتشين": "predikit.ensemble.ModelEnsemble.to_langchain",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_إلى_وبيني": "predikit.ensemble.ModelEnsemble.to_openai",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك": "predikit.ensemble.ModelEnsemble.ainvoke",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_2": "predikit.ensemble.ModelEnsemble.invoke",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_كثير": "predikit.ensemble.ModelEnsemble.ainvoke_many",
    "بريديكيت_ينسيمبل_موديل_ينسيمبل_ينفوك_كثير_2": "predikit.ensemble.ModelEnsemble.invoke_many",
}

PREDIKIT_CONSTS = {
    "بريديكيت_يكسبورتيرس_لانجتشين_TYPE_تشيكينج": "predikit.exporters.langchain.TYPE_CHECKING",
    "بريديكيت_يكسبورتيرس_وبيني_TYPE_تشيكينج": "predikit.exporters.openai.TYPE_CHECKING",
}

IMPORT_MODULES = ['predikit', 'predikit.coerce', 'predikit.ensemble', 'predikit.exceptions', 'predikit.exporters.langchain', 'predikit.exporters.openai', 'predikit.introspect', 'predikit.loaders.mlflow', 'predikit.loaders.snowflake', 'predikit.mcp', 'predikit.registry', 'predikit.tool']
IMPORT_CHECK = r"(?<![\w.])(?:predikit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PREDIKIT_HELP = [
    "# predikit - مكتبة predikit للغة APL",
]

_PREDIKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _predikit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PREDIKIT_CONSTS:
        return PREDIKIT_CONSTS[word]
    if word in PREDIKIT_FUNCS:
        return PREDIKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PREDIKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PREDIKIT_TOKEN.sub(_predikit_replace, text)
