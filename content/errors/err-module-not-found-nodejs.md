---
title: "حل خطأ ERR_MODULE_NOT_FOUND في Node.js"
date: 2026-12-30
lastmod: 2026-12-30
language_stack: "Node.js / ES Modules"
error_code: "ERR_MODULE_NOT_FOUND"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "تشخيص تعذر Node.js عن العثور على حزمة أو ملف مع التحقق من التثبيت والمسارات والامتدادات وحالة الأحرف."
draft: false
---

## ما معنى الخطأ؟

يظهر `ERR_MODULE_NOT_FOUND` عندما لا يستطيع Node.js حل الوحدة المطلوبة. قد تكون الحزمة غير مثبتة، أو المسار النسبي خاطئًا، أو امتداد ملف ESM مفقودًا، أو اسم الملف مختلفًا في حالة الأحرف.

## 1. حدد الوحدة التي فشل تحميلها

ميز بين حزمة خارجية وملف محلي:

```js
import helper from "./utils/helper.js";
import express from "express";
```

الأول مسار نسبي، والثاني حزمة يجب أن تكون مثبتة ضمن المشروع.

## 2. افحص تثبيت الحزمة

```bash
npm ls express
npm explain express
```

إذا كانت الحزمة غير موجودة وكانت مطلوبة فعلًا:

```bash
npm install express
```

لا تثبت حزمة بناء على تشابه الاسم فقط؛ تحقق من الاسم في وثائق المشروع.

## 3. راجع المسارات النسبية

إذا كان الهيكل:

```text
src/
  index.js
  utils/
    helper.js
```

فالاستيراد من index.js:

```js
import { format } from "./utils/helper.js";
```

في Node.js مع ESM اكتب امتداد الملف المحلي صراحة. المسار النسبي يُحسب من الملف المستورِد لا من مجلد الطرفية.

## 4. تحقق من حالة الأحرف

قد يعمل المسار على نظام ملفات غير حساس لحالة الأحرف ثم يفشل على Linux. يجب أن يطابق اسم الملف في import الاسم الحقيقي حرفيًا.

## 5. افحص بيئة التشغيل

```bash
node --version
npm --version
npm pkg get type dependencies
```

تأكد أنك تشغل المشروع الصحيح وأن الاعتمادات ثُبتت في البيئة نفسها.

## 6. افحص CI وDocker

إذا كان الخطأ يظهر في الإنتاج فقط، راجع:
- هل ملفات المصدر المطلوبة موجودة في المستودع؟
- هل نسخ Docker الملفات الصحيحة؟
- هل البناء يعتمد devDependencies لم يتم تثبيتها؟
- هل يختلف نظام الملفات في Linux بحساسية حالة الأحرف؟
- هل أمر التشغيل يبدأ من مجلد العمل المتوقع؟

## 7. متى تستخدم npm ci؟

إذا وجدت شجرة تثبيت غير متسقة وكان lockfile محفوظًا ومتوافقًا:

```bash
npm ci
```

يعيد الأمر بناء node_modules وفق lockfile. لا تحذف lockfile كخطوة أولى ولا تستخدم npm ci إذا لم تكن تغييرات الاعتمادات محفوظة.

## أخطاء شائعة

- حذف package-lock.json دون سبب.
- تثبيت الحزمة عالميًا بينما التطبيق يحتاج اعتمادًا محليًا.
- نسيان امتداد الملف في ESM.
- تجاهل حالة الأحرف.
- الخلط بين مسار ملف وحزمة npm.

## قائمة تحقق

1. اقرأ اسم الوحدة والمسار الفاشل.
2. حدد هل هي حزمة أم ملف محلي.
3. افحص package.json وlockfile.
4. راجع المسار والامتداد وحالة الأحرف.
5. أعد التشغيل من مجلد المشروع الصحيح.

## أسئلة شائعة

### هل يعني أن Node.js غير مثبت؟
لا، بل تعذر حل وحدة معينة.

### هل npm install يحل المشكلة دائمًا؟
لا، لن يصلح مسارًا خاطئًا أو اختلاف حالة الأحرف أو امتدادًا مفقودًا.

### لماذا يظهر على Linux فقط؟
لأن أنظمة ملفات Linux غالبًا حساسة لحالة الأحرف.

## المراجع

- [Node.js: ESM resolution](https://nodejs.org/api/esm.html#resolution-algorithm-specification)
- [Node.js: Packages](https://nodejs.org/api/packages.html)
- [npm: install](https://docs.npmjs.com/cli/commands/npm-install)
- [npm: ci](https://docs.npmjs.com/cli/commands/npm-ci)

