---
title: "تشخيص fetch failed في Node.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Node.js"
error_code: "TypeError: fetch failed"
os_or_runtime: "Node.js"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "قد يفشل الطلب قبل وصول استجابة HTTP بسبب مشكلة اتصال أو DNS أو TLS. افحص السبب المتداخل بدل الاكتفاء برسالة fetch."
draft: false
---

## وصف المشكلة

قد يفشل الطلب قبل وصول استجابة HTTP بسبب مشكلة اتصال أو DNS أو TLS. افحص السبب المتداخل بدل الاكتفاء برسالة fetch.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

شغّل المثال كملف .mjs. إذا ظهر ENOTFOUND تحقق من اسم المضيف، وإذا ظهر ECONNREFUSED تحقق من أن الخدمة تعمل على المنفذ المتوقع. لا تخلط بين فشل الاتصال واستجابة HTTP برمز 404.

```js
const url = 'https://example.com';
try {
  const response = await fetch(url, { signal: AbortSignal.timeout(5000) });
  if (!response.ok) throw new Error(`HTTP ${response.status}`);
  console.log(await response.text());
} catch (error) {
  console.error(error.message, error.cause);
}
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://nodejs.org/api/globals.html#fetch)
