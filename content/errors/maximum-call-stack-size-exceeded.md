---
title: "حل Maximum call stack size exceeded"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript"
error_code: "RangeError: Maximum call stack size exceeded"
os_or_runtime: "JavaScript"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "تتجاوز الاستدعاءات المتداخلة سعة مكدس التنفيذ، وغالبًا يحدث ذلك بسبب استدعاء ذاتي بلا شرط توقف."
draft: false
---

## وصف المشكلة

تتجاوز الاستدعاءات المتداخلة سعة مكدس التنفيذ، وغالبًا يحدث ذلك بسبب استدعاء ذاتي بلا شرط توقف.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

ابحث في stack trace عن دوال تتكرر بالتناوب. تحقق من تناقص المدخل نحو شرط التوقف، واستخدم حلقة أو مكدسًا صريحًا لمعالجة البيانات العميقة.

```js
function factorial(n) {
  if (!Number.isInteger(n) || n < 0 || n > 170) throw new RangeError('Invalid n');
  if (n <= 1) return 1;
  return n * factorial(n - 1);
}
console.log(factorial(5));
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Too_much_recursion)
