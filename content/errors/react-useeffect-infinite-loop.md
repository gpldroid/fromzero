---
title: "تشخيص useEffect infinite loop"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "React"
error_code: "useEffect infinite loop"
os_or_runtime: "React"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "تتكرر التأثيرات إذا حدّثت حالة تؤثر بدورها على قائمة الاعتماديات في كل دورة."
draft: false
---

## وصف المشكلة

تتكرر التأثيرات إذا حدّثت حالة تؤثر بدورها على قائمة الاعتماديات في كل دورة.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

لا تحذف الاعتماديات لإسكات التحذير. افحص تغير هوية الكائنات والدوال بين العروض، ونظّف المؤقتات عند إزالة المكون.

```js
import { useEffect, useState } from 'react';
export default function Timer() {
  const [seconds, setSeconds] = useState(0);
  useEffect(() => {
    const id = setInterval(() => setSeconds(s => s + 1), 1000);
    return () => clearInterval(id);
  }, []);
  return <span>{seconds}</span>;
}
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://react.dev/reference/react/useEffect)
