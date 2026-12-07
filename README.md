# مكتبة atomicx للغة APL

مكتبة atomicx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `atomicx`.

## التثبيت

```
عمار مكتبة تحميل atomicx
```

أو من داخل مشروعك:

```apl
استورد atomicx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `atomicx`، فلازم تكون متسطبة:

```
pip install atomicx
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اتوميكس_اتوميك_صحيح` | `atomicx.AtomicInt` | دالة |
| `اتوميكس_اتوميك_صحيح_أضف` | `atomicx.AtomicInt.add` | دالة |
| `اتوميكس_اتوميك_صحيح_حدّث` | `atomicx.AtomicInt.update` | دالة |
| `اتوميكس_اتوميك_صحيح_حمّل` | `atomicx.AtomicInt.load` | دالة |
| `اتوميكس_اتوميك_صحيح_ديف` | `atomicx.AtomicInt.div` | دالة |
| `اتوميكس_اتوميك_صحيح_ديك` | `atomicx.AtomicInt.dec` | دالة |
| `اتوميكس_اتوميك_صحيح_ستور` | `atomicx.AtomicInt.store` | دالة |
| `اتوميكس_اتوميك_صحيح_سواب` | `atomicx.AtomicInt.swap` | دالة |
| `اتوميكس_اتوميك_صحيح_سوب` | `atomicx.AtomicInt.sub` | دالة |
| `اتوميكس_اتوميك_صحيح_فيتش_أدنى` | `atomicx.AtomicInt.fetch_min` | دالة |
| `اتوميكس_اتوميك_صحيح_فيتش_أقصى` | `atomicx.AtomicInt.fetch_max` | دالة |
| `اتوميكس_اتوميك_صحيح_فيتش_اند` | `atomicx.AtomicInt.fetch_and` | دالة |
| `اتوميكس_اتوميك_صحيح_فيتش_كسور` | `atomicx.AtomicInt.fetch_xor` | دالة |
| `اتوميكس_اتوميك_صحيح_فيتش_ور` | `atomicx.AtomicInt.fetch_or` | دالة |
| `اتوميكس_اتوميك_صحيح_كومبار_يكستشانج` | `atomicx.AtomicInt.compare_exchange` | دالة |
| `اتوميكس_اتوميك_صحيح_مول` | `atomicx.AtomicInt.mul` | دالة |
| `اتوميكس_اتوميك_صحيح_ينك` | `atomicx.AtomicInt.inc` | دالة |
| `اتوميكس_اتوميك_عشري` | `atomicx.AtomicFloat` | دالة |
| `اتوميكس_اتوميك_عشري_أضف` | `atomicx.AtomicFloat.add` | دالة |
| `اتوميكس_اتوميك_عشري_حدّث` | `atomicx.AtomicFloat.update` | دالة |
| `اتوميكس_اتوميك_عشري_حمّل` | `atomicx.AtomicFloat.load` | دالة |
| `اتوميكس_اتوميك_عشري_ديف` | `atomicx.AtomicFloat.div` | دالة |
| `اتوميكس_اتوميك_عشري_ستور` | `atomicx.AtomicFloat.store` | دالة |
| `اتوميكس_اتوميك_عشري_سواب` | `atomicx.AtomicFloat.swap` | دالة |
| `اتوميكس_اتوميك_عشري_سوب` | `atomicx.AtomicFloat.sub` | دالة |
| `اتوميكس_اتوميك_عشري_فيتش_أدنى` | `atomicx.AtomicFloat.fetch_min` | دالة |
| `اتوميكس_اتوميك_عشري_فيتش_أقصى` | `atomicx.AtomicFloat.fetch_max` | دالة |
| `اتوميكس_اتوميك_عشري_كومبار_يكستشانج` | `atomicx.AtomicFloat.compare_exchange` | دالة |
| `اتوميكس_اتوميك_عشري_مول` | `atomicx.AtomicFloat.mul` | دالة |
| `اتوميكس_اتوميك_منطقي` | `atomicx.AtomicBool` | دالة |
| `اتوميكس_اتوميك_منطقي_حدّث` | `atomicx.AtomicBool.update` | دالة |
| `اتوميكس_اتوميك_منطقي_حمّل` | `atomicx.AtomicBool.load` | دالة |
| `اتوميكس_اتوميك_منطقي_ستور` | `atomicx.AtomicBool.store` | دالة |
| `اتوميكس_اتوميك_منطقي_سواب` | `atomicx.AtomicBool.swap` | دالة |
| `اتوميكس_اتوميك_منطقي_فليب` | `atomicx.AtomicBool.flip` | دالة |
| `اتوميكس_اتوميك_منطقي_فيتش_اند` | `atomicx.AtomicBool.fetch_and` | دالة |
| `اتوميكس_اتوميك_منطقي_فيتش_كسور` | `atomicx.AtomicBool.fetch_xor` | دالة |
| `اتوميكس_اتوميك_منطقي_فيتش_ور` | `atomicx.AtomicBool.fetch_or` | دالة |
| `اتوميكس_اتوميك_منطقي_كومبار_يكستشانج` | `atomicx.AtomicBool.compare_exchange` | دالة |
