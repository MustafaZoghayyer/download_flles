# Password Harvester — Educational Tool / أداة تعليمية

> ⚠️ **DISCLAIMER / تحذير**
>
> **EN:** This project is provided **for educational purposes only**. It is
> intended to be used **exclusively in environments you own or have explicit
> written authorization to test** (e.g., personal lab, CTF, sanctioned
> penetration test). Running it against systems you do not own is **illegal**
> and **unethical**. The authors assume **no liability** for misuse.
>
> **AR:** هذا المشروع مُقدَّم **لأغراض تعليمية فقط**. يُسمح باستخدامه **حصريًا
> في بيئات تملكها أو لديك إذن كتابي صريح لاختبارها** (مختبر شخصي، CTF، اختبار
> اختراق مصرح به). تشغيله ضد أنظمة لا تملكها **غير قانوني** و**غير أخلاقي**.
> المؤلفون **لا يتحملون أي مسؤولية** عن سوء الاستخدام.

---

## 🇬🇧 English

### Overview
This repository demonstrates **how** password-harvesting tools work from a
defensive/educational perspective. It downloads a public tool (LaZagne),
runs it, captures the output, and emails the results — a classic pattern
that defenders need to recognize.

### Why share this?
- Understand attacker tradecraft (TTPs).
- Build better detection rules (EDR, SIEM).
- Teach secure coding (avoid `shell=True`, hardcoded creds, no timeouts).

### Features
- Parameterized CLI (`--email`, `--password`, `--recipient`).
- `--dry-run` for safe testing without sending email.
- Robust logging, timeouts, and error handling.
- Automatic cleanup of downloaded binaries.
- No `shell=True` → prevents command injection.

### Requirements
```bash
pip install -r requirements.txt
Usage
python src/harvester.py --email you@lab.local --password "app-password" --dry-run
 العربية
نظرة عامة
هذا المستودع يوضح كيف تعمل أدوات سرقة كلمات المرور من منظور دفاعي
وتعليمي.

الميزات
واجهة سطر أوامر بمعاملات (--email, --password, --recipient).

                                                                                                                                                                                       --dry-run لاختبار آمن دون إرسال بريد.

تسجيل احترافي، timeouts، ومعالجة أخطاء.

حذف تلقائي للملفات المحمّلة.

بدون shell=True → يمنع حقن الأوامر.

المتطلبات
                                                                                                                                                                                      pip install -r requirements.txt
طريقة الاستخدام
                                                                                                                                    python src/harvester.py --email you@lab.local --password "app-password" --dry-run
                                                                                                                                    
بمجرد إنشاء الملف، إذا قمت برفعه إلى GitHub، سيقوم GitHub تلقائياً بعرض محتوياته بتنسيق جميل في الصفحة الرئيسية للمشروع.
