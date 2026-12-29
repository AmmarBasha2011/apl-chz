Last updated: 2026-12-04

# مكتبة chz للغة APL

مكتبة chz للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chz`.

## التثبيت

```
عمار مكتبة تحميل chz
```

أو من داخل مشروعك:

```apl
استورد chz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chz`، فلازم تكون متسطبة:

```
pip install chz
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 61، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشز_بيانات_موديل_اسديكت` | `chz.data_model.asdict` | دالة |
| `تشز_بيانات_موديل_بريتي_فورمات` | `chz.data_model.pretty_format` | دالة |
| `تشز_بيانات_موديل_بيتا_إلى_بلويبرينت_قيم` | `chz.data_model.beta_to_blueprint_values` | دالة |
| `تشز_بيانات_موديل_ترافيرس` | `chz.data_model.traverse` | دالة |
| `تشز_بيانات_موديل_تشز_فيلدس` | `chz.data_model.chz_fields` | دالة |
| `تشز_بيانات_موديل_تشز_ماك_كلاس` | `chz.data_model.chz_make_class` | دالة |
| `تشز_بيانات_موديل_ريبلاك` | `chz.data_model.replace` | دالة |
| `تشز_بيانات_موديل_هل_تشز` | `chz.data_model.is_chz` | دالة |
| `تشز_بيانات_موديل_ينيت_بروبيرتي` | `chz.data_model.init_property` | دالة |
| `تشز_تيبين_ابروكس_نوع_هاش` | `chz.tiepin.approx_type_hash` | دالة |
| `تشز_تيبين_سيمبليفيد_اتحاد` | `chz.tiepin.simplified_union` | دالة |
| `تشز_تيبين_كاست_خطأ` | `chz.tiepin.CastError` | دالة |
| `تشز_تيبين_ميب_يفال_ين_كونتيكست` | `chz.tiepin.maybe_eval_in_context` | دالة |
| `تشز_تيبين_نوع_ريبر` | `chz.tiepin.type_repr` | دالة |
| `تشز_تيبين_هل_اتحاد_نوع` | `chz.tiepin.is_union_type` | دالة |
| `تشز_تيبين_هل_ارجس_ونباك` | `chz.tiepin.is_args_unpack` | دالة |
| `تشز_تيبين_هل_تيبيد_قاموس` | `chz.tiepin.is_typed_dict` | دالة |
| `تشز_تيبين_هل_سوبتيب` | `chz.tiepin.is_subtype` | دالة |
| `تشز_تيبين_هل_سوبتيب_ينستانك` | `chz.tiepin.is_subtype_instance` | دالة |
| `تشز_تيبين_هل_كوارجس_ونباك` | `chz.tiepin.is_kwargs_unpack` | دالة |
| `تشز_تيبين_هل_ينستانتيابل_نوع` | `chz.tiepin.is_instantiable_type` | دالة |
| `تشز_تيبين_يفال_ين_كونتيكست` | `chz.tiepin.eval_in_context` | دالة |
| `تشز_فاكتوريس_جلب_ونسبيسيفيد_فروم_انوتاتيون` | `chz.factories.get_unspecified_from_annotation` | دالة |
| `تشز_فاكتوريس_ستاندارد` | `chz.factories.standard` | دالة |
| `تشز_فاكتوريس_ستاندارد_بيرفورم_كاست` | `chz.factories.standard.perform_cast` | دالة |
| `تشز_فاكتوريس_ستاندارد_فروم_نص` | `chz.factories.standard.from_string` | دالة |
| `تشز_فاكتوريس_ستاندارد_كومبوتيد_ونسبيسيفيد` | `chz.factories.standard.computed_unspecified` | دالة |
| `تشز_فاكتوريس_ستاندارد_ونسبيسيفيد_فاكتوري` | `chz.factories.standard.unspecified_factory` | دالة |
| `تشز_فاكتوريس_سوبكلاس` | `chz.factories.subclass` | دالة |
| `تشز_فاكتوريس_سوبكلاس_بيرفورم_كاست` | `chz.factories.subclass.perform_cast` | دالة |
| `تشز_فاكتوريس_سوبكلاس_فروم_نص` | `chz.factories.subclass.from_string` | دالة |
| `تشز_فاكتوريس_سوبكلاس_ونسبيسيفيد_فاكتوري` | `chz.factories.subclass.unspecified_factory` | دالة |
| `تشز_فاكتوريس_فونكتيون` | `chz.factories.function` | دالة |
| `تشز_فاكتوريس_فونكتيون_بيرفورم_كاست` | `chz.factories.function.perform_cast` | دالة |
| `تشز_فاكتوريس_فونكتيون_فروم_نص` | `chz.factories.function.from_string` | دالة |
| `تشز_فاكتوريس_فونكتيون_ونسبيسيفيد_فاكتوري` | `chz.factories.function.unspecified_factory` | دالة |
| `تشز_فاكتوريس_ميتا_فاكتوري` | `chz.factories.MetaFactory` | دالة |
| `تشز_فاكتوريس_ميتا_فاكتوري_بيرفورم_كاست` | `chz.factories.MetaFactory.perform_cast` | دالة |
| `تشز_فاكتوريس_ميتا_فاكتوري_فروم_نص` | `chz.factories.MetaFactory.from_string` | دالة |
| `تشز_فاكتوريس_ميتا_فاكتوري_ونسبيسيفيد_فاكتوري` | `chz.factories.MetaFactory.unspecified_factory` | دالة |
| `تشز_فاكتوريس_ميتا_فروم_نص` | `chz.factories.MetaFromString` | دالة |
| `تشز_فاليداتورس_تشيك_فيلد_كونسيستينسي_ين_تري` | `chz.validators.check_field_consistency_in_tree` | دالة |
| `تشز_فاليداتورس_تيبيتشيك` | `chz.validators.typecheck` | دالة |
| `تشز_فاليداتورس_جت` | `chz.validators.gt` | دالة |
| `تشز_فاليداتورس_جي` | `chz.validators.ge` | دالة |
| `تشز_فاليداتورس_فاليد_ريجيكس` | `chz.validators.valid_regex` | دالة |
| `تشز_فاليداتورس_فاليدات` | `chz.validators.validate` | دالة |
| `تشز_فاليداتورس_فور_كل_فيلدس` | `chz.validators.for_all_fields` | دالة |
| `تشز_فاليداتورس_كونست_افتراضي` | `chz.validators.const_default` | دالة |
| `تشز_فاليداتورس_لت` | `chz.validators.lt` | دالة |
| `تشز_فاليداتورس_لي` | `chz.validators.le` | دالة |
| `تشز_فاليداتورس_هل_وفيريد` | `chz.validators.is_override` | دالة |
| `تشز_فاليداتورس_هل_وفيريد_ميكسين` | `chz.validators.IsOverrideMixin` | دالة |
| `تشز_فاليداتورس_ينستانسيتشيك` | `chz.validators.instancecheck` | دالة |
| `تشز_فاليداتورس_ينستانك_من` | `chz.validators.instance_of` | دالة |
| `تشز_مونجيرس_اتر_يف_لاشيء` | `chz.mungers.attr_if_none` | دالة |
| `تشز_مونجيرس_افتراضي_مونجير` | `chz.mungers.default_munger` | دالة |
| `تشز_مونجيرس_فريز_قاموس` | `chz.mungers.freeze_dict` | دالة |
| `تشز_مونجيرس_مونجير` | `chz.mungers.Munger` | دالة |
| `تشز_مونجيرس_يف_لاشيء` | `chz.mungers.if_none` | دالة |
| `تشز_وتيل_ميسينج_TYPE` | `chz.util.MISSING_TYPE` | دالة |
| `تشز_TYPE_تشيكينج` | `chz.TYPE_CHECKING` | ثابت |
| `تشز_بيانات_موديل_TYPE_تشيكينج` | `chz.data_model.TYPE_CHECKING` | ثابت |
| `تشز_مونجيرس_TYPE_تشيكينج` | `chz.mungers.TYPE_CHECKING` | ثابت |
