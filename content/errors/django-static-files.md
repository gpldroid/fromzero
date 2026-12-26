---
title: "تشخيص وحل django static files"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Django"
error_code: "django-static-files"
os_or_runtime: "Django"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد لا يجد التطبيق الملفات الثابتة أو لا يقدمها خادم الإنتاج."
draft: false
---

## فهم المشكلة

قد لا يجد التطبيق الملفات الثابتة أو لا يقدمها خادم الإنتاج.

## التشخيص والحل

راجع staticfiles وSTATIC_URL واستخدم findstatic لمعرفة الملف الذي يجده Django. جهّز جمع الملفات في عملية النشر.

ابدأ في بيئة تطوير مطابقة للبيئة التي ظهر فيها الخطأ. احتفظ برسالة الخطأ كاملة بعد إزالة البيانات الحساسة، وقارن الإعدادات والمخطط قبل إجراء تغييرات.

## مثال عملي

```
python manage.py findstatic css/site.css
python manage.py collectstatic --noinput
```

## التحقق

أعد تنفيذ العملية التي فشلت بعد تطبيق الحل، وتأكد من النتيجة المتوقعة. سجّل إصدار الأدوات المستخدمة عند اختبار المثال؛ قد تحتاج الأمثلة إلى أسماء الجداول أو الملفات الموجودة في مشروعك.

## المرجع

- [الوثائق التقنية](https://docs.djangoproject.com/en/stable/howto/static-files/)
