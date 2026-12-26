---
title: "حل مشكلة Unexpected end of JSON input"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "unexpected-end-of-json-input"
os_or_runtime: "JavaScript"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "يحاول المحلل قراءة نص فارغ أو JSON مبتور."
draft: false
---

## السبب المحتمل

يحاول المحلل قراءة نص فارغ أو JSON مبتور.

## التشخيص والحل

افحص جسم الاستجابة وحالة HTTP. لا تحاول تحليل جسم استجابة 204.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
const response = await fetch('/api/items');
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const data = response.status === 204 ? null : await response.json();
console.log(data);
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse)
