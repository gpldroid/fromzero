---
title: "حل مشكلة Server وClient Components في Next.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Next.js"
error_code: "nextjs-client-component-error"
os_or_runtime: "Next.js"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد تحاول استخدام Hooks في مكوّن خادم دون حد عميل مناسب."
draft: false
---

## السبب المحتمل

قد تحاول استخدام Hooks في مكوّن خادم دون حد عميل مناسب.

## التشخيص والحل

انقل الجزء التفاعلي إلى مكوّن عميل مستقل واترك جلب البيانات على الخادم إن أمكن.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
'use client';
import { useState } from 'react';
export default function Toggle() {
  const [open, setOpen] = useState(false);
  return <button onClick={() => setOpen(!open)}>{open ? 'إغلاق' : 'فتح'}</button>;
}
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://nextjs.org/docs/app/getting-started/server-and-client-components)
