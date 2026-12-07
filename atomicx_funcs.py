"""مولّد تلقائياً — مكتبة atomicx لـ APL.

مكتبة atomicx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية atomicx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ATOMICX_FUNCS = {
    "اتوميكس_اتوميك_صحيح": "atomicx.AtomicInt",
    "اتوميكس_اتوميك_صحيح_أضف": "atomicx.AtomicInt.add",
    "اتوميكس_اتوميك_صحيح_حدّث": "atomicx.AtomicInt.update",
    "اتوميكس_اتوميك_صحيح_حمّل": "atomicx.AtomicInt.load",
    "اتوميكس_اتوميك_صحيح_ديف": "atomicx.AtomicInt.div",
    "اتوميكس_اتوميك_صحيح_ديك": "atomicx.AtomicInt.dec",
    "اتوميكس_اتوميك_صحيح_ستور": "atomicx.AtomicInt.store",
    "اتوميكس_اتوميك_صحيح_سواب": "atomicx.AtomicInt.swap",
    "اتوميكس_اتوميك_صحيح_سوب": "atomicx.AtomicInt.sub",
    "اتوميكس_اتوميك_صحيح_فيتش_أدنى": "atomicx.AtomicInt.fetch_min",
    "اتوميكس_اتوميك_صحيح_فيتش_أقصى": "atomicx.AtomicInt.fetch_max",
    "اتوميكس_اتوميك_صحيح_فيتش_اند": "atomicx.AtomicInt.fetch_and",
    "اتوميكس_اتوميك_صحيح_فيتش_كسور": "atomicx.AtomicInt.fetch_xor",
    "اتوميكس_اتوميك_صحيح_فيتش_ور": "atomicx.AtomicInt.fetch_or",
    "اتوميكس_اتوميك_صحيح_كومبار_يكستشانج": "atomicx.AtomicInt.compare_exchange",
    "اتوميكس_اتوميك_صحيح_مول": "atomicx.AtomicInt.mul",
    "اتوميكس_اتوميك_صحيح_ينك": "atomicx.AtomicInt.inc",
    "اتوميكس_اتوميك_عشري": "atomicx.AtomicFloat",
    "اتوميكس_اتوميك_عشري_أضف": "atomicx.AtomicFloat.add",
    "اتوميكس_اتوميك_عشري_حدّث": "atomicx.AtomicFloat.update",
    "اتوميكس_اتوميك_عشري_حمّل": "atomicx.AtomicFloat.load",
    "اتوميكس_اتوميك_عشري_ديف": "atomicx.AtomicFloat.div",
    "اتوميكس_اتوميك_عشري_ستور": "atomicx.AtomicFloat.store",
    "اتوميكس_اتوميك_عشري_سواب": "atomicx.AtomicFloat.swap",
    "اتوميكس_اتوميك_عشري_سوب": "atomicx.AtomicFloat.sub",
    "اتوميكس_اتوميك_عشري_فيتش_أدنى": "atomicx.AtomicFloat.fetch_min",
    "اتوميكس_اتوميك_عشري_فيتش_أقصى": "atomicx.AtomicFloat.fetch_max",
    "اتوميكس_اتوميك_عشري_كومبار_يكستشانج": "atomicx.AtomicFloat.compare_exchange",
    "اتوميكس_اتوميك_عشري_مول": "atomicx.AtomicFloat.mul",
    "اتوميكس_اتوميك_منطقي": "atomicx.AtomicBool",
    "اتوميكس_اتوميك_منطقي_حدّث": "atomicx.AtomicBool.update",
    "اتوميكس_اتوميك_منطقي_حمّل": "atomicx.AtomicBool.load",
    "اتوميكس_اتوميك_منطقي_ستور": "atomicx.AtomicBool.store",
    "اتوميكس_اتوميك_منطقي_سواب": "atomicx.AtomicBool.swap",
    "اتوميكس_اتوميك_منطقي_فليب": "atomicx.AtomicBool.flip",
    "اتوميكس_اتوميك_منطقي_فيتش_اند": "atomicx.AtomicBool.fetch_and",
    "اتوميكس_اتوميك_منطقي_فيتش_كسور": "atomicx.AtomicBool.fetch_xor",
    "اتوميكس_اتوميك_منطقي_فيتش_ور": "atomicx.AtomicBool.fetch_or",
    "اتوميكس_اتوميك_منطقي_كومبار_يكستشانج": "atomicx.AtomicBool.compare_exchange",
}

ATOMICX_CONSTS = {
}

IMPORT_MODULES = ['atomicx']
IMPORT_CHECK = r"(?<![\w.])(?:atomicx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ATOMICX_HELP = [
    "# atomicx - مكتبة atomicx للغة APL",
]

_ATOMICX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _atomicx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ATOMICX_CONSTS:
        return ATOMICX_CONSTS[word]
    if word in ATOMICX_FUNCS:
        return ATOMICX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ATOMICX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ATOMICX_TOKEN.sub(_atomicx_replace, text)
