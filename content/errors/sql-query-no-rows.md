---
title: "تشخيص وحل sql query no rows"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "SQL"
error_code: "sql-query-no-rows"
os_or_runtime: "SQL"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد تستبعد شروط WHERE أو JOIN كل الصفوف."
draft: false
---

## فهم المشكلة

قد تستبعد شروط WHERE أو JOIN كل الصفوف.

## التشخيص والحل

ابدأ باستعلام بسيط ثم أضف الشروط تدريجيًا. استخدم IS NULL بدل = NULL.

ابدأ في بيئة تطوير مطابقة للبيئة التي ظهر فيها الخطأ. احتفظ برسالة الخطأ كاملة بعد إزالة البيانات الحساسة، وقارن الإعدادات والمخطط قبل إجراء تغييرات.

## مثال عملي

```
SELECT * FROM orders WHERE shipped_at IS NULL;
```

## التحقق

أعد تنفيذ العملية التي فشلت بعد تطبيق الحل، وتأكد من النتيجة المتوقعة. سجّل إصدار الأدوات المستخدمة عند اختبار المثال؛ قد تحتاج الأمثلة إلى أسماء الجداول أو الملفات الموجودة في مشروعك.

## المرجع

- [الوثائق التقنية](https://www.postgresql.org/docs/current/queries-table-expressions.html)
