---
title: "حل خطأ EADDRINUSE: address already in use في Node.js"
date: 2027-01-01
lastmod: 2027-01-01
language_stack: "Node.js / Linux / Windows"
error_code: "EADDRINUSE"
os_or_runtime: "Node.js / JavaScript runtime حسب سياق المقال"
verified_versions: "لم يُسجل إصدار مختبر بعد؛ يلزم التحقق اليدوي قبل النشر"
summary: "تشخيص تعارض المنفذ ومعرفة العملية التي تستخدمه وإيقافها بأمان أو اختيار منفذ آخر."
draft: false
---

## ماذا يعني EADDRINUSE؟

يعني أن التطبيق حاول الاستماع على عنوان ومنفذ يستخدمهما برنامج آخر. يحدث عند تشغيل خادم التطوير مرتين أو بقاء عملية قديمة.

```text
Error: listen EADDRINUSE: address already in use :::3000
```

المنفذ 3000 مثال فقط؛ اعتمد الرقم الظاهر في رسالتك.

## 1. اعرف العملية التي تستخدم المنفذ

Linux:

```bash
sudo lsof -i :3000
sudo ss -ltnp 'sport = :3000'
```

macOS:

```bash
lsof -nP -iTCP:3000 -sTCP:LISTEN
```

Windows PowerShell:

```powershell
Get-NetTCPConnection -LocalPort 3000 -State Listen |
  Select-Object LocalAddress, LocalPort, OwningProcess
```

ثم اعرف اسم العملية باستخدام PID الذي ظهر:

```powershell
Get-Process -Id 1234
```

استبدل الرقم بالمعرف الفعلي.

## 2. أوقف العملية بأمان

أوقف الخادم من نافذته باستخدام Ctrl+C إن أمكن. على Linux أو macOS، وبعد التأكد من هوية العملية:

```bash
kill 1234
```

في PowerShell:

```powershell
Stop-Process -Id 1234
```

لا توقف خدمة نظام أو عملية مشتركة لمجرد أنها تستخدم المنفذ. لا تستخدم الإنهاء القسري إلا كحل أخير وبعد معرفة العملية.

## 3. استخدم منفذًا بديلًا عند الحاجة

إذا كنت تريد تشغيل خادمين، اختر منفذًا آخر. مثال Node.js:

```js
import http from "node:http";

const port = Number(process.env.PORT ?? 3001);
const server = http.createServer((request, response) => {
  response.writeHead(200, { "content-type": "text/plain; charset=utf-8" });
  response.end("FromZero server is running");
});

server.on("error", (error) => {
  console.error("Server failed to start:", error);
  process.exitCode = 1;
});

server.listen(port, "127.0.0.1", () => {
  console.log(`Server listening on http://127.0.0.1:${port}`);
});
```

في Express أو Next.js استخدم آلية تحديد المنفذ التي يوفرها الإطار.

## 4. راجع الإعدادات المرتبطة

إذا كان المنفذ مضبوطًا في CORS أو OAuth callback أو proxy أو Docker، فإن تغييره يتطلب تحديث الأطراف المرتبطة. تأكد من تطابق عنوان العميل والخادم.

## 5. في Docker

```bash
docker ps
```

تحقق من الحاويات التي تنشر المنفذ على الجهاز المضيف. قد يسمح ربط مثل `3001:3000` باستخدام منفذ مضيف مختلف مع إبقاء منفذ الخدمة داخل الحاوية.

## أخطاء شائعة

- قتل PID دون معرفة العملية.
- استخدام صلاحيات مرتفعة بلا داع.
- تغيير منفذ الخادم ونسيان العميل.
- الخلط بين منفذ الحاوية والمضيف.
- إعادة تشغيل الجهاز دون معالجة سبب تشغيل نسختين.

## قائمة تحقق

1. اقرأ المنفذ والعنوان من الخطأ.
2. حدد العملية المالكة.
3. تحقق من أن إيقافها آمن.
4. أوقفها طبيعيًا أو اختر منفذًا بديلًا.
5. اختبر إعدادات proxy وDocker والعميل.

## أسئلة شائعة

### هل إعادة تشغيل الجهاز تحل المشكلة؟
قد تنهي العملية، لكنها لا تعالج السبب إذا كان التطبيق يشغل نسختين تلقائيًا.

### هل يمكن تشغيل عدة خوادم؟
نعم، على منافذ أو عناوين غير متعارضة.

## المراجع

- [Node.js: EADDRINUSE](https://nodejs.org/api/errors.html#eaddrinuse-address-already-in-use)
- [Node.js: net.Server.listen](https://nodejs.org/api/net.html#serverlisten)
- [Microsoft: Get-NetTCPConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection)
- [Docker: Port publishing](https://docs.docker.com/engine/network/port-publishing/)

