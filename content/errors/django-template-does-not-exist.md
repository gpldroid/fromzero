---
title: "تشخيص وحل django template does not exist"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Django"
error_code: "django-template-does-not-exist"
os_or_runtime: "Django"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "لم يعثر محرك القوالب على القالب بالاسم المطلوب."
draft: false
---

## فهم المشكلة

لم يعثر محرك القوالب على القالب بالاسم المطلوب.

## التشخيص والحل

راجع اسم الملف ومسار templates وإعداد APP_DIRS والتطبيقات المثبتة.

ابدأ في بيئة تطوير مطابقة للبيئة التي ظهر فيها الخطأ. احتفظ برسالة الخطأ كاملة بعد إزالة البيانات الحساسة، وقارن الإعدادات والمخطط قبل إجراء تغييرات.

## مثال عملي

```
python manage.py shell -c "from django.template.loader import get_template; get_template('home.html')"
```

## التحقق

أعد تنفيذ العملية التي فشلت بعد تطبيق الحل، وتأكد من النتيجة المتوقعة. سجّل إصدار الأدوات المستخدمة عند اختبار المثال؛ قد تحتاج الأمثلة إلى أسماء الجداول أو الملفات الموجودة في مشروعك.

## المرجع

- [الوثائق التقنية](https://docs.djangoproject.com/en/stable/topics/templates/)
