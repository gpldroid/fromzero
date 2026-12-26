---
title: "حل مشكلة Invalid Date في JavaScript"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "invalid-date-javascript"
os_or_runtime: "JavaScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد ينتج تاريخ غير صالح من نص غير قابل للتحليل أو قيمة ناقصة."
draft: false
---

## السبب المحتمل

قد ينتج تاريخ غير صالح من نص غير قابل للتحليل أو قيمة ناقصة.

## التشخيص والحل

استخدم صيغة ISO واضحة وتحقق من getTime قبل التنسيق.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
const date = new Date('2026-01-15T12:00:00Z');
if (Number.isNaN(date.getTime())) throw new Error('Invalid date');
console.log(date.toISOString());
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date)
