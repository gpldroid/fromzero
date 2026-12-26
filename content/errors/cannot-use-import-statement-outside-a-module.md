---
title: "حل خطأ Cannot use import statement outside a module"
date: 2026-12-29
lastmod: 2026-12-29
language_stack: "JavaScript / Node.js"
error_code: "SyntaxError: Cannot use import statement outside a module"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "خطوات تحديد سبب تفسير ملف JavaScript كـ CommonJS بدل ES Module وضبط package.json والامتدادات."
draft: false
---

## معنى الرسالة

تعني أن بيئة التشغيل فسرت الملف بصيغة لا تسمح بتعليمة import في موضعها. في Node.js يكون السبب المعتاد أن الملف يُعامل كـ CommonJS رغم احتوائه على صيغة ES Modules.

```js
import { readFile } from "node:fs/promises";
```

## 1. اضبط package.json

لتفعيل ESM لملفات .js ضمن نطاق الحزمة:

```json
{
  "name": "example",
  "version": "1.0.0",
  "type": "module",
  "scripts": { "start": "node src/index.js" }
}
```

مثال ملف ESM:

```js
import { readFile } from "node:fs/promises";

const content = await readFile(new URL("./message.txt", import.meta.url), "utf8");
console.log(content);
```

هذا التغيير يؤثر على ملفات .js التابعة لنطاق الحزمة، لذلك راجع ملفات الإعداد والسكريبتات القديمة.

## 2. استخدم امتداد mjs لملف واحد

إذا لم ترد تغيير إعداد الحزمة، سمّ الملف `script.mjs` ثم شغله:

```bash
node script.mjs
```

امتداد mjs يحدد ES Modules صراحة.

## 3. أو استخدم CommonJS

إذا كان المشروع يعتمد CommonJS، استبدل import بصيغته:

```js
const { readFile } = require("node:fs/promises");

async function main() {
  const content = await readFile("./message.txt", "utf8");
  console.log(content);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
```

لا تخلط export مع module.exports دون فهم قواعد التوافق.

## 4. افحص أقرب package.json

قد يحتوي المشروع على عدة حزم فرعية. ابحث عن أقرب package.json للملف الذي يفشل، لا تعدل ملف الجذر تلقائيًا.

تحقق من المجلد الحالي:

```bash
pwd
```

وفي PowerShell:

```powershell
Get-Location
```

ثم راجع مسار الملف وأقرب إعداد type.

## 5. إذا كان الكود في المتصفح

ملف المتصفح يحتاج تحميلًا كـ module:

```html
<script type="module" src="/src/main.js"></script>
```

هذا إعداد للمتصفح ولا يغير تفسير Node.js لملفات المشروع.

## 6. افحص الاختبارات وأدوات البناء

قد يكون التطبيق ESM بينما أداة اختبار أو سكريبت فرعي يستخدم إعدادًا مختلفًا. راجع أمر التشغيل، إصدار Node.js، إعدادات الاختبار وملفات config.

## مقارنة سريعة

| الحالة | الحل |
|---|---|
| مشروع Node.js يستخدم import في js | تحقق من type: module |
| ملف منفرد يحتاج ESM | استخدم mjs |
| مشروع CommonJS | استخدم require |
| ملف متصفح | script type="module" أو bundler |
| الخطأ في الاختبارات | راجع إعداد أداة الاختبار |

## أخطاء شائعة

- إضافة type: module دون مراجعة الملفات القديمة.
- تعديل package.json غير المسؤول عن الملف.
- افتراض أن كل مكتبات CommonJS لها السلوك نفسه عند استيرادها.
- حذف node_modules دون دليل؛ المشكلة غالبًا في تفسير الملف لا في التثبيت.

## قائمة تحقق

1. حدد بيئة التنفيذ.
2. حدد امتداد الملف وأقرب package.json.
3. اختر ESM أو CommonJS.
4. وحّد الصيغ.
5. أعد الاختبار والبناء.

## أسئلة شائعة

### هل يكفي type: module؟
قد يكون الحل الصحيح، لكنه يغير تفسير ملفات .js في نطاق الحزمة ويجب مراجعة التوافق.

### ما الفرق بين mjs وcjs؟
mjs يحدد ESM وcjs يحدد CommonJS.

## المراجع

- [Node.js: Enabling ESM](https://nodejs.org/api/esm.html#enabling)
- [Node.js: Packages](https://nodejs.org/api/packages.html)
- [MDN: import](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)

