---
title: "تشخيص وحل github actions failed"
date: 2026-12-26
lastmod: 2026-12-26
language_stack: "GitHub Actions"
error_code: "github-actions-failed"
os_or_runtime: "GitHub Actions"
verified_versions: "لم تسجل إصدارات مختبرة بعد"
summary: "قد تفشل خطوة بناء أو اختبار أو نشر داخل workflow."
draft: false
---

## فهم المشكلة

قد تفشل خطوة بناء أو اختبار أو نشر داخل workflow.

## خطوات التشخيص والحل

افتح أول خطوة فاشلة واقرأ السجل ثم أعد تنفيذ الأمر نفسه محليًا بالإصدار المحدد في workflow.

ابدأ بتحديد البيئة التي يظهر فيها الخطأ، وقارنها ببيئة تعمل. احتفظ بنسخة من الإعدادات قبل التعديل ولا تنفذ تغييرات على الإنتاج دون مراجعة أثرها.

## مثال عملي

```
git status
hugo version
```

## التحقق

أعد تنفيذ العملية الأصلية بعد التعديل وقارن النتيجة بالسجل السابق. عدّل أسماء الملفات والخدمات في المثال لتطابق مشروعك، وسجل إصدارات الأدوات عند الاختبار.

## المرجع

- [الوثائق التقنية](https://docs.github.com/en/actions/monitoring-and-troubleshooting-workflows)
