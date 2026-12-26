---
title: "حل مشكلة CSS Modules لا تعمل"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "CSS"
error_code: "css-modules-not-working"
os_or_runtime: "CSS"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد تكون أسماء الأصناف محلية بينما يستخدم المكوّن اسمًا نصيًا عاديًا."
draft: false
---

## السبب المحتمل

قد تكون أسماء الأصناف محلية بينما يستخدم المكوّن اسمًا نصيًا عاديًا.

## التشخيص والحل

استورد ملف module.css واستخدم خريطة الأصناف الناتجة من أداة البناء.

ابدأ بتحديد الملف والسطر الذي تظهر فيه المشكلة، ثم طبّق التعديل على مثال صغير قبل نقله إلى المشروع.

```js
import styles from './Card.module.css';
export default function Card() { return <div className={styles.card}>بطاقة</div>; }
```

## التحقق

أعد تشغيل الصفحة أو الأمر الذي فشل، وقارن النتيجة برسالة الخطأ الأصلية. راجع إصدار الأدوات ووثائقها إذا اختلف السلوك.

## المرجع

- [الوثائق الرسمية](https://github.com/css-modules/css-modules)
