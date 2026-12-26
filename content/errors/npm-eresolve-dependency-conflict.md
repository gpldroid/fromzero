---
title: "حل خطأ npm ERESOLVE عند تثبيت الحزم"
date: 2026-12-31
lastmod: 2026-12-31
language_stack: "Node.js / npm"
error_code: "npm ERR! ERESOLVE unable to resolve dependency tree"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "شرح قراءة تعارض peerDependencies واختيار إصدار متوافق بدل تجاوز فحص التبعيات دون فهم."
draft: false
---

## ماذا يعني ERESOLVE؟

يظهر عندما لا يستطيع npm بناء شجرة تبعيات تحقق قيود الحزم، وغالبًا بسبب تعارض peerDependencies؛ مثل إضافة تتطلب إصدار React لا يطابق إصدار التطبيق.

## 1. اقرأ تفاصيل التعارض

ركز على الأسطر التي تعرض:
- Found: الإصدار المثبت أو المكتشف.
- Could not resolve dependency.
- اسم الحزمة التي تطلب peer dependency.
- نطاق الإصدار المطلوب.

السطر الأخير وحده لا يكفي؛ تحتاج معرفة الحزمتين والإصدارات.

## 2. افحص الشجرة

```bash
npm ls
npm ls react
npm explain react
```

تعرف من خلالها من أدخل الاعتماد ولماذا.

## 3. افحص التوافق المعلن

```bash
npm view package-name peerDependencies
```

استبدل package-name باسم الحزمة الحقيقي. اختر إصدارًا يدعم إطارك الحالي أو حدّث الإطار بعد مراجعة توافق بقية الحزم.

## 4. حدّث أقل عدد ممكن من الاعتمادات

```bash
npm install package-name@compatible-version
```

القيم في المثال placeholders وليست إصدارًا صالحًا للنسخ. اختر الإصدار بعد مراجعة سجل الحزمة ووثائقها.

ثم شغّل الاختبارات والبناء المتاحين:

```bash
npm ls
npm test
npm run build
```

إذا لم تكن scripts موجودة، لا تفترض وجودها؛ راجع package.json.

## 5. متى تستخدم legacy-peer-deps؟

```bash
npm install --legacy-peer-deps
```

يتجاوز الخيار بعض قواعد peer dependencies أثناء بناء الشجرة، لكنه لا يجعل الحزم متوافقة وقت التشغيل. استخدمه مؤقتًا فقط إذا فهمت التعارض وتملك اختبارات تغطي السلوك المتأثر.

## 6. تجنب force كحل أول

```bash
npm install --force
```

يتجاوز حمايات إضافية وقد ينشئ شجرة غير متوافقة. نجاح التثبيت لا يعني سلامة التطبيق.

## 7. حافظ على lockfile

راجع التغييرات في package.json وpackage-lock.json. ثم اختبر تثبيتًا نظيفًا:

```bash
npm ci
```

يتطلب npm ci lockfile متوافقًا ويعيد إنشاء node_modules وفقه.

## أخطاء شائعة

- استخدام force دون قراءة التعارض.
- حذف lockfile في كل محاولة.
- تحديث جميع الحزم دفعة واحدة.
- ترقية إصدار رئيسي دون مراجعة التغييرات الكاسرة.
- اعتبار اختفاء رسالة ERESOLVE دليل نجاح.

## قائمة تحقق

1. سجل أسماء الحزم والإصدارات المتعارضة.
2. اعرف من يطلب peer dependency.
3. راجع نطاقات التوافق الرسمية.
4. غيّر أقل عدد ممكن من الحزم.
5. اختبر التثبيت النظيف والاختبارات والبناء.

## أسئلة شائعة

### هل ERESOLVE خطأ في npm؟
هو رفض لشجرة تبعيات لا تحقق قيود التوافق المعلنة.

### هل legacy-peer-deps آمن؟
قد يسمح بالتثبيت لكنه لا يضمن التوافق.

### هل أحذف package-lock.json؟
لا تبدأ بذلك؛ قد يؤدي الحذف إلى تغيير إصدارات كثيرة ويصعب تحديد السبب.

## المراجع

- [npm: legacy-peer-deps](https://docs.npmjs.com/cli/v11/using-npm/config#legacy-peer-deps)
- [npm: peerDependencies](https://docs.npmjs.com/cli/v11/configuring-npm/package-json#peerdependencies)
- [npm: npm ls](https://docs.npmjs.com/cli/commands/npm-ls)
- [npm: npm ci](https://docs.npmjs.com/cli/commands/npm-ci)

