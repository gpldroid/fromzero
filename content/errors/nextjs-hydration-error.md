---
title: "تشخيص Hydration errors في Next.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Next.js / React"
error_code: "Hydration failed"
os_or_runtime: "Next.js / React"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "تحدث مشكلة hydration عندما يختلف HTML الذي أرسله الخادم عن أول عرض للواجهة في المتصفح."
draft: false
---

## وصف المشكلة

تحدث مشكلة hydration عندما يختلف HTML الذي أرسله الخادم عن أول عرض للواجهة في المتصفح.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

ضع المثال في ملف مكون JSX. تجنب توليد قيم عشوائية أو قراءة window أثناء العرض الأول. راجع أيضًا تداخل عناصر HTML غير الصالح.

```js
'use client';
import { useEffect, useState } from 'react';
export default function LocalTime() {
  const [time, setTime] = useState('');
  useEffect(() => { setTime(new Date().toLocaleTimeString()); }, []);
  return <span>{time || '...'}</span>;
}
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://nextjs.org/docs/messages/react-hydration-error)
