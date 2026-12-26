# إعداد لوحة إدارة FromZero

## الحالة الحالية

- ملف Decap CMS مضبوط على مستودع `gpldroid/fromzero` والفرع `main`.
- رفع صور المقالات مضبوط على `static/images/articles/`، والمسار المنشور في Front Matter هو `/images/articles/...`.
- حقول الصورة والنص البديل والوصف متاحة في نموذج المقال.
- تسجيل الدخول عبر GitHub OAuth **غير مكتمل** حتى يتم نشر OAuth proxy خارجي وإضافة عنوانه. لا يمكن لـ GitHub Pages تنفيذ تبادل OAuth لأنه استضافة ملفات ثابتة فقط.

## خطوات التفعيل المطلوبة

1. اختر استضافة HTTPS لخدمة OAuth proxy متوافقة مع Decap CMS، مثل نشر مشروع [decap-proxy](https://github.com/sterlingwes/decap-proxy) على خدمة تدعم تطبيقات الويب والمتغيرات السرية.
2. أنشئ GitHub OAuth App من إعدادات المطور في GitHub. استخدم عنوان الموقع `https://gpldroid.github.io/fromzero/` كـ Homepage URL.
3. اضبط Authorization callback URL بالقيمة التي يحددها إصدار OAuth proxy وتعليمات استضافته. لا تستخدم رابط GitHub Pages كـ callback؛ يجب أن يصل callback إلى خدمة الوسيط.
4. أضف Client ID وClient Secret إلى مخزن الأسرار في منصة الاستضافة. لا تضع Client Secret أو Personal Access Token في المستودع أو ملفات الواجهة أو سجلات عامة.
5. قيّد الوسيط بالأصل المسموح `https://gpldroid.github.io` وبالمستودع المطلوب إن كانت هذه الخيارات مدعومة. لا توسّع قائمة الأصول أو المستودعات بلا حاجة.
6. بعد نشر الوسيط واختبار callback عبر HTTPS، حدّث `static/admin/config.yml` بإضافة:
   
   ```yaml
   backend:
     name: github
     repo: gpldroid/fromzero
     branch: main
     base_url: https://YOUR-OAUTH-PROXY-HOST
     auth_endpoint: auth
   ```

   استبدل قيمة `base_url` بأصل النطاق الفعلي للوسيط دون تخمين مسار غير موثق.
7. افتح `https://gpldroid.github.io/fromzero/admin/`، اختبر تسجيل الدخول بحساب يملك صلاحية الكتابة، وأنشئ مسودة تجريبية ثم احذفها بعد التحقق.
8. تحقق من أن رفع صورة ينتج ملفاً تحت `static/images/articles/` وأن Front Matter يحتوي `image: /images/articles/...` و`image_alt` وصفيًا.

## ضوابط النشر

- لا تدمج إعداد `base_url` قبل نشر الوسيط والتحقق من callback.
- لا تضع أسرار OAuth في GitHub Actions variables المخصصة للواجهة أو في ملفات الموقع؛ يجب أن تبقى في خدمة الوسيط فقط.
- لا تمنح مستخدم لوحة الإدارة صلاحية أوسع من الكتابة اللازمة إلى المستودع.
- بعد كل تغيير في إعدادات الوسيط، اختبر تسجيل الدخول والخروج ورفع صورة وإنشاء مسودة قبل إعلان اكتمال لوحة الإدارة.

## مراجع

- [Decap CMS — Backends overview](https://decapcms.org/docs/backends-overview/)
- [Decap proxy repository](https://github.com/sterlingwes/decap-proxy)
