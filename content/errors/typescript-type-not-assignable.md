---
title: "حل مشكلة Type is not assignable"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "TypeScript"
error_code: "typescript-type-not-assignable"
os_or_runtime: "TypeScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "نوع القيمة لا يطابق النوع المتوقع، وقد يكون السبب null أو اتحاد أنواع."
draft: false
---

## السبب المحتمل

نوع القيمة لا يطابق النوع المتوقع، وقد يكون السبب null أو اتحاد أنواع.

## التشخيص والحل

ضيّق النوع بفحص فعلي أو صحح تعريف البيانات بدل استخدام as لإخفاء المشكلة.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
function format(value: string | null): string {
  return value === null ? 'غير متاح' : value.toUpperCase();
}
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://www.typescriptlang.org/docs/handbook/2/narrowing.html)
