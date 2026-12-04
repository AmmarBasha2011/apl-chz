"""مولّد تلقائياً — مكتبة chz لـ APL.

مكتبة chz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHZ_FUNCS = {
    "تشز_بيانات_موديل_اسديكت": "chz.data_model.asdict",
    "تشز_بيانات_موديل_بريتي_فورمات": "chz.data_model.pretty_format",
    "تشز_بيانات_موديل_بيتا_إلى_بلويبرينت_قيم": "chz.data_model.beta_to_blueprint_values",
    "تشز_بيانات_موديل_ترافيرس": "chz.data_model.traverse",
    "تشز_بيانات_موديل_تشز_فيلدس": "chz.data_model.chz_fields",
    "تشز_بيانات_موديل_تشز_ماك_كلاس": "chz.data_model.chz_make_class",
    "تشز_بيانات_موديل_ريبلاك": "chz.data_model.replace",
    "تشز_بيانات_موديل_هل_تشز": "chz.data_model.is_chz",
    "تشز_بيانات_موديل_ينيت_بروبيرتي": "chz.data_model.init_property",
    "تشز_تيبين_ابروكس_نوع_هاش": "chz.tiepin.approx_type_hash",
    "تشز_تيبين_سيمبليفيد_اتحاد": "chz.tiepin.simplified_union",
    "تشز_تيبين_كاست_خطأ": "chz.tiepin.CastError",
    "تشز_تيبين_ميب_يفال_ين_كونتيكست": "chz.tiepin.maybe_eval_in_context",
    "تشز_تيبين_نوع_ريبر": "chz.tiepin.type_repr",
    "تشز_تيبين_هل_اتحاد_نوع": "chz.tiepin.is_union_type",
    "تشز_تيبين_هل_ارجس_ونباك": "chz.tiepin.is_args_unpack",
    "تشز_تيبين_هل_تيبيد_قاموس": "chz.tiepin.is_typed_dict",
    "تشز_تيبين_هل_سوبتيب": "chz.tiepin.is_subtype",
    "تشز_تيبين_هل_سوبتيب_ينستانك": "chz.tiepin.is_subtype_instance",
    "تشز_تيبين_هل_كوارجس_ونباك": "chz.tiepin.is_kwargs_unpack",
    "تشز_تيبين_هل_ينستانتيابل_نوع": "chz.tiepin.is_instantiable_type",
    "تشز_تيبين_يفال_ين_كونتيكست": "chz.tiepin.eval_in_context",
    "تشز_فاكتوريس_جلب_ونسبيسيفيد_فروم_انوتاتيون": "chz.factories.get_unspecified_from_annotation",
    "تشز_فاكتوريس_ستاندارد": "chz.factories.standard",
    "تشز_فاكتوريس_ستاندارد_بيرفورم_كاست": "chz.factories.standard.perform_cast",
    "تشز_فاكتوريس_ستاندارد_فروم_نص": "chz.factories.standard.from_string",
    "تشز_فاكتوريس_ستاندارد_كومبوتيد_ونسبيسيفيد": "chz.factories.standard.computed_unspecified",
    "تشز_فاكتوريس_ستاندارد_ونسبيسيفيد_فاكتوري": "chz.factories.standard.unspecified_factory",
    "تشز_فاكتوريس_سوبكلاس": "chz.factories.subclass",
    "تشز_فاكتوريس_سوبكلاس_بيرفورم_كاست": "chz.factories.subclass.perform_cast",
    "تشز_فاكتوريس_سوبكلاس_فروم_نص": "chz.factories.subclass.from_string",
    "تشز_فاكتوريس_سوبكلاس_ونسبيسيفيد_فاكتوري": "chz.factories.subclass.unspecified_factory",
    "تشز_فاكتوريس_فونكتيون": "chz.factories.function",
    "تشز_فاكتوريس_فونكتيون_بيرفورم_كاست": "chz.factories.function.perform_cast",
    "تشز_فاكتوريس_فونكتيون_فروم_نص": "chz.factories.function.from_string",
    "تشز_فاكتوريس_فونكتيون_ونسبيسيفيد_فاكتوري": "chz.factories.function.unspecified_factory",
    "تشز_فاكتوريس_ميتا_فاكتوري": "chz.factories.MetaFactory",
    "تشز_فاكتوريس_ميتا_فاكتوري_بيرفورم_كاست": "chz.factories.MetaFactory.perform_cast",
    "تشز_فاكتوريس_ميتا_فاكتوري_فروم_نص": "chz.factories.MetaFactory.from_string",
    "تشز_فاكتوريس_ميتا_فاكتوري_ونسبيسيفيد_فاكتوري": "chz.factories.MetaFactory.unspecified_factory",
    "تشز_فاكتوريس_ميتا_فروم_نص": "chz.factories.MetaFromString",
    "تشز_فاليداتورس_تشيك_فيلد_كونسيستينسي_ين_تري": "chz.validators.check_field_consistency_in_tree",
    "تشز_فاليداتورس_تيبيتشيك": "chz.validators.typecheck",
    "تشز_فاليداتورس_جت": "chz.validators.gt",
    "تشز_فاليداتورس_جي": "chz.validators.ge",
    "تشز_فاليداتورس_فاليد_ريجيكس": "chz.validators.valid_regex",
    "تشز_فاليداتورس_فاليدات": "chz.validators.validate",
    "تشز_فاليداتورس_فور_كل_فيلدس": "chz.validators.for_all_fields",
    "تشز_فاليداتورس_كونست_افتراضي": "chz.validators.const_default",
    "تشز_فاليداتورس_لت": "chz.validators.lt",
    "تشز_فاليداتورس_لي": "chz.validators.le",
    "تشز_فاليداتورس_هل_وفيريد": "chz.validators.is_override",
    "تشز_فاليداتورس_هل_وفيريد_ميكسين": "chz.validators.IsOverrideMixin",
    "تشز_فاليداتورس_ينستانسيتشيك": "chz.validators.instancecheck",
    "تشز_فاليداتورس_ينستانك_من": "chz.validators.instance_of",
    "تشز_مونجيرس_اتر_يف_لاشيء": "chz.mungers.attr_if_none",
    "تشز_مونجيرس_افتراضي_مونجير": "chz.mungers.default_munger",
    "تشز_مونجيرس_فريز_قاموس": "chz.mungers.freeze_dict",
    "تشز_مونجيرس_مونجير": "chz.mungers.Munger",
    "تشز_مونجيرس_يف_لاشيء": "chz.mungers.if_none",
    "تشز_وتيل_ميسينج_TYPE": "chz.util.MISSING_TYPE",
}

CHZ_CONSTS = {
    "تشز_TYPE_تشيكينج": "chz.TYPE_CHECKING",
    "تشز_بيانات_موديل_TYPE_تشيكينج": "chz.data_model.TYPE_CHECKING",
    "تشز_مونجيرس_TYPE_تشيكينج": "chz.mungers.TYPE_CHECKING",
}

IMPORT_MODULES = ['chz', 'chz.data_model', 'chz.factories', 'chz.field', 'chz.mungers', 'chz.tiepin', 'chz.util', 'chz.validators']
IMPORT_CHECK = r"(?<![\w.])(?:chz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHZ_HELP = [
    "# chz - مكتبة chz للغة APL",
]

_CHZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHZ_CONSTS:
        return CHZ_CONSTS[word]
    if word in CHZ_FUNCS:
        return CHZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHZ_TOKEN.sub(_chz_replace, text)
