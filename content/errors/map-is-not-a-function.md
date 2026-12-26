---
title: "حل مشكلة map is not a function"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "map-is-not-a-function"
os_or_runtime: "JavaScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "القيمة ليست مصفوفة، وقد تكون كائنًا يحتوي على قائمة أو استجابة غير محللة."
draft: false
---

## السبب المحتمل

القيمة ليست مصفوفة، وقد تكون كائنًا يحتوي على قائمة أو استجابة غير محللة.

## التشخيص والحل

افحص شكل البيانات قبل العرض وطابق الحقل الذي يعيده API.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
const payload = { items: [1, 2, 3] };
if (!Array.isArray(payload.items)) throw new TypeError('Expected items array');
console.log(payload.items.map(n => n * 2));
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/map)
