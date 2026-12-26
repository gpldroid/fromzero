---
title: "حل مشكلة CORS policy error"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Web APIs"
error_code: "cors-policy-error"
os_or_runtime: "Web APIs"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد يمنع المتصفح قراءة استجابة من أصل مختلف وفق سياسة CORS."
draft: false
---

## السبب المحتمل

قد يمنع المتصفح قراءة استجابة من أصل مختلف وفق سياسة CORS.

## التشخيص والحل

قارن عنوان الصفحة بعنوان API وافحص الطلب والاستجابة في Network. راجع سياسة الخدمة مع مالكها؛ لا تستخدم no-cors كحل لقراءة JSON.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
const response = await fetch('/api/items');
if (!response.ok) throw new Error(`HTTP ${response.status}`);
console.log(await response.json());
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
