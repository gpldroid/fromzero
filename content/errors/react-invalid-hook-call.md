---
title: "حل Invalid hook call في React"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "React"
error_code: "Invalid hook call"
os_or_runtime: "React"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "تُستدعى Hooks وفق قواعد محددة داخل مكونات React أو Hooks مخصصة، وليس داخل الشروط أو الدوال العادية."
draft: false
---

## وصف المشكلة

تُستدعى Hooks وفق قواعد محددة داخل مكونات React أو Hooks مخصصة، وليس داخل الشروط أو الدوال العادية.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

افحص قواعد Hooks وإصدارات react وreact-dom باستخدام npm ls react react-dom. قد تسبب نسختان من React في حزم مترابطة هذا الخطأ.

```js
import { useState } from 'react';
export default function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(c => c + 1)}>{count}</button>;
}
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://react.dev/warnings/invalid-hook-call-warning)
