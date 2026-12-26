---
title: "حل Cannot find module في Node.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "Node.js / CommonJS"
error_code: "MODULE_NOT_FOUND"
os_or_runtime: "Node.js / CommonJS"
verified_versions: "لم يسجل إصدار مختبر بعد؛ يلزم التحقق قبل النشر"
summary: "يفشل تحميل وحدة عندما لا يستطيع Node.js حل اسمها أو مسارها من موقع الملف الذي يستوردها."
draft: false
---

## وصف المشكلة

يفشل تحميل وحدة عندما لا يستطيع Node.js حل اسمها أو مسارها من موقع الملف الذي يستوردها.

## التشخيص

1. احتفظ برسالة الخطأ كاملة وحدد أول موضع في كود المشروع داخل stack trace.
2. سجل إصدار بيئة التشغيل والملف الذي يظهر فيه الخطأ.
3. أنشئ مثالًا صغيرًا يعيد إنتاج المشكلة قبل تغيير إعدادات المشروع.

## الحل العملي

احفظ المثال بامتداد .cjs. افحص require.resolve لاسم الحزمة، وتأكد من تثبيت الاعتماد في الحزمة الصحيحة داخل workspace. المسارات النسبية تُحل انطلاقًا من الملف المستورد.

```js
const path = require('node:path');
const fs = require('node:fs');
const file = path.join(__dirname, 'package.json');
console.log(fs.existsSync(file));
```

## التحقق من النتيجة

أعد تشغيل المثال في البيئة المقصودة، ثم أعد تشغيل الأمر أو الصفحة التي أظهرت الخطأ. قارن النتيجة قبل التعديل وبعده، وسجل الإصدار المستخدم قبل نشر المقال.

## المرجع

- [الوثائق التقنية](https://nodejs.org/api/modules.html)
