"""مولّد تلقائياً — مكتبة stix2_validator لـ APL.

مكتبة stix2validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stix2validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STIX2_VALIDATOR_FUNCS = {
    "ستيكس_2_فاليداتور_اوتبوت_برينت_ريسولتس": "stix2validator.output.print_results",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_ريسولتس_هيدير": "stix2validator.output.print_results_header",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_ستشيما_ريسولتس": "stix2validator.output.print_schema_results",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_فاتال_ريسولتس": "stix2validator.output.print_fatal_results",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_ليفيل": "stix2validator.output.print_level",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_ملف_ريسولتس": "stix2validator.output.print_file_results",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_هوريزونتال_رول": "stix2validator.output.print_horizontal_rule",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_وارنينج_ريسولتس": "stix2validator.output.print_warning_results",
    "ستيكس_2_فاليداتور_اوتبوت_برينت_وبجيكت_ريسولتس": "stix2validator.output.print_object_results",
    "ستيكس_2_فاليداتور_اوتبوت_خطأ": "stix2validator.output.error",
    "ستيكس_2_فاليداتور_اوتبوت_ضبط_سيلينت": "stix2validator.output.set_silent",
    "ستيكس_2_فاليداتور_اوتبوت_ضبط_ليفيل": "stix2validator.output.set_level",
    "ستيكس_2_فاليداتور_اوتبوت_معلومات": "stix2validator.output.info",
    "ستيكس_2_فاليداتور_سكريبتس_ستيكس_2_فاليداتور_مين": "stix2validator.scripts.stix2_validator.main",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_أنواع_صارم": "stix2validator.v20.shoulds.types_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_افتح_فوكاب_قيم": "stix2validator.v20.shoulds.open_vocab_values",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_بروبيرتيس_صارم": "stix2validator.v20.shoulds.properties_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_تشيك_فوكاب": "stix2validator.v20.shoulds.check_vocab",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_تيست_قاموس_مفاتيح": "stix2validator.v20.shoulds.test_dict_keys",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_دوبليكات_يدس": "stix2validator.v20.shoulds.duplicate_ids",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_ريلاتيونشيبس_صارم": "stix2validator.v20.shoulds.relationships_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فاليد_هاش_قيمة": "stix2validator.v20.shoulds.valid_hash_value",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_اتاك_ريساورك_ليفيل": "stix2validator.v20.shoulds.vocab_attack_resource_level",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_اتاك_موتيفاتيون": "stix2validator.v20.shoulds.vocab_attack_motivation",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_تول_لابيل": "stix2validator.v20.shoulds.vocab_tool_label",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_رول": "stix2validator.v20.shoulds.vocab_threat_actor_role",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_سوفيستيكاتيون_ليفيل": "stix2validator.v20.shoulds.vocab_threat_actor_sophistication_level",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ثريت_اكتور_لابيل": "stix2validator.v20.shoulds.vocab_threat_actor_label",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ريبورت_لابيل": "stix2validator.v20.shoulds.vocab_report_label",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ماركينج_ديفينيتيون": "stix2validator.v20.shoulds.vocab_marking_definition",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_مالوار_لابيل": "stix2validator.v20.shoulds.vocab_malware_label",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_يدينتيتي_كلاس": "stix2validator.v20.shoulds.vocab_identity_class",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_يندوستري_سيكتور": "stix2validator.v20.shoulds.vocab_industry_sector",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_فوكاب_ينديكاتور_لابيل": "stix2validator.v20.shoulds.vocab_indicator_label",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_قائمة_شاولدس": "stix2validator.v20.shoulds.list_shoulds",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بروبيرتي_بريفيكس_صارم": "stix2validator.v20.shoulds.custom_property_prefix_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بروبيرتي_بريفيكس_لاكس": "stix2validator.v20.shoulds.custom_property_prefix_lax",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بريفيكس_صارم": "stix2validator.v20.shoulds.custom_prefix_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_بريفيكس_لاكس": "stix2validator.v20.shoulds.custom_prefix_lax",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_وبجيكت_بريفيكس_صارم": "stix2validator.v20.shoulds.custom_object_prefix_strict",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كوستوم_وبجيكت_بريفيكس_لاكس": "stix2validator.v20.shoulds.custom_object_prefix_lax",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_كيل_سلسلة_فاس_ناميس": "stix2validator.v20.shoulds.kill_chain_phase_names",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_يكستريف_هاشيس": "stix2validator.v20.shoulds.extref_hashes",
    "ستيكس_2_فاليداتور_ف_20_شاولدس_ينفورك_ريلاتيونشيب_ريفس": "stix2validator.v20.shoulds.enforce_relationship_refs",
    "ستيكس_2_فاليداتور_ف_20_موستس_باتيرنس": "stix2validator.v20.musts.patterns",
    "ستيكس_2_فاليداتور_ف_20_موستس_تاريخ_ووقت_فروم_نص": "stix2validator.v20.musts.datetime_from_str",
    "ستيكس_2_فاليداتور_ف_20_موستس_تشيك_وبسيرفابل_ريفس": "stix2validator.v20.musts.check_observable_refs",
    "ستيكس_2_فاليداتور_ف_20_موستس_تيميستامب": "stix2validator.v20.musts.timestamp",
    "ستيكس_2_فاليداتور_ف_20_موستس_تيميستامب_كومباريسون": "stix2validator.v20.musts.timestamp_comparison",
    "ستيكس_2_فاليداتور_ف_20_موستس_جرانولار_ماركينجس_سيركولار_ريفس": "stix2validator.v20.musts.granular_markings_circular_refs",
    "ستيكس_2_فاليداتور_ف_20_موستس_قائمة_موستس": "stix2validator.v20.musts.list_musts",
    "ستيكس_2_فاليداتور_ف_20_موستس_كومبار_تيميستامبس": "stix2validator.v20.musts.compare_timestamps",
    "ستيكس_2_فاليداتور_ف_20_موستس_ماركينج_سيليكتور_سينتاكس": "stix2validator.v20.musts.marking_selector_syntax",
    "ستيكس_2_فاليداتور_ف_20_موستس_وبجيكت_ماركينج_سيركولار_ريفس": "stix2validator.v20.musts.object_marking_circular_refs",
    "ستيكس_2_فاليداتور_ف_20_يرورس_JSON_خطأ": "stix2validator.v20.errors.JSONError",
    "ستيكس_2_فاليداتور_ف_20_ينومس_بروتوكولس": "stix2validator.v20.enums.protocols",
    "ستيكس_2_فاليداتور_ف_20_ينومس_حرف_سيتس": "stix2validator.v20.enums.char_sets",
    "ستيكس_2_فاليداتور_ف_20_ينومس_ميديا_أنواع": "stix2validator.v20.enums.media_types",
    "ستيكس_2_فاليداتور_ف_20_ينومس_يبفيكس": "stix2validator.v20.enums.ipfix",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_أنواع_صارم": "stix2validator.v21.shoulds.types_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_افتح_فوكاب_قيم": "stix2validator.v21.shoulds.open_vocab_values",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_بروبيرتيس_صارم": "stix2validator.v21.shoulds.properties_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_بروبيرتيس_صارم_هيلبير": "stix2validator.v21.shoulds.properties_strict_helper",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_تشيك_فوكاب": "stix2validator.v21.shoulds.check_vocab",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_تيست_قاموس_مفاتيح": "stix2validator.v21.shoulds.test_dict_keys",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_دوبليكات_يدس": "stix2validator.v21.shoulds.duplicate_ids",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_ديبريكاتيد_بروبيرتي_تشيك": "stix2validator.v21.shoulds.deprecated_property_check",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_ريلاتيونشيبس_صارم": "stix2validator.v21.shoulds.relationships_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فاليد_هاش_قيمة": "stix2validator.v21.shoulds.valid_hash_value",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_اتاك_ريساورك_ليفيل": "stix2validator.v21.shoulds.vocab_attack_resource_level",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_اتاك_موتيفاتيون": "stix2validator.v21.shoulds.vocab_attack_motivation",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_باتيرن_نوع": "stix2validator.v21.shoulds.vocab_pattern_type",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_بروسيسور_ارتشيتيكتور": "stix2validator.v21.shoulds.vocab_processor_architecture",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_تول_أنواع": "stix2validator.v21.shoulds.vocab_tool_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_أنواع": "stix2validator.v21.shoulds.vocab_threat_actor_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_رول": "stix2validator.v21.shoulds.vocab_threat_actor_role",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ثريت_اكتور_سوفيستيكاتيون_ليفيل": "stix2validator.v21.shoulds.vocab_threat_actor_sophistication_level",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_جراوبينج_كونتيكست": "stix2validator.v21.shoulds.vocab_grouping_context",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ريبورت_أنواع": "stix2validator.v21.shoulds.vocab_report_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ريجيون": "stix2validator.v21.shoulds.vocab_region",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ماركينج_ديفينيتيون": "stix2validator.v21.shoulds.vocab_marking_definition",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_أنواع": "stix2validator.v21.shoulds.vocab_malware_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_كابابيليتيس": "stix2validator.v21.shoulds.vocab_malware_capabilities",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_مالوار_نتيجة": "stix2validator.v21.shoulds.vocab_malware_result",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يدينتيتي_كلاس": "stix2validator.v21.shoulds.vocab_identity_class",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يمبليمينتاتيون_لانجواجيس": "stix2validator.v21.shoulds.vocab_implementation_languages",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_يندوستري_سيكتور": "stix2validator.v21.shoulds.vocab_industry_sector",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ينديكاتور_أنواع": "stix2validator.v21.shoulds.vocab_indicator_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_فوكاب_ينفراستروكتور_أنواع": "stix2validator.v21.shoulds.vocab_infrastructure_types",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_قائمة_شاولدس": "stix2validator.v21.shoulds.list_shoulds",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كاونتريس": "stix2validator.v21.shoulds.countries",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي": "stix2validator.v21.shoulds.custom_property",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي_بريفيكس_صارم": "stix2validator.v21.shoulds.custom_property_prefix_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بروبيرتي_بريفيكس_لاكس": "stix2validator.v21.shoulds.custom_property_prefix_lax",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بريفيكس_صارم": "stix2validator.v21.shoulds.custom_prefix_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_بريفيكس_لاكس": "stix2validator.v21.shoulds.custom_prefix_lax",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_ماركينج_ديفينيتيون": "stix2validator.v21.shoulds.custom_marking_definition",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت": "stix2validator.v21.shoulds.custom_object",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت_بريفيكس_صارم": "stix2validator.v21.shoulds.custom_object_prefix_strict",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كوستوم_وبجيكت_بريفيكس_لاكس": "stix2validator.v21.shoulds.custom_object_prefix_lax",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_كيل_سلسلة_فاس_ناميس": "stix2validator.v21.shoulds.kill_chain_phase_names",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_مالوار_اناليسيس_ضرب": "stix2validator.v21.shoulds.malware_analysis_product",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_ويد_تشيك": "stix2validator.v21.shoulds.uuid_check",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_يكستريف_هاشيس": "stix2validator.v21.shoulds.extref_hashes",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيون_بروبيرتيس": "stix2validator.v21.shoulds.extension_properties",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيون_ديسكريبتيون": "stix2validator.v21.shoulds.extension_description",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_يكستينسيونس_وس": "stix2validator.v21.shoulds.extensions_use",
    "ستيكس_2_فاليداتور_ف_21_شاولدس_ينديكاتور_بروبيرتي_تشيك": "stix2validator.v21.shoulds.indicator_property_check",
    "ستيكس_2_فاليداتور_ف_21_موستس_باتيرنس": "stix2validator.v21.musts.patterns",
    "ستيكس_2_فاليداتور_ف_21_موستس_بروسيس": "stix2validator.v21.musts.process",
    "ستيكس_2_فاليداتور_ف_21_موستس_تاريخ_ووقت_فروم_نص": "stix2validator.v21.musts.datetime_from_str",
    "ستيكس_2_فاليداتور_ف_21_موستس_تشيك_وبسيرفابل_ريفس": "stix2validator.v21.musts.check_observable_refs",
    "ستيكس_2_فاليداتور_ف_21_موستس_تيميستامب": "stix2validator.v21.musts.timestamp",
    "ستيكس_2_فاليداتور_ف_21_موستس_تيميستامب_كومبار": "stix2validator.v21.musts.timestamp_compare",
    "ستيكس_2_فاليداتور_ف_21_موستس_جرانولار_ماركينجس_سيركولار_ريفس": "stix2validator.v21.musts.granular_markings_circular_refs",
    "ستيكس_2_فاليداتور_ف_21_موستس_جلب_كومباريسون_نص": "stix2validator.v21.musts.get_comparison_string",
    "ستيكس_2_فاليداتور_ف_21_موستس_قائمة_موستس": "stix2validator.v21.musts.list_musts",
    "ستيكس_2_فاليداتور_ف_21_موستس_كب_تشيك": "stix2validator.v21.musts.cpe_check",
    "ستيكس_2_فاليداتور_ف_21_موستس_كومبار": "stix2validator.v21.musts.compare",
    "ستيكس_2_فاليداتور_ف_21_موستس_لانجواج": "stix2validator.v21.musts.language",
    "ستيكس_2_فاليداتور_ف_21_موستس_لانجواج_كونتينتس": "stix2validator.v21.musts.language_contents",
    "ستيكس_2_فاليداتور_ف_21_موستس_ماركينج_سيليكتور_سينتاكس": "stix2validator.v21.musts.marking_selector_syntax",
    "ستيكس_2_فاليداتور_ف_21_موستس_وبجيكت_ماركينج_سيركولار_ريفس": "stix2validator.v21.musts.object_marking_circular_refs",
    "ستيكس_2_فاليداتور_ف_21_موستس_وبسيرفابل_وبجيكت_ريفيرينسيس_هيلبير": "stix2validator.v21.musts.observable_object_references_helper",
    "ستيكس_2_فاليداتور_ف_21_موستس_ويد_فيرسيون_تشيك": "stix2validator.v21.musts.uuid_version_check",
    "ستيكس_2_فاليداتور_ف_21_يرورس_JSON_خطأ": "stix2validator.v21.errors.JSONError",
    "ستيكس_2_فاليداتور_ف_21_ينتيروب_ينتيروب_كريتيد_حسب_ريف": "stix2validator.v21.interop.interop_created_by_ref",
    "ستيكس_2_فاليداتور_ف_21_ينومس_بروتوكولس": "stix2validator.v21.enums.protocols",
    "ستيكس_2_فاليداتور_ف_21_ينومس_حرف_سيتس": "stix2validator.v21.enums.char_sets",
    "ستيكس_2_فاليداتور_ف_21_ينومس_ميديا_أنواع": "stix2validator.v21.enums.media_types",
    "ستيكس_2_فاليداتور_ف_21_ينومس_يبفيكس": "stix2validator.v21.enums.ipfix",
    "ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس": "stix2validator.validator.BaseResults",
    "ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس_اس_جسون": "stix2validator.validator.BaseResults.as_json",
    "ستيكس_2_فاليداتور_فاليداتور_أساس_ريسولتس_اس_قاموس": "stix2validator.validator.BaseResults.as_dict",
    "ستيكس_2_فاليداتور_فاليداتور_باتش_ستشيما": "stix2validator.validator.patch_schema",
    "ستيكس_2_فاليداتور_فاليداتور_جد_ستشيما": "stix2validator.validator.find_schema",
    "ستيكس_2_فاليداتور_فاليداتور_جد_فيرسيون": "stix2validator.validator.find_version",
    "ستيكس_2_فاليداتور_فاليداتور_جلب_جسون_فيليس": "stix2validator.validator.get_json_files",
    "ستيكس_2_فاليداتور_فاليداتور_حمّل_ستشيما": "stix2validator.validator.load_schema",
    "ستيكس_2_فاليداتور_فاليداتور_حمّل_فاليداتور": "stix2validator.validator.load_validator",
    "ستيكس_2_فاليداتور_فاليداتور_ريتريف_فروم_فيليسيستيم": "stix2validator.validator.retrieve_from_filesystem",
    "ستيكس_2_فاليداتور_فاليداتور_شغّل_فاليداتيون": "stix2validator.validator.run_validation",
    "ستيكس_2_فاليداتور_فاليداتور_فاليدات": "stix2validator.validator.validate",
    "ستيكس_2_فاليداتور_فاليداتور_فاليدات_بارسيد_جسون": "stix2validator.validator.validate_parsed_json",
    "ستيكس_2_فاليداتور_فاليداتور_فاليدات_ملف": "stix2validator.validator.validate_file",
    "ستيكس_2_فاليداتور_فاليداتور_فاليدات_نص": "stix2validator.validator.validate_string",
    "ستيكس_2_فاليداتور_فاليداتور_فاليدات_ينستانك": "stix2validator.validator.validate_instance",
    "ستيكس_2_فاليداتور_فاليداتور_فاليداتيون_خطأ_ريسولتس": "stix2validator.validator.ValidationErrorResults",
    "ستيكس_2_فاليداتور_فاليداتور_فاليداتيون_خطأ_ريسولتس_اس_قاموس": "stix2validator.validator.ValidationErrorResults.as_dict",
    "ستيكس_2_فاليداتور_فاليداتور_فروم_وري_إلى_مسار": "stix2validator.validator.from_uri_to_path",
    "ستيكس_2_فاليداتور_فاليداتور_قائمة_جسون_فيليس": "stix2validator.validator.list_json_files",
    "ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس": "stix2validator.validator.FileValidationResults",
    "ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس_اس_قاموس": "stix2validator.validator.FileValidationResults.as_dict",
    "ستيكس_2_فاليداتور_فاليداتور_ملف_فاليداتيون_ريسولتس_سجل": "stix2validator.validator.FileValidationResults.log",
    "ستيكس_2_فاليداتور_فاليداتور_هل_جسون": "stix2validator.validator.is_json",
    "ستيكس_2_فاليداتور_فاليداتور_هل_يميل": "stix2validator.validator.is_email",
    "ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس": "stix2validator.validator.ObjectValidationResults",
    "ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس_اس_قاموس": "stix2validator.validator.ObjectValidationResults.as_dict",
    "ستيكس_2_فاليداتور_فاليداتور_وبجيكت_فاليداتيون_ريسولتس_سجل": "stix2validator.validator.ObjectValidationResults.log",
    "ستيكس_2_فاليداتور_كوديس_جلب_كود": "stix2validator.codes.get_code",
    "ستيكس_2_فاليداتور_وتيل_بارس_ارجس": "stix2validator.util.parse_args",
    "ستيكس_2_فاليداتور_وتيل_سيبير_وبسيرفابل_تشيك": "stix2validator.util.cyber_observable_check",
    "ستيكس_2_فاليداتور_وتيل_فاليداتيون_خيارات": "stix2validator.util.ValidationOptions",
    "ستيكس_2_فاليداتور_وتيل_فاليداتيون_خيارات_ضبط_تشيك_كوديس": "stix2validator.util.ValidationOptions.set_check_codes",
    "ستيكس_2_فاليداتور_وتيل_نيولينيس_هيلب_فورماتير": "stix2validator.util.NewlinesHelpFormatter",
    "ستيكس_2_فاليداتور_وتيل_يملك_سيبير_وبسيرفابل_بيانات": "stix2validator.util.has_cyber_observable_data",
    "ستيكس_2_فاليداتور_يرورس_احذف_و": "stix2validator.errors.remove_u",
    "ستيكس_2_فاليداتور_يرورس_باتيرن_خطأ": "stix2validator.errors.PatternError",
    "ستيكس_2_فاليداتور_يرورس_بريتي_خطأ": "stix2validator.errors.pretty_error",
    "ستيكس_2_فاليداتور_يرورس_ستشيما_خطأ": "stix2validator.errors.SchemaError",
    "ستيكس_2_فاليداتور_يرورس_ستشيما_خطأ_اس_قاموس": "stix2validator.errors.SchemaError.as_dict",
    "ستيكس_2_فاليداتور_يرورس_ستشيما_ينفاليد_خطأ": "stix2validator.errors.SchemaInvalidError",
    "ستيكس_2_فاليداتور_يرورس_فاليداتيون_خطأ": "stix2validator.errors.ValidationError",
    "ستيكس_2_فاليداتور_يرورس_نو_JSON_ملف_فاوند_خطأ": "stix2validator.errors.NoJSONFileFoundError",
}

STIX2_VALIDATOR_CONSTS = {
    "ستيكس_2_فاليداتور_فاليداتور_افتراضي_VER": "stix2validator.validator.DEFAULT_VER",
    "ستيكس_2_فاليداتور_كوديس_EXIT_ستشيما_ينفاليد": "stix2validator.codes.EXIT_SCHEMA_INVALID",
    "ستيكس_2_فاليداتور_كوديس_EXIT_سوكسيس": "stix2validator.codes.EXIT_SUCCESS",
    "ستيكس_2_فاليداتور_كوديس_EXIT_فاليداتيون_ERROR": "stix2validator.codes.EXIT_VALIDATION_ERROR",
    "ستيكس_2_فاليداتور_كوديس_EXIT_فيلور": "stix2validator.codes.EXIT_FAILURE",
    "ستيكس_2_فاليداتور_وتيل_CODES_TABLE": "stix2validator.util.CODES_TABLE",
    "ستيكس_2_فاليداتور_وتيل_افتراضي_VER": "stix2validator.util.DEFAULT_VER",
}

IMPORT_MODULES = ['stix2validator', 'stix2validator.codes', 'stix2validator.errors', 'stix2validator.output', 'stix2validator.scripts.stix2_validator', 'stix2validator.util', 'stix2validator.v20.enums', 'stix2validator.v20.errors', 'stix2validator.v20.musts', 'stix2validator.v20.shoulds', 'stix2validator.v21.enums', 'stix2validator.v21.errors', 'stix2validator.v21.interop', 'stix2validator.v21.musts', 'stix2validator.v21.shoulds', 'stix2validator.validator']
IMPORT_CHECK = r"(?<![\w.])(?:stix2validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STIX2_VALIDATOR_HELP = [
    "# stix2_validator - مكتبة stix2validator للغة APL",
]

_STIX2_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stix2_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STIX2_VALIDATOR_CONSTS:
        return STIX2_VALIDATOR_CONSTS[word]
    if word in STIX2_VALIDATOR_FUNCS:
        return STIX2_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STIX2_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STIX2_VALIDATOR_TOKEN.sub(_stix2_validator_replace, text)
