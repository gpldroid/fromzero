---
title: "حل مشكلة Cannot read properties of null"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "cannot-read-properties-of-null"
os_or_runtime: "JavaScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "تعيد بعض العمليات null عند عدم العثور على قيمة، مثل querySelector."
draft: false
---

## السبب المحتمل

تعيد بعض العمليات null عند عدم العثور على قيمة، مثل querySelector.

## التشخيص والحل

تحقق من وجود العنصر بعد تحميل DOM قبل قراءة خصائصه.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
const element = document.querySelector('#message');
if (element) element.textContent = 'مرحبًا';
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining)
