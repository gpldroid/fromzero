---
title: "حل مشكلة Routing و404 في Next.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Next.js"
error_code: "nextjs-routing-404"
os_or_runtime: "Next.js"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد لا يتطابق عنوان الطلب مع مسار معرف في شجرة app أو pages."
draft: false
---

## السبب المحتمل

قد لا يتطابق عنوان الطلب مع مسار معرف في شجرة app أو pages.

## التشخيص والحل

في App Router أنشئ page.tsx داخل المجلد الموافق للمسار وراجع basePath إن كان مستخدمًا.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
// app/about/page.tsx
export default function About() { return <h1>من نحن</h1>; }
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://nextjs.org/docs/app/getting-started/defining-routes)
