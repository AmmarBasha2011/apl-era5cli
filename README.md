# مكتبة era5cli للغة APL

مكتبة era5cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `era5cli`.

## التثبيت

```
عمار مكتبة تحميل era5cli
```

أو من داخل مشروعك:

```apl
استورد era5cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `era5cli`، فلازم تكون متسطبة:

```
pip install era5cli
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 28، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `إيرا_5_ارجس_إعداد_أضف_إعداد_ارجس` | `era5cli.args.config.add_config_args` | دالة |
| `إيرا_5_ارجس_إعداد_شغّل_إعداد` | `era5cli.args.config.run_config` | دالة |
| `إيرا_5_ارجس_إعداد_ينبوت_خطأ` | `era5cli.args.config.InputError` | دالة |
| `إيرا_5_ارجس_بيريودس_أضف_بيريود_ارجس` | `era5cli.args.periods.add_period_args` | دالة |
| `إيرا_5_ارجس_بيريودس_ضبط_بيريود_ارجس` | `era5cli.args.periods.set_period_args` | دالة |
| `إيرا_5_ارجس_كومون_أضف_كومون_ارجس` | `era5cli.args.common.add_common_args` | دالة |
| `إيرا_5_ارجس_كومون_كونستروكت_سنة_قائمة` | `era5cli.args.common.construct_year_list` | دالة |
| `إيرا_5_ارجس_معلومات_أضف_معلومات_ارجس` | `era5cli.args.info.add_info_args` | دالة |
| `إيرا_5_ارجس_معلومات_شغّل_معلومات` | `era5cli.args.info.run_info` | دالة |
| `إيرا_5_فيتش_فيتش` | `era5cli.fetch.Fetch` | دالة |
| `إيرا_5_فيتش_فيتش_فيتش` | `era5cli.fetch.Fetch.fetch` | دالة |
| `إيرا_5_كلي_مين` | `era5cli.cli.main` | دالة |
| `إيرا_5_معلومات_معلومات` | `era5cli.info.Info` | دالة |
| `إيرا_5_معلومات_معلومات_فارس` | `era5cli.info.Info.vars` | دالة |
| `إيرا_5_معلومات_معلومات_قائمة` | `era5cli.info.Info.list` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_اكتب_يرا_5_كلي_إعداد` | `era5cli.key_management.write_era5cli_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_تشيك_يرا_5_كلي_إعداد` | `era5cli.key_management.check_era5cli_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_حمّل_كدسابي_إعداد` | `era5cli.key_management.load_cdsapi_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_حمّل_يرا_5_كلي_إعداد` | `era5cli.key_management.load_era5cli_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_ضبط_إعداد` | `era5cli.key_management.set_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_فاليد_كدسابي_إعداد` | `era5cli.key_management.valid_cdsapi_config` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_محاولة_كدس_لوجين` | `era5cli.key_management.attempt_cds_login` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_ينفاليد_ريكويست_خطأ` | `era5cli.key_management.InvalidRequestError` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_ينفاليد_لوجين_خطأ` | `era5cli.key_management.InvalidLoginError` | دالة |
| `إيرا_5_وتيلس_ألحق_هيستوري` | `era5cli.utils.append_history` | دالة |
| `إيرا_5_وتيلس_اسيرت_اوتبوتفيليس_نوت_يكسيست` | `era5cli.utils.assert_outputfiles_not_exist` | دالة |
| `إيرا_5_وتيلس_برينت_مولتيكولومن` | `era5cli.utils.print_multicolumn` | دالة |
| `إيرا_5_وتيلس_سترتوبول` | `era5cli.utils.strtobool` | دالة |
| `إيرا_5_مفتاح_ماناجيمينت_AUTH_ERR_MSG` | `era5cli.key_management.AUTH_ERR_MSG` | ثابت |
| `إيرا_5_مفتاح_ماناجيمينت_NO_DATA_ERR_MSG` | `era5cli.key_management.NO_DATA_ERR_MSG` | ثابت |
| `إيرا_5_مفتاح_ماناجيمينت_افتراضي_CDS_URL` | `era5cli.key_management.DEFAULT_CDS_URL` | ثابت |
