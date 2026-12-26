# FromZero

موقع عربي لحلول أخطاء البرمجة والإعدادات باستخدام Hugo وDecap CMS.

## التشغيل المحلي
ثبّت Hugo 0.145.0 ثم شغّل `hugo server`. لمعاينة المسودات محليًا استخدم `hugo server -D`.

## النشر
من Settings → Pages اختر GitHub Actions كمصدر النشر. يدفع الفرع main البناء تلقائيًا عبر workflow.

## إدارة المحتوى
لوحة الإدارة في `/fromzero/admin/`. تتطلب مصادقة GitHub عبر OAuth proxy خارجي قبل تسجيل الدخول. إعداد backend في `static/admin/config.yml` جاهز للمستودع، لكن عنوان proxy غير مضبوط حتى يتم نشره.

أنشئ GitHub OAuth App من Developer settings، وانشر وسيط OAuth متوافقًا مع Decap، واضبط عنوان callback وفق وثائق الوسيط. احفظ client secret في أسرار الوسيط فقط. أضف `base_url` (أصل عنوان الوسيط) و `auth_endpoint: auth` إلى backend بعد نشره. انظر https://decapcms.org/docs/backends-overview/ و https://github.com/sterlingwes/decap-proxy .

لا تضع PAT أو client secret في ملفات الموقع أو JavaScript. يتطلب المستخدم صلاحية دفع إلى المستودع. GitHub Pages وحده لا ينفذ تبادل OAuth.

## المحتوى والفهرسة
تُحفظ المقالات في content/errors. المسودات لا تُبنى افتراضيًا في Hugo. عُطلت صفحات taxonomy وterm بالكامل، ولا توجد صفحات وسوم فارغة. صفحة verification تشرح التحقق اليدوي. تُستخدم TechArticle للمقالات فقط؛ QAPage غير مناسب دون صفحة أسئلة وأجوبة فعلية.

## معايير التصميم والتحرير
قبل إنشاء مقال أو تعديل الواجهة، يجب اتباع [قواعد التصميم والتحرير والنشر](docs/DESIGN-AND-EDITORIAL-RULES.md). تشمل القواعد Typography، RTL، نقاط الاستجابة، البطاقات، الصور، بيانات المشاركة، وهيكل المقال.

شغّل فحص المحتوى والصور محلياً قبل فتح Pull Request:

```bash
python3 scripts/validate_content.py
hugo --gc --minify
```

الـ CI يشغّل فحص البيانات الوصفية ومسارات الصور المحلية قبل بناء Hugo. الصور المخصصة تحفظ داخل `static/images/articles/`، وصورة FromZero الافتراضية تستخدم عند عدم وجود صورة تحريرية مناسبة.
