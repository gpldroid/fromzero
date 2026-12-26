---
title: "حل مشكلة إعدادات الصور الخارجية في Next.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Next.js"
error_code: "nextjs-image-unconfigured-host"
os_or_runtime: "Next.js"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "يرفض مكوّن Image مضيفًا خارجيًا غير مدرج في إعدادات الصور."
draft: false
---

## السبب المحتمل

يرفض مكوّن Image مضيفًا خارجيًا غير مدرج في إعدادات الصور.

## التشخيص والحل

راجع عنوان الصورة واضبط remotePatterns للمضيف والمسار المطلوبين ثم أعد تشغيل خادم التطوير.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
// next.config.mjs
export default { images: { remotePatterns: [{ protocol: 'https', hostname: 'images.example.com', pathname: '/photos/**' }] } };
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://nextjs.org/docs/app/api-reference/components/image)
