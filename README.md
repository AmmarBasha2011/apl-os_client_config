# مكتبة os_client_config للغة APL

مكتبة os_client_config للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `os_client_config`.

## التثبيت

```
عمار مكتبة تحميل os_client_config
```

أو من داخل مشروعك:

```apl
استورد os_client_config
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `os_client_config`، فلازم تكون متسطبة:

```
pip install os-client-config
```

## الكلمات اللي بتضيفها

**29 عنصراً عربياً** (الدوال: 23، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد` | `os_client_config.config.OpenStackConfig` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_أقصى_اج` | `os_client_config.config.OpenStackConfig.get_cache_max_age` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_ارجومينتس` | `os_client_config.config.OpenStackConfig.get_cache_arguments` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_كلاس` | `os_client_config.config.OpenStackConfig.get_cache_class` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_مسار` | `os_client_config.config.OpenStackConfig.get_cache_path` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون` | `os_client_config.config.OpenStackConfig.get_cache_expiration` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون_وقت` | `os_client_config.config.OpenStackConfig.get_cache_expiration_time` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_ذاكرة_مؤقتة_ينتيرفال` | `os_client_config.config.OpenStackConfig.get_cache_interval` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_كل_كلاودس` | `os_client_config.config.OpenStackConfig.get_all_clouds` | دالة |
| `وس_كلينت_إعداد_إعداد_افتح_ستاك_إعداد_جلب_واحد_كلاود` | `os_client_config.config.OpenStackConfig.get_one_cloud` | دالة |
| `وس_كلينت_إعداد_جلب_إعداد` | `os_client_config.get_config` | دالة |
| `وس_كلينت_إعداد_ديفاولتس_جلب_ديفاولتس` | `os_client_config.defaults.get_defaults` | دالة |
| `وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد` | `os_client_config.cloud_config.CloudConfig` | دالة |
| `وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_أدرج_وسير_اجينت` | `os_client_config.cloud_config.CloudConfig.insert_user_agent` | دالة |
| `وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ذاكرة_مؤقتة_يكسبيراتيون` | `os_client_config.cloud_config.CloudConfig.get_cache_expiration` | دالة |
| `وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ريجيون_اسم` | `os_client_config.cloud_config.CloudConfig.get_region_name` | دالة |
| `وس_كلينت_إعداد_كلاود_إعداد_كلاود_إعداد_جلب_ليجاسي_كلينت` | `os_client_config.cloud_config.CloudConfig.get_legacy_client` | دالة |
| `وس_كلينت_إعداد_كونستروكتورس_جلب_كونستروكتور_مابينج` | `os_client_config.constructors.get_constructor_mapping` | دالة |
| `وس_كلينت_إعداد_ماك_ريست_كلينت` | `os_client_config.make_rest_client` | دالة |
| `وس_كلينت_إعداد_ماك_سدك` | `os_client_config.make_sdk` | دالة |
| `وس_كلينت_إعداد_ماك_شاد` | `os_client_config.make_shade` | دالة |
| `وس_كلينت_إعداد_ماك_كلينت` | `os_client_config.make_client` | دالة |
| `وس_كلينت_إعداد_يكسيبتيونس_افتح_ستاك_إعداد_فيرسيون_استثناء` | `os_client_config.exceptions.OpenStackConfigVersionException` | دالة |
| `وس_كلينت_إعداد_إعداد_CACHE_PATH` | `os_client_config.config.CACHE_PATH` | ثابت |
| `وس_كلينت_إعداد_إعداد_SITE_إعداد_HOME` | `os_client_config.config.SITE_CONFIG_HOME` | ثابت |
| `وس_كلينت_إعداد_إعداد_TYPE_تشيكينج` | `os_client_config.config.TYPE_CHECKING` | ثابت |
| `وس_كلينت_إعداد_إعداد_UNIX_SITE_إعداد_HOME` | `os_client_config.config.UNIX_SITE_CONFIG_HOME` | ثابت |
| `وس_كلينت_إعداد_إعداد_UNIX_إعداد_HOME` | `os_client_config.config.UNIX_CONFIG_HOME` | ثابت |
| `وس_كلينت_إعداد_إعداد_إعداد_HOME` | `os_client_config.config.CONFIG_HOME` | ثابت |
