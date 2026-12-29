Last updated: 2026-12-04

# مكتبة mohawk للغة APL

مكتبة mohawk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mohawk`.

## التثبيت

```
عمار مكتبة تحميل mohawk
```

أو من داخل مشروعك:

```apl
استورد mohawk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mohawk`، فلازم تكون متسطبة:

```
pip install mohawk
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 39، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موهاوك_أساس_ريساورك` | `mohawk.base.Resource` | دالة |
| `موهاوك_أساس_ريساورك_بارس_ورل` | `mohawk.base.Resource.parse_url` | دالة |
| `موهاوك_أساس_ريساورك_جين_كونتينت_هاش` | `mohawk.base.Resource.gen_content_hash` | دالة |
| `موهاوك_أساس_هاوك_اوثوريتي` | `mohawk.base.HawkAuthority` | دالة |
| `موهاوك_أساس_هاوك_يمبتي_قيمة` | `mohawk.base.HawkEmptyValue` | دالة |
| `موهاوك_بيويت_بارس_بيويت` | `mohawk.bewit.parse_bewit` | دالة |
| `موهاوك_بيويت_بيويتوبل` | `mohawk.bewit.bewittuple` | دالة |
| `موهاوك_بيويت_تشيك_بيويت` | `mohawk.bewit.check_bewit` | دالة |
| `موهاوك_بيويت_جلب_بيويت` | `mohawk.bewit.get_bewit` | دالة |
| `موهاوك_بيويت_ستريب_بيويت` | `mohawk.bewit.strip_bewit` | دالة |
| `موهاوك_ريسيفير_ريسيفير` | `mohawk.receiver.Receiver` | دالة |
| `موهاوك_ريسيفير_ريسيفير_ريسبوند` | `mohawk.receiver.Receiver.respond` | دالة |
| `موهاوك_سيندير_سيندير` | `mohawk.sender.Sender` | دالة |
| `موهاوك_سيندير_سيندير_اكسيبت_ريسبونس` | `mohawk.sender.Sender.accept_response` | دالة |
| `موهاوك_سيندير_سيندير_ريكونفيجور` | `mohawk.sender.Sender.reconfigure` | دالة |
| `موهاوك_وتيل_بارس_اوثوريزاتيون_هيدير` | `mohawk.util.parse_authorization_header` | دالة |
| `موهاوك_وتيل_بارس_كونتينت_نوع` | `mohawk.util.parse_content_type` | دالة |
| `موهاوك_وتيل_بريبار_هيدير_فال` | `mohawk.util.prepare_header_val` | دالة |
| `موهاوك_وتيل_سترينجس_طابق` | `mohawk.util.strings_match` | دالة |
| `موهاوك_وتيل_عشوائي_نص` | `mohawk.util.random_string` | دالة |
| `موهاوك_وتيل_فاليدات_كريدينتيالس` | `mohawk.util.validate_credentials` | دالة |
| `موهاوك_وتيل_فاليدات_هيدير_اتر` | `mohawk.util.validate_header_attr` | دالة |
| `موهاوك_وتيل_كالكولات_بيلود_هاش` | `mohawk.util.calculate_payload_hash` | دالة |
| `موهاوك_وتيل_كالكولات_تس_ماك` | `mohawk.util.calculate_ts_mac` | دالة |
| `موهاوك_وتيل_كالكولات_ماك` | `mohawk.util.calculate_mac` | دالة |
| `موهاوك_وتيل_نورماليز_نص` | `mohawk.util.normalize_string` | دالة |
| `موهاوك_وتيل_نورماليز_هيدير_اتر` | `mohawk.util.normalize_header_attr` | دالة |
| `موهاوك_وتيل_وتك_نو` | `mohawk.util.utc_now` | دالة |
| `موهاوك_يكسك_الريدي_بروسيسيد` | `mohawk.exc.AlreadyProcessed` | دالة |
| `موهاوك_يكسك_باد_هيدير_قيمة` | `mohawk.exc.BadHeaderValue` | دالة |
| `موهاوك_يكسك_توكين_منتهي` | `mohawk.exc.TokenExpired` | دالة |
| `موهاوك_يكسك_كريدينتيالس_لوكوب_خطأ` | `mohawk.exc.CredentialsLookupError` | دالة |
| `موهاوك_يكسك_ماك_ميسماتش` | `mohawk.exc.MacMismatch` | دالة |
| `موهاوك_يكسك_ميس_كومبوتيد_كونتينت_هاش` | `mohawk.exc.MisComputedContentHash` | دالة |
| `موهاوك_يكسك_ميسينج_اوثوريزاتيون` | `mohawk.exc.MissingAuthorization` | دالة |
| `موهاوك_يكسك_ميسينج_كونتينت` | `mohawk.exc.MissingContent` | دالة |
| `موهاوك_يكسك_هاوك_فيل` | `mohawk.exc.HawkFail` | دالة |
| `موهاوك_يكسك_ينفاليد_بيويت` | `mohawk.exc.InvalidBewit` | دالة |
| `موهاوك_يكسك_ينفاليد_كريدينتيالس` | `mohawk.exc.InvalidCredentials` | دالة |
| `موهاوك_وتيل_HAWK_VER` | `mohawk.util.HAWK_VER` | ثابت |
| `موهاوك_وتيل_MAX_طول` | `mohawk.util.MAX_LENGTH` | ثابت |
