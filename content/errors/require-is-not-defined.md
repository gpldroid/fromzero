---
title: "حل مشكلة require is not defined في JavaScript وNode.js"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "JavaScript / Node.js"
error_code: "ReferenceError: require is not defined"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "شرح الفرق بين CommonJS وES Modules وإصلاح require is not defined وفق بيئة التشغيل ونوع الملف."
draft: false
---

## لماذا يظهر الخطأ؟

`require()` جزء من نظام CommonJS في Node.js، ولا تتوفر تلقائيًا في ملفات ES Modules أو في المتصفح. يظهر الخطأ عندما يشغل الملف في بيئة لا توفر هذه الدالة.

## افهم نظامي الوحدات

CommonJS:

```js
const fs = require("node:fs");
module.exports = { readFile };
```

ES Modules:

```js
import fs from "node:fs";
export function readFile() {}
```

## السبب الأول: type: module

عندما يحتوي package.json على:

```json
{ "type": "module" }
```

تُفسر ملفات .js في نطاق الحزمة كـ ES Modules. الحل الطبيعي هو استخدام import/export:

```js
import path from "node:path";
import fs from "node:fs";
```

راجع بقية الملفات قبل تغيير نظام المشروع، لأن التحويل يؤثر على ملفات الإعداد والسكريبتات أيضًا.

## السبب الثاني: الاحتفاظ بـ CommonJS

إذا أردت إبقاء ملف محدد على CommonJS، استخدم امتداد `.cjs`:

```js
const path = require("node:path");
console.log(path.join("src", "index.js"));
```

يحدد الامتداد صيغة CommonJS حتى مع وجود `type: module`.

## السبب الثالث: تنفيذ الكود في المتصفح

المتصفح لا يوفر require افتراضيًا. في تطبيق Vite استخدم:

```js
import axios from "axios";
```

ودع أداة البناء تتولى تجميع الاعتمادات. أما وحدات المتصفح المباشرة فتحتاج إلى `<script type="module">` وحزم تقدم ملفات متوافقة مع المتصفح.

## السبب الرابع: التوافق مع اعتماد CommonJS قديم

يمكن إنشاء require داخل ملف ESM عند الحاجة:

```js
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const legacyPackage = require("legacy-package");
console.log(legacyPackage);
```

استخدم ذلك كجسر توافق لحالة محددة، لا بديلًا عن توحيد نظام الوحدات.

## كيف تحدد السبب؟

1. افحص أقرب package.json وقيمة type.
2. راجع امتداد الملف: js أو mjs أو cjs.
3. حدد البيئة: Node.js أم متصفح أم bundler.
4. راجع صيغة التصدير والاستيراد في الملفات المرتبطة.
5. افحص إصدار Node.js باستخدام `node --version`.

## أخطاء شائعة

- حذف type: module دون مراجعة المشروع.
- تحويل require إلى import مع ترك module.exports.
- افتراض أن require متاحة في المتصفح.
- استخدام cjs دون مراجعة طريقة تحميل الملف.
- تجاهل وثائق الحزمة وإصداراتها.

## قائمة تحقق

- اختر CommonJS أو ESM لكل ملف.
- وحّد صيغة الاستيراد والتصدير.
- شغّل الأمر الأصلي الذي كان يفشل.
- نفذ الاختبارات والبناء إن كانا متاحين.

## أسئلة شائعة

### هل أستخدم type: module دائمًا؟
ليس إلزاميًا؛ اختر النظام الذي تدعمه أدوات المشروع واعتماداته والتزم به.

### هل cjs حل رسمي؟
نعم، امتداد cjs يحدد CommonJS صراحة.

### هل import يعمل في Node.js؟
Node.js يدعم ES Modules؛ راجع وثائق الإصدار المستخدم لتفاصيل التحميل والتوافق.

## المراجع

- [Node.js: ECMAScript modules](https://nodejs.org/api/esm.html)
- [Node.js: CommonJS modules](https://nodejs.org/api/modules.html)
- [MDN: JavaScript modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules)
- [Vite: Features](https://vite.dev/guide/features.html)

