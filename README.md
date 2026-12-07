# مكتبة libconf للغة APL

مكتبة libconf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `libconf`.

## التثبيت

```
عمار مكتبة تحميل libconf
```

أو من داخل مشروعك:

```apl
استورد libconf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `libconf`، فلازم تكون متسطبة:

```
pip install libconf
```

## الكلمات اللي بتضيفها

**58 عنصراً عربياً** (الدوال: 56، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ليبكونف_إعداد_بارس_خطأ` | `libconf.ConfigParseError` | دالة |
| `ليبكونف_إعداد_سيرياليز_خطأ` | `libconf.ConfigSerializeError` | دالة |
| `ليبكونف_اتر_قاموس` | `libconf.AttrDict` | دالة |
| `ليبكونف_بارسير` | `libconf.Parser` | دالة |
| `ليبكونف_بارسير_اري` | `libconf.Parser.array` | دالة |
| `ليبكونف_بارسير_بارس` | `libconf.Parser.parse` | دالة |
| `ليبكونف_بارسير_بولين` | `libconf.Parser.boolean` | دالة |
| `ليبكونف_بارسير_جمّع` | `libconf.Parser.group` | دالة |
| `ليبكونف_بارسير_سكالار_قيمة` | `libconf.Parser.scalar_value` | دالة |
| `ليبكونف_بارسير_سكالار_قيمة_قائمة_ور_يمبتي` | `libconf.Parser.scalar_value_list_or_empty` | دالة |
| `ليبكونف_بارسير_سيتينج` | `libconf.Parser.setting` | دالة |
| `ليبكونف_بارسير_سيتينج_قائمة_ور_يمبتي` | `libconf.Parser.setting_list_or_empty` | دالة |
| `ليبكونف_بارسير_عشري` | `libconf.Parser.float` | دالة |
| `ليبكونف_بارسير_قائمة` | `libconf.Parser.list` | دالة |
| `ليبكونف_بارسير_قيمة` | `libconf.Parser.value` | دالة |
| `ليبكونف_بارسير_قيمة_قائمة_ور_يمبتي` | `libconf.Parser.value_list_or_empty` | دالة |
| `ليبكونف_بارسير_كونفيجوراتيون` | `libconf.Parser.configuration` | دالة |
| `ليبكونف_بارسير_نص` | `libconf.Parser.string` | دالة |
| `ليبكونف_بارسير_هيكس` | `libconf.Parser.hex` | دالة |
| `ليبكونف_بارسير_هيكس_64` | `libconf.Parser.hex64` | دالة |
| `ليبكونف_بارسير_ينتيجير` | `libconf.Parser.integer` | دالة |
| `ليبكونف_بارسير_ينتيجير_64` | `libconf.Parser.integer64` | دالة |
| `ليبكونف_توكين` | `libconf.Token` | دالة |
| `ليبكونف_توكين_تدفق` | `libconf.TokenStream` | دالة |
| `ليبكونف_توكين_تدفق_اطّلع` | `libconf.TokenStream.peek` | دالة |
| `ليبكونف_توكين_تدفق_اكسيبت` | `libconf.TokenStream.accept` | دالة |
| `ليبكونف_توكين_تدفق_خطأ` | `libconf.TokenStream.error` | دالة |
| `ليبكونف_توكين_تدفق_فروم_ملف` | `libconf.TokenStream.from_file` | دالة |
| `ليبكونف_توكين_تدفق_فينيشيد` | `libconf.TokenStream.finished` | دالة |
| `ليبكونف_توكين_تدفق_يكسبيكت` | `libconf.TokenStream.expect` | دالة |
| `ليبكونف_توكينيزير` | `libconf.Tokenizer` | دالة |
| `ليبكونف_توكينيزير_توكينيز` | `libconf.Tokenizer.tokenize` | دالة |
| `ليبكونف_جلب_اري_قيمة_دتيب` | `libconf.get_array_value_dtype` | دالة |
| `ليبكونف_جلب_فرّغ_نوع` | `libconf.get_dump_type` | دالة |
| `ليبكونف_حمّل` | `libconf.load` | دالة |
| `ليبكونف_دومبس` | `libconf.dumps` | دالة |
| `ليبكونف_ديكود_يسكابيس` | `libconf.decode_escapes` | دالة |
| `ليبكونف_صحيح_توكين` | `libconf.IntToken` | دالة |
| `ليبكونف_فرّغ` | `libconf.dump` | دالة |
| `ليبكونف_فرّغ_صحيح` | `libconf.dump_int` | دالة |
| `ليبكونف_فرّغ_قاموس` | `libconf.dump_dict` | دالة |
| `ليبكونف_فرّغ_قيمة` | `libconf.dump_value` | دالة |
| `ليبكونف_فرّغ_كوليكتيون` | `libconf.dump_collection` | دالة |
| `ليبكونف_فرّغ_نص` | `libconf.dump_string` | دالة |
| `ليبكونف_فلت_توكين` | `libconf.FltToken` | دالة |
| `ليبكونف_كومبيل_ريجيكسيس` | `libconf.compile_regexes` | دالة |
| `ليبكونف_لودس` | `libconf.loads` | دالة |
| `ليبكونف_ليبكونف_اري` | `libconf.LibconfArray` | دالة |
| `ليبكونف_ليبكونف_صحيح_64` | `libconf.LibconfInt64` | دالة |
| `ليبكونف_ليبكونف_قائمة` | `libconf.LibconfList` | دالة |
| `ليبكونف_منطقي_توكين` | `libconf.BoolToken` | دالة |
| `ليبكونف_مين` | `libconf.main` | دالة |
| `ليبكونف_نص_توكين` | `libconf.StrToken` | دالة |
| `ليبكونف_هل_لونج_صحيح` | `libconf.is_long_int` | دالة |
| `ليبكونف_يستر` | `libconf.isstr` | دالة |
| `ليبكونف_يسينت` | `libconf.isint` | دالة |
| `ليبكونف_SMALL_INT_MAX` | `libconf.SMALL_INT_MAX` | ثابت |
| `ليبكونف_SMALL_INT_MIN` | `libconf.SMALL_INT_MIN` | ثابت |
