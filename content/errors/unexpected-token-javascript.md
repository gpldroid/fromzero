---
title: "حل خطأ Unexpected token في JavaScript"
date: 2027-01-02
lastmod: 2027-01-02
language_stack: "JavaScript / Node.js / Browser"
error_code: "SyntaxError: Unexpected token"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "تشخيص الرمز غير المتوقع في JavaScript والتمييز بين أخطاء الصياغة وJSON واستجابات HTML."
draft: false
---

## ماذا تعني الرسالة؟

تعني أن محلل JavaScript صادف رمزًا أو بنية غير متوقعة. قد يكون السبب قوسًا أو فاصلة مفقودة، أو صيغة غير مدعومة، أو تمرير HTML إلى محلل JSON.

مثال غير صحيح:

```js
const user = {
  name: "Ali"
  age: 25
};
```

الفاصلة مفقودة بعد name.

## 1. افحص السطر السابق

لا تصلح الرمز المشار إليه وحده. راجع الأسطر السابقة بحثًا عن:
- قوس غير مغلق.
- فاصلة مفقودة.
- علامة اقتباس غير مكتملة.
- تعليق لم يُغلق.
- تعبير بدأ ولم يكتمل.

## 2. تحقق من الصيغة المدعومة

قد تستخدم صيغة حديثة في بيئة قديمة أو إعداد build target غير مناسب. افحص:

```bash
node --version
```

راجع إعدادات Babel أو TypeScript أو bundler إذا كان المشروع يستخدمها.

## 3. إذا ظهر الخطأ عند JSON.parse

هذا ليس JSON صالحًا:

```js
JSON.parse("{ name: 'Ali' }");
```

الصحيح:

```js
const user = JSON.parse('{"name":"Ali"}');
console.log(user.name);
```

يتطلب JSON علامات اقتباس مزدوجة لأسماء الخصائص والسلاسل.

## 4. إذا كان الرمز غير المتوقع هو <

يظهر `Unexpected token '<'` كثيرًا عندما يتوقع التطبيق JSON لكنه يستقبل HTML، مثل صفحة 404 أو صفحة تسجيل دخول.

افحص الاستجابة قبل تحليلها:

```js
const response = await fetch("/api/data");
const contentType = response.headers.get("content-type") ?? "";

if (!response.ok) {
  const body = await response.text();
  throw new Error(`Request failed (${response.status}): ${body.slice(0, 200)}`);
}

if (!contentType.includes("application/json")) {
  const body = await response.text();
  throw new Error(`Expected JSON, received ${contentType}: ${body.slice(0, 200)}`);
}

const data = await response.json();
```

لا تسجل محتوى حساسًا في الإنتاج. راجع عقد API لأن بعض الواجهات قد تستخدم نوع محتوى آخر بشكل مقصود.

## 5. افحص نوع الملف والمحلل

تأكد أن الملف JavaScript أو JSON فعلًا، وأن امتداده ومحتواه متوافقان، وأن أداة التشغيل تفسره بالنظام الصحيح.

## 6. استخدم أدوات الفحص

```bash
node src/index.js
npx eslint src
```

الأمر الثاني يتطلب تثبيت ESLint وإعداده. استخدم المسار والأوامر الفعلية في مشروعك.

## أخطاء شائعة

- حذف الرمز المشار إليه دون فحص السياق.
- التعامل مع JSON كأنه JavaScript.
- افتراض أن كل استجابة HTTP ناجحة هي JSON.
- تجاهل HTML القادم من مسار API خاطئ.
- تغيير إصدار Node.js دون إثبات عدم التوافق.

## قائمة تحقق

1. اقرأ الملف والسطر والعمود.
2. افحص الأسطر السابقة.
3. حدد نوع الملف والمحلل.
4. افحص Content-Type عند تحليل استجابة.
5. أعد الاختبار والبناء بعد الإصلاح.

## أسئلة شائعة

### لماذا يظهر Unexpected token '<'؟
غالبًا استقبل محلل JSON محتوى HTML يبدأ بعلامة <؛ افحص عنوان الطلب ورمز الحالة ونوع المحتوى.

### هل الخطأ بسبب Node.js؟
ليس بالضرورة؛ قد يكون في الشيفرة أو JSON أو أداة البناء أو استجابة الخادم.

## المراجع

- [MDN: SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
- [MDN: JSON.parse](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse)
- [MDN: Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [Node.js: CLI](https://nodejs.org/api/cli.html)

