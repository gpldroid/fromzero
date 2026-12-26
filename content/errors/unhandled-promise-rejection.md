---
title: "حل مشكلة Unhandled Promise Rejection"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "unhandled-promise-rejection"
os_or_runtime: "JavaScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "ترفض Promise دون مسار لمعالجة الخطأ."
draft: false
---

## السبب المحتمل

ترفض Promise دون مسار لمعالجة الخطأ.

## التشخيص والحل

استخدم await داخل try/catch أو أعد Promise إلى المستدعي لمعالجتها.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
async function load() {
  try { const r = await fetch('/api/items'); if (!r.ok) throw new Error(`HTTP ${r.status}`); return await r.json(); }
  catch (error) { console.error(error); return null; }
}
console.log(await load());
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises)
