---
title: "حل مشكلة TypeScript unknown"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "TypeScript"
error_code: "typescript-unknown"
os_or_runtime: "TypeScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "النوع unknown يمنع استخدام القيمة قبل التحقق منها."
draft: false
---

## السبب المحتمل

النوع unknown يمنع استخدام القيمة قبل التحقق منها.

## التشخيص والحل

افحص النوع داخل فرع شرطي، خصوصًا عند التعامل مع بيانات خارجية أو catch.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
function message(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://www.typescriptlang.org/docs/handbook/2/functions.html)
