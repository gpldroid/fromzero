---
title: "حل خطأ Cannot read properties of undefined في JavaScript"
date: 2026-12-27
lastmod: 2026-12-27
language_stack: "JavaScript"
error_code: "TypeError: Cannot read properties of undefined"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "دليل تشخيصي لخطأ قراءة خاصية من undefined مع فحص مصدر البيانات والمعالجة الصحيحة للقيم الغائبة."
draft: false
---

## معنى الخطأ

يحدث الخطأ عندما يحاول JavaScript قراءة خاصية من قيمة تساوي `undefined`. في التعبير `user.name` يجب أن يكون `user` كائنًا موجودًا؛ إذا لم تتم تهيئته أو لم تصل البيانات بعد، يظهر `TypeError`.

```js
const user = undefined;
console.log(user.name);
```

رسالة متوقعة:

```text
TypeError: Cannot read properties of undefined (reading 'name')
```

## الأسباب الشائعة

- متغير لم تتم تهيئته.
- استجابة API لا تحتوي المسار المتوقع.
- قراءة البيانات قبل اكتمال طلب غير متزامن.
- البحث عن عنصر لم يُعثر عليه.
- تغير شكل البيانات أو اسم الخاصية.

## ابدأ بالتشخيص

حدد القيمة الواقعة مباشرة قبل النقطة، ثم افحصها:

```js
console.log({ user });
console.log(typeof user);
```

إذا كانت قادمة من API، افحص الاستجابة ولا تفترض شكلها:

```js
const response = await fetch("/api/profile");
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const payload = await response.json();
console.log(payload);
```

لا تسجل رموز الوصول أو البيانات الشخصية في سجلات الإنتاج.

## الحل الأول: تحقق صريح

إذا كانت القيمة إلزامية، أوقف التنفيذ برسالة مفهومة بدل إخفاء الخلل:

```js
function getUserName(user) {
  if (user === null || user === undefined) {
    throw new TypeError("Expected a user object");
  }
  return user.name;
}
```

## الحل الثاني: Optional Chaining

إذا كان غياب القيمة حالة متوقعة:

```js
const displayName = user?.name ?? "زائر";
```

يمنع `?.` محاولة قراءة الخاصية عند `null` أو `undefined`. أما `??` فيستخدم البديل فقط عند غياب القيمة، ولا يستبدل `0` أو `""` مثلما يفعل `||`.

## الحل الثالث: تحقق من عقد API

```js
async function loadProfile() {
  const response = await fetch("/api/profile");
  if (!response.ok) throw new Error(`HTTP ${response.status}`);

  const payload = await response.json();
  if (!payload || typeof payload.user !== "object" || payload.user === null) {
    throw new Error("Invalid profile response: user is missing");
  }
  return payload.user;
}
```

عند التعامل مع API خارجي أو غير موثوق، استخدم مخطط تحقق مثل Zod لضمان بنية البيانات.

## في React: عالج حالات التحميل

```jsx
import { useEffect, useState } from "react";

export function Profile() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();

    async function load() {
      try {
        const response = await fetch("/api/profile", { signal: controller.signal });
        if (!response.ok) throw new Error(`HTTP ${response.status}`);
        const payload = await response.json();
        setUser(payload.user ?? null);
      } catch (cause) {
        if (cause.name !== "AbortError") setError(cause.message || "تعذر التحميل");
      } finally {
        if (!controller.signal.aborted) setLoading(false);
      }
    }

    load();
    return () => controller.abort();
  }, []);

  if (loading) return <p>جارٍ التحميل...</p>;
  if (error) return <p role="alert">{error}</p>;
  if (!user) return <p>لا توجد بيانات.</p>;
  return <h1>{user.name ?? "مستخدم"}</h1>;
}
```

## أخطاء يجب تجنبها

- إضافة `?.` في كل مكان دون معرفة سبب غياب القيمة.
- استخدام `||` عندما تكون الصفر أو السلسلة الفارغة قيمًا صحيحة.
- افتراض أن استجابة HTTP الناجحة تطابق البنية المتوقعة.
- استخدام catch فارغة.
- تعيين كائن فارغ لإسكات الخطأ بينما البيانات مطلوبة.

## قائمة تحقق

1. حدد المتغير الذي يسبق الخاصية.
2. تتبع مكان تهيئته وإسناده.
3. افحص البيانات الفعلية.
4. قرر هل الغياب متوقع أم خطأ في التدفق.
5. اختبر حالتي وجود البيانات وغيابها.

## أسئلة شائعة

### هل Optional Chaining يصلح المشكلة دائمًا؟
لا؛ هو يمنع الاستثناء لكنه لا يضمن وجود البيانات المطلوبة. استخدم تحققًا صريحًا إذا كانت القيمة إلزامية.

### ما الفرق بين null وundefined؟
كلاهما يدل على غياب قيمة. غالبًا undefined تعني أن القيمة لم تُسند أو الخاصية غير موجودة، بينما null قيمة غياب صريحة.

### هل الخطأ خاص بـ React؟
لا، إنه خطأ JavaScript عام ويظهر كثيرًا في الواجهات بسبب البيانات غير المتزامنة.

## المراجع

- [MDN: TypeError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError)
- [MDN: Optional chaining](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Optional_chaining)
- [MDN: Nullish coalescing](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing)
- [React: useEffect](https://react.dev/reference/react/useEffect)

