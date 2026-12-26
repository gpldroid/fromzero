---
title: "حل window is not defined في Next.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Next.js / React"
error_code: "ReferenceError: window is not defined"
os_or_runtime: "Next.js / React"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "لا تتوفر window أثناء تنفيذ الكود على الخادم. وحتى مكونات العميل قد تُعرض مبدئيًا على الخادم."
draft: false
---

## وصف المشكلة

لا تتوفر window أثناء تنفيذ الكود على الخادم. وحتى مكونات العميل قد تُعرض مبدئيًا على الخادم.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

انقل قراءة واجهات المتصفح إلى useEffect أو معالج حدث. إذا كانت مكتبة تستعمل window عند الاستيراد، راجع دعمها للعرض على الخادم وطريقة تحميلها.

```js
'use client';
import { useEffect, useState } from 'react';
export default function Width() {
  const [width, setWidth] = useState(null);
  useEffect(() => {
    const update = () => setWidth(window.innerWidth);
    update();
    window.addEventListener('resize', update);
    return () => window.removeEventListener('resize', update);
  }, []);
  return <span>{width ?? '...'}</span>;
}
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://nextjs.org/docs/app/getting-started/server-and-client-components)
