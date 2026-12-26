---
title: "تشخيص وحل http 415 api"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "HTTP"
error_code: "http-415-api"
os_or_runtime: "HTTP"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "لا تدعم الخدمة نوع محتوى الطلب المرسل."
draft: false
---

## فهم المشكلة

لا تدعم الخدمة نوع محتوى الطلب المرسل.

## التشخيص والحل

طابق Content-Type مع الجسم وصيغة API. عند إرسال FormData دع المتصفح يحدد boundary.

ابدأ في بيئة تطوير مطابقة للبيئة التي ظهر فيها الخطأ. احتفظ برسالة الخطأ كاملة بعد إزالة البيانات الحساسة، وقارن الإعدادات والمخطط قبل إجراء تغييرات.

## مثال عملي

```
const response = await fetch('/api/items', {
  method: 'POST', headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ name: 'Book' })
});
console.log(response.status);
```

## التحقق

أعد تنفيذ العملية التي فشلت بعد تطبيق الحل، وتأكد من النتيجة المتوقعة. سجّل إصدار الأدوات المستخدمة عند اختبار المثال؛ قد تحتاج الأمثلة إلى أسماء الجداول أو الملفات الموجودة في مشروعك.

## المرجع

- [الوثائق التقنية](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/415)
