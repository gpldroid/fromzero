---
title: "تشخيص وحل drf 400 bad request"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Django REST Framework"
error_code: "drf-400-bad-request"
os_or_runtime: "Django REST Framework"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "يرفض serializer البيانات التي لا تطابق قواعد التحقق."
draft: false
---

## فهم المشكلة

يرفض serializer البيانات التي لا تطابق قواعد التحقق.

## التشخيص والحل

اقرأ أخطاء الحقول وقارن أسماء الحقول وأنواعها مع الطلب. أعد أخطاء التحقق للمستخدم.

ابدأ في بيئة تطوير مطابقة للبيئة التي ظهر فيها الخطأ. احتفظ برسالة الخطأ كاملة بعد إزالة البيانات الحساسة، وقارن الإعدادات والمخطط قبل إجراء تغييرات.

## مثال عملي

```
serializer = ItemSerializer(data=request.data)
serializer.is_valid(raise_exception=True)
item = serializer.save()
```

## التحقق

أعد تنفيذ العملية التي فشلت بعد تطبيق الحل، وتأكد من النتيجة المتوقعة. سجّل إصدار الأدوات المستخدمة عند اختبار المثال؛ قد تحتاج الأمثلة إلى أسماء الجداول أو الملفات الموجودة في مشروعك.

## المرجع

- [الوثائق التقنية](https://www.django-rest-framework.org/api-guide/serializers/)
