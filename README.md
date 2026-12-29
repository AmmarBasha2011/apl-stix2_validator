Last updated: 2026-12-07

# مكتبة stix2_validator للغة APL

مكتبة stix2validator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `stix2validator`.

## التثبيت

```
عمار مكتبة تحميل stix2_validator
```

أو من داخل مشروعك:

```apl
استورد stix2validator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `stix2validator`، فلازم تكون متسطبة:

```
pip install stix2-validator
```

## الكلمات اللي بتضيفها

**181 عنصراً عربياً** (الدوال: 174، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ستيكس_2_فاليداتور_اوتبوت_برينت_ريسولتس` | `stix2validator.output.print_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_ريسولتس_هيدير` | `stix2validator.output.print_results_header` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_ستشيما_ريسولتس` | `stix2validator.output.print_schema_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_فاتال_ريسولتس` | `stix2validator.output.print_fatal_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_ليفيل` | `stix2validator.output.print_level` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_ملف_ريسولتس` | `stix2validator.output.print_file_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_هوريزونتال_رول` | `stix2validator.output.print_horizontal_rule` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_وارنينج_ريسولتس` | `stix2validator.output.print_warning_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_برينت_وبجيكت_ريسولتس` | `stix2validator.output.print_object_results` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_خطأ` | `stix2validator.output.error` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_ضبط_سيلينت` | `stix2validator.output.set_silent` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_ضبط_ليفيل` | `stix2validator.output.set_level` | دالة |
| `ستيكس_2_فاليداتور_اوتبوت_معلومات` | `stix2validator.output.info` | دالة |
| `ستيكس_2_فاليداتور_سكريبتس_ستيكس_2_فاليداتور_مين` | `stix2validator.scripts.stix2_validator.main` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_أنواع_صارم` | `stix2validator.v20.shoulds.types_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_افتح_فوكاب_قيم` | `stix2validator.v20.shoulds.open_vocab_values` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_بروبيرتيس_صارم` | `stix2validator.v20.shoulds.properties_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_تشيك_فوكاب` | `stix2validator.v20.shoulds.check_vocab` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_تيست_قاموس_مفاتيح` | `stix2validator.v20.shoulds.test_dict_keys` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_دوبليكات_يدس` | `stix2validator.v20.shoulds.duplicate_ids` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_ريلاتيونشيبس_صارم` | `stix2validator.v20.shoulds.relationships_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فاليد_هاش_قيمة` | `stix2validator.v20.shoulds.valid_hash_value` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_اتاك_ريساورك_ليفيل` | `stix2validator.v20.shoulds.vocab_attack_resource_level` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_اتاك_موتيفاتيون` | `stix2validator.v20.shoulds.vocab_attack_motivation` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_تول_لابيل` | `stix2validator.v20.shoulds.vocab_tool_label` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_رول` | `stix2validator.v20.shoulds.vocab_threat_actor_role` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_سوفيستيكاتيون_ليفيل` | `stix2validator.v20.shoulds.vocab_threat_actor_sophistication_level` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_لابيل` | `stix2validator.v20.shoulds.vocab_threat_actor_label` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ريبورت_لابيل` | `stix2validator.v20.shoulds.vocab_report_label` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ماركينج_ديفينيتيون` | `stix2validator.v20.shoulds.vocab_marking_definition` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_مالوار_لابيل` | `stix2validator.v20.shoulds.vocab_malware_label` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_يدينتيتي_كلاس` | `stix2validator.v20.shoulds.vocab_identity_class` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_يندوستري_سيكتور` | `stix2validator.v20.shoulds.vocab_industry_sector` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ينديكاتور_لابيل` | `stix2validator.v20.shoulds.vocab_indicator_label` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_قائمة_شاولدس` | `stix2validator.v20.shoulds.list_shoulds` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بروبيرتي_بريفيكس_صارم` | `stix2validator.v20.shoulds.custom_property_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بروبيرتي_بريفيكس_لاكس` | `stix2validator.v20.shoulds.custom_property_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بريفيكس_صارم` | `stix2validator.v20.shoulds.custom_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بريفيكس_لاكس` | `stix2validator.v20.shoulds.custom_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_وبجيكت_بريفيكس_صارم` | `stix2validator.v20.shoulds.custom_object_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_وبجيكت_بريفيكس_لاكس` | `stix2validator.v20.shoulds.custom_object_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_كيل_سلسلة_فاس_ناميس` | `stix2validator.v20.shoulds.kill_chain_phase_names` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_يكستريف_هاشيس` | `stix2validator.v20.shoulds.extref_hashes` | دالة |
| `ستيكس_2_فاليداتور_ف_20_شاولدس_ينفورك_ريلاتيونشيب_ريفس` | `stix2validator.v20.shoulds.enforce_relationship_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_باتيرنس` | `stix2validator.v20.musts.patterns` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_تاريخ_ووقت_فروم_نص` | `stix2validator.v20.musts.datetime_from_str` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_تشيك_وبسيرفابل_ريفس` | `stix2validator.v20.musts.check_observable_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_تيميستامب` | `stix2validator.v20.musts.timestamp` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_تيميستامب_كومباريسون` | `stix2validator.v20.musts.timestamp_comparison` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_جرانولار_ماركينجس_سيركولار_ريفس` | `stix2validator.v20.musts.granular_markings_circular_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_قائمة_موستس` | `stix2validator.v20.musts.list_musts` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_كومبار_تيميستامبس` | `stix2validator.v20.musts.compare_timestamps` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_ماركينج_سيليكتور_سينتاكس` | `stix2validator.v20.musts.marking_selector_syntax` | دالة |
| `ستيكس_2_فاليداتور_ف_20_موستس_وبجيكت_ماركينج_سيركولار_ريفس` | `stix2validator.v20.musts.object_marking_circular_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_20_يرورس_JSON_خطأ` | `stix2validator.v20.errors.JSONError` | دالة |
| `ستيكس_2_فاليداتور_ف_20_ينومس_بروتوكولس` | `stix2validator.v20.enums.protocols` | دالة |
| `ستيكس_2_فاليداتور_ف_20_ينومس_حرف_سيتس` | `stix2validator.v20.enums.char_sets` | دالة |
| `ستيكس_2_فاليداتور_ف_20_ينومس_ميديا_أنواع` | `stix2validator.v20.enums.media_types` | دالة |
| `ستيكس_2_فاليداتور_ف_20_ينومس_يبفيكس` | `stix2validator.v20.enums.ipfix` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_أنواع_صارم` | `stix2validator.v21.shoulds.types_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_افتح_فوكاب_قيم` | `stix2validator.v21.shoulds.open_vocab_values` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_بروبيرتيس_صارم` | `stix2validator.v21.shoulds.properties_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_بروبيرتيس_صارم_هيلبير` | `stix2validator.v21.shoulds.properties_strict_helper` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_تشيك_فوكاب` | `stix2validator.v21.shoulds.check_vocab` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_تيست_قاموس_مفاتيح` | `stix2validator.v21.shoulds.test_dict_keys` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_دوبليكات_يدس` | `stix2validator.v21.shoulds.duplicate_ids` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_ديبريكاتيد_بروبيرتي_تشيك` | `stix2validator.v21.shoulds.deprecated_property_check` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_ريلاتيونشيبس_صارم` | `stix2validator.v21.shoulds.relationships_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فاليد_هاش_قيمة` | `stix2validator.v21.shoulds.valid_hash_value` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_اتاك_ريساورك_ليفيل` | `stix2validator.v21.shoulds.vocab_attack_resource_level` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_اتاك_موتيفاتيون` | `stix2validator.v21.shoulds.vocab_attack_motivation` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_باتيرن_نوع` | `stix2validator.v21.shoulds.vocab_pattern_type` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_بروسيسور_ارتشيتيكتور` | `stix2validator.v21.shoulds.vocab_processor_architecture` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_تول_أنواع` | `stix2validator.v21.shoulds.vocab_tool_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_أنواع` | `stix2validator.v21.shoulds.vocab_threat_actor_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_رول` | `stix2validator.v21.shoulds.vocab_threat_actor_role` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_سوفيستيكاتيون_ليفيل` | `stix2validator.v21.shoulds.vocab_threat_actor_sophistication_level` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_جراوبينج_كونتيكست` | `stix2validator.v21.shoulds.vocab_grouping_context` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ريبورت_أنواع` | `stix2validator.v21.shoulds.vocab_report_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ريجيون` | `stix2validator.v21.shoulds.vocab_region` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ماركينج_ديفينيتيون` | `stix2validator.v21.shoulds.vocab_marking_definition` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_أنواع` | `stix2validator.v21.shoulds.vocab_malware_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_كابابيليتيس` | `stix2validator.v21.shoulds.vocab_malware_capabilities` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_نتيجة` | `stix2validator.v21.shoulds.vocab_malware_result` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يدينتيتي_كلاس` | `stix2validator.v21.shoulds.vocab_identity_class` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يمبليمينتاتيون_لانجواجيس` | `stix2validator.v21.shoulds.vocab_implementation_languages` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يندوستري_سيكتور` | `stix2validator.v21.shoulds.vocab_industry_sector` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ينديكاتور_أنواع` | `stix2validator.v21.shoulds.vocab_indicator_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ينفراستروكتور_أنواع` | `stix2validator.v21.shoulds.vocab_infrastructure_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_قائمة_شاولدس` | `stix2validator.v21.shoulds.list_shoulds` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كاونتريس` | `stix2validator.v21.shoulds.countries` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي` | `stix2validator.v21.shoulds.custom_property` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي_بريفيكس_صارم` | `stix2validator.v21.shoulds.custom_property_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي_بريفيكس_لاكس` | `stix2validator.v21.shoulds.custom_property_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بريفيكس_صارم` | `stix2validator.v21.shoulds.custom_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بريفيكس_لاكس` | `stix2validator.v21.shoulds.custom_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_ماركينج_ديفينيتيون` | `stix2validator.v21.shoulds.custom_marking_definition` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت` | `stix2validator.v21.shoulds.custom_object` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت_بريفيكس_صارم` | `stix2validator.v21.shoulds.custom_object_prefix_strict` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت_بريفيكس_لاكس` | `stix2validator.v21.shoulds.custom_object_prefix_lax` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_كيل_سلسلة_فاس_ناميس` | `stix2validator.v21.shoulds.kill_chain_phase_names` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_مالوار_اناليسيس_ضرب` | `stix2validator.v21.shoulds.malware_analysis_product` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_ويد_تشيك` | `stix2validator.v21.shoulds.uuid_check` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_يكستريف_هاشيس` | `stix2validator.v21.shoulds.extref_hashes` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيون_بروبيرتيس` | `stix2validator.v21.shoulds.extension_properties` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيون_ديسكريبتيون` | `stix2validator.v21.shoulds.extension_description` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيونس_وس` | `stix2validator.v21.shoulds.extensions_use` | دالة |
| `ستيكس_2_فاليداتور_ف_21_شاولدس_ينديكاتور_بروبيرتي_تشيك` | `stix2validator.v21.shoulds.indicator_property_check` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_باتيرنس` | `stix2validator.v21.musts.patterns` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_بروسيس` | `stix2validator.v21.musts.process` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_تاريخ_ووقت_فروم_نص` | `stix2validator.v21.musts.datetime_from_str` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_تشيك_وبسيرفابل_ريفس` | `stix2validator.v21.musts.check_observable_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_تيميستامب` | `stix2validator.v21.musts.timestamp` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_تيميستامب_كومبار` | `stix2validator.v21.musts.timestamp_compare` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_جرانولار_ماركينجس_سيركولار_ريفس` | `stix2validator.v21.musts.granular_markings_circular_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_جلب_كومباريسون_نص` | `stix2validator.v21.musts.get_comparison_string` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_قائمة_موستس` | `stix2validator.v21.musts.list_musts` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_كب_تشيك` | `stix2validator.v21.musts.cpe_check` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_كومبار` | `stix2validator.v21.musts.compare` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_لانجواج` | `stix2validator.v21.musts.language` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_لانجواج_كونتينتس` | `stix2validator.v21.musts.language_contents` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_ماركينج_سيليكتور_سينتاكس` | `stix2validator.v21.musts.marking_selector_syntax` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_وبجيكت_ماركينج_سيركولار_ريفس` | `stix2validator.v21.musts.object_marking_circular_refs` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_وبسيرفابل_وبجيكت_ريفيرينسيس_هيلبير` | `stix2validator.v21.musts.observable_object_references_helper` | دالة |
| `ستيكس_2_فاليداتور_ف_21_موستس_ويد_فيرسيون_تشيك` | `stix2validator.v21.musts.uuid_version_check` | دالة |
| `ستيكس_2_فاليداتور_ف_21_يرورس_JSON_خطأ` | `stix2validator.v21.errors.JSONError` | دالة |
| `ستيكس_2_فاليداتور_ف_21_ينتيروب_ينتيروب_كريتيد_حسب_ريف` | `stix2validator.v21.interop.interop_created_by_ref` | دالة |
| `ستيكس_2_فاليداتور_ف_21_ينومس_بروتوكولس` | `stix2validator.v21.enums.protocols` | دالة |
| `ستيكس_2_فاليداتور_ف_21_ينومس_حرف_سيتس` | `stix2validator.v21.enums.char_sets` | دالة |
| `ستيكس_2_فاليداتور_ف_21_ينومس_ميديا_أنواع` | `stix2validator.v21.enums.media_types` | دالة |
| `ستيكس_2_فاليداتور_ف_21_ينومس_يبفيكس` | `stix2validator.v21.enums.ipfix` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس` | `stix2validator.validator.BaseResults` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس_اس_جسون` | `stix2validator.validator.BaseResults.as_json` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس_اس_قاموس` | `stix2validator.validator.BaseResults.as_dict` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_باتش_ستشيما` | `stix2validator.validator.patch_schema` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_جد_ستشيما` | `stix2validator.validator.find_schema` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_جد_فيرسيون` | `stix2validator.validator.find_version` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_جلب_جسون_فيليس` | `stix2validator.validator.get_json_files` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_حمّل_ستشيما` | `stix2validator.validator.load_schema` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_حمّل_فاليداتور` | `stix2validator.validator.load_validator` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_ريتريف_فروم_فيليسيستيم` | `stix2validator.validator.retrieve_from_filesystem` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_شغّل_فاليداتيون` | `stix2validator.validator.run_validation` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليدات` | `stix2validator.validator.validate` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليدات_بارسيد_جسون` | `stix2validator.validator.validate_parsed_json` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليدات_ملف` | `stix2validator.validator.validate_file` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليدات_نص` | `stix2validator.validator.validate_string` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليدات_ينستانك` | `stix2validator.validator.validate_instance` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليداتيون_خطأ_ريسولتس` | `stix2validator.validator.ValidationErrorResults` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فاليداتيون_خطأ_ريسولتس_اس_قاموس` | `stix2validator.validator.ValidationErrorResults.as_dict` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_فروم_وري_إلى_مسار` | `stix2validator.validator.from_uri_to_path` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_قائمة_جسون_فيليس` | `stix2validator.validator.list_json_files` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس` | `stix2validator.validator.FileValidationResults` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس_اس_قاموس` | `stix2validator.validator.FileValidationResults.as_dict` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس_سجل` | `stix2validator.validator.FileValidationResults.log` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_هل_جسون` | `stix2validator.validator.is_json` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_هل_يميل` | `stix2validator.validator.is_email` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس` | `stix2validator.validator.ObjectValidationResults` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس_اس_قاموس` | `stix2validator.validator.ObjectValidationResults.as_dict` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس_سجل` | `stix2validator.validator.ObjectValidationResults.log` | دالة |
| `ستيكس_2_فاليداتور_كوديس_جلب_كود` | `stix2validator.codes.get_code` | دالة |
| `ستيكس_2_فاليداتور_وتيل_بارس_ارجس` | `stix2validator.util.parse_args` | دالة |
| `ستيكس_2_فاليداتور_وتيل_سيبير_وبسيرفابل_تشيك` | `stix2validator.util.cyber_observable_check` | دالة |
| `ستيكس_2_فاليداتور_وتيل_فاليداتيون_خيارات` | `stix2validator.util.ValidationOptions` | دالة |
| `ستيكس_2_فاليداتور_وتيل_فاليداتيون_خيارات_ضبط_تشيك_كوديس` | `stix2validator.util.ValidationOptions.set_check_codes` | دالة |
| `ستيكس_2_فاليداتور_وتيل_نيولينيس_هيلب_فورماتير` | `stix2validator.util.NewlinesHelpFormatter` | دالة |
| `ستيكس_2_فاليداتور_وتيل_يملك_سيبير_وبسيرفابل_بيانات` | `stix2validator.util.has_cyber_observable_data` | دالة |
| `ستيكس_2_فاليداتور_يرورس_احذف_و` | `stix2validator.errors.remove_u` | دالة |
| `ستيكس_2_فاليداتور_يرورس_باتيرن_خطأ` | `stix2validator.errors.PatternError` | دالة |
| `ستيكس_2_فاليداتور_يرورس_بريتي_خطأ` | `stix2validator.errors.pretty_error` | دالة |
| `ستيكس_2_فاليداتور_يرورس_ستشيما_خطأ` | `stix2validator.errors.SchemaError` | دالة |
| `ستيكس_2_فاليداتور_يرورس_ستشيما_خطأ_اس_قاموس` | `stix2validator.errors.SchemaError.as_dict` | دالة |
| `ستيكس_2_فاليداتور_يرورس_ستشيما_ينفاليد_خطأ` | `stix2validator.errors.SchemaInvalidError` | دالة |
| `ستيكس_2_فاليداتور_يرورس_فاليداتيون_خطأ` | `stix2validator.errors.ValidationError` | دالة |
| `ستيكس_2_فاليداتور_يرورس_نو_JSON_ملف_فاوند_خطأ` | `stix2validator.errors.NoJSONFileFoundError` | دالة |
| `ستيكس_2_فاليداتور_فاليداتور_افتراضي_VER` | `stix2validator.validator.DEFAULT_VER` | ثابت |
| `ستيكس_2_فاليداتور_كوديس_EXIT_ستشيما_ينفاليد` | `stix2validator.codes.EXIT_SCHEMA_INVALID` | ثابت |
| `ستيكس_2_فاليداتور_كوديس_EXIT_سوكسيس` | `stix2validator.codes.EXIT_SUCCESS` | ثابت |
| `ستيكس_2_فاليداتور_كوديس_EXIT_فاليداتيون_ERROR` | `stix2validator.codes.EXIT_VALIDATION_ERROR` | ثابت |
| `ستيكس_2_فاليداتور_كوديس_EXIT_فيلور` | `stix2validator.codes.EXIT_FAILURE` | ثابت |
| `ستيكس_2_فاليداتور_وتيل_CODES_TABLE` | `stix2validator.util.CODES_TABLE` | ثابت |
| `ستيكس_2_فاليداتور_وتيل_افتراضي_VER` | `stix2validator.util.DEFAULT_VER` | ثابت |
