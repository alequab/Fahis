<div align="center">

<img src="docs/readme/opening-kufic.svg" width="560" alt="بسم الله الرحمن الرحيم، والصلاة والسلام على رسول الله">

<img src="app/icon.svg" alt="أيقونة فاحص: حرف الفاء بخط كوفي مربع" width="128">

<h4 dir="rtl">فاحص · Fahis</h4>

<p dir="rtl"><b>اعرف ما تقوله سيارتك، من حاسوبك وبمحوّل ELM327 رخيص.</b></p>

<p>See what your car is reporting, on your laptop, with a cheap ELM327 adapter.</p>

<img src="docs/readme/badge-ar-license.svg" alt="الترخيص: مجاني للأفراد"> <img src="docs/readme/badge-ar-lang.svg" alt="اللغة: العربية والإنجليزية"> <img src="docs/readme/badge-ar-ble.svg" alt="بلوتوث: LE"> <img src="docs/readme/badge-ar-tauri.svg" alt="مبني على: Tauri 2"> <img src="docs/readme/badge-ar-python.svg" alt="Python: 3.12"> <img src="docs/readme/badge-ar-platform.svg" alt="المنصة: ويندوز 10 و11">

![Windows](https://img.shields.io/badge/Windows-10%20%7C%2011-0078d4?style=flat-square) ![Python](https://img.shields.io/badge/Python-3.12-3776ab?style=flat-square) ![Tauri](https://img.shields.io/badge/Tauri-2-ffc131?style=flat-square) ![Bluetooth LE](https://img.shields.io/badge/Bluetooth-LE-0082fc?style=flat-square) ![Arabic and English](https://img.shields.io/badge/Arabic%20%7C%20English-4cc38a?style=flat-square) [![Free for individuals](https://img.shields.io/badge/license-free%20for%20individuals-e36209?style=flat-square)](LICENSE)

<p dir="rtl"><a href="#العربية">العربية</a> · <a href="#المزايا">المزايا</a> · <a href="#البدء-السريع">البدء السريع</a> · <a href="#كيف-يعمل">كيف يعمل</a> · <a href="#السلامة-والخصوصية">السلامة والخصوصية</a></p>

<p><a href="#english">English</a> · <a href="#features">Features</a> · <a href="#quick-start">Quick start</a> · <a href="#how-it-works">How it works</a> · <a href="#safety-and-privacy">Safety and privacy</a></p>

</div>

---

<div dir="rtl" lang="ar">

## العربية

كثير من محوّلات ELM327 تعمل بتقنية Bluetooth LE، ولا يعطيها Windows منفذ COM، لذلك لا تجدها معظم برامج OBD-II. أما **فاحص** فيتصل بالمحوّل مباشرة، ويعرض بيانات سيارتك في تطبيق سطح مكتب بالعربية والإنجليزية.

</div>

> [!CAUTION]
> <p dir="rtl"><b>تنبيه:</b> استخدم فاحص على مسؤوليتك. فهو ليس تشخيصًا احترافيًا، ومؤلفه غير مسؤول عن أي ضرر. راجع <a href="#إخلاء-المسؤولية">إخلاء المسؤولية</a>.</p>

<div dir="rtl" lang="ar">

<table>
<tr>
<td width="50%"><img src="docs/overview-ar.png" alt="صفحة النظرة العامة ببيانات محاكاة"><p align="center"><b>نظرة عامة</b></p></td>
<td width="50%"><img src="docs/faults-ar.png" alt="صفحة رموز الأعطال ببيانات محاكاة"><p align="center"><b>رموز الأعطال</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/commands-ar.png" alt="صفحة الأوامر وفيها نتيجة أمر ببيانات محاكاة"><p align="center"><b>الأوامر والنتائج</b></p></td>
<td width="50%"><img src="docs/cars-ar.png" alt="صفحة السيارات المدعومة"><p align="center"><b>السيارات المدعومة</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/home-ar.png" alt="شاشة البداية وفيها الخياران ونسخ السيارات"><p align="center"><b>شاشة البداية</b></p></td>
<td width="50%"><img src="docs/systems-ar.png" alt="صفحة أنظمة السيارة ببيانات محاكاة"><p align="center"><b>أنظمة السيارة</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/recordings-ar.png" alt="تسجيل مفتوح فيه رسوم بيانية لبيانات محاكاة"><p align="center"><b>التسجيلات</b></p></td>
<td width="50%"><img src="docs/check-ar.png" alt="صفحة فحص سيارة مستعملة ببيانات محاكاة"><p align="center"><b>فحص سيارة مستعملة</b></p></td>
</tr>
</table>

<p align="center">الصور من الوضع التجريبي، فالبيانات المعروضة محاكاة.</p>

### المزايا

<table>
<tr>
<td width="50%" valign="top"><b>تطبيق سطح مكتب</b><br>شاشة بداية تختار منها بين المراقبة المباشرة ومسح الأعطال أو حاسوب السيارة، وزر لقطع الاتصال قبل فصل المحوّل بأمان، ونسخ محفوظة من بيانات السيارة لاختبار التطبيق دون سيارة، ثم صفحات: نظرة عامة مع حالة المحوّل، وأنظمة السيارة، وتحليل يرصد الأنماط في القراءات ويقارن الزيارات ويتابع كل عطل ويحفظ القراءات المحيطة بأي خلل جديد، وفحص للسيارة المستعملة يبحث عن علامات على أعطال مخفية، واختبار للبطارية عند التشغيل، وأدوات لحاسوب السيارة ترصد تغيّر برامجه بين الزيارات وتقرأ كل بيانات الهوية التي يشاركها، وحاسوب السيارة، وبيانات مباشرة، ورموز أعطال، وأوامر، وتسجيلات، وسيارات مدعومة، وسيارات محفوظة، وبحث عن رمز، وتقارير، وسجل مباشر مع مراجعة تلقائية.</td>
<td width="50%" valign="top"><b>الأوامر داخل التطبيق</b><br>شغّل فحص البطارية والتقرير والبحث عن الوحدات وغيرها، واقرأ النتيجة في الصفحة نفسها. ويمكنك إيقاف الأمر الطويل قبل أن ينتهي. وتُحفظ التقارير، فيمكنك فتحها أو طباعتها أو حذفها لاحقًا.</td>
</tr>
<tr>
<td valign="top"><b>رموز الأعطال</b><br>المخزّنة والمعلّقة والدائمة، مع أوصاف لنحو 9,500 رمز عام، إضافة إلى السجلات داخل الوحدات والنتائج التفصيلية للاختبارات الذاتية. ويبيّن لكل اختبار انبعاثات ذاتي لم يكتمل ما تحتاج إليه السيارة حتى يكتمل.</td>
<td valign="top"><b>سيارات كثيرة</b><br>قائمة قابلة للبحث تضم نحو 880 ملف سيارة من المجتمع، ويُنزَّل كل ملف عند الحاجة إليه.</td>
</tr>
<tr>
<td valign="top"><b>العربية والإنجليزية</b><br>زر واحد يبدّل اللغة، ويقلب اتجاه التطبيق ليصير من اليمين إلى اليسار.</td>
<td valign="top"><b>حفظ السيارات</b><br>يحفظ كل سيارة تتصل به مع سجل أعطالها وفحوصاتها السابقة ونتائج أوامرها، على جهازك فقط. وتبيّن الرسوم البيانية ما تغيّر من زيارة إلى أخرى.</td>
</tr>
<tr>
<td valign="top"><b>فحص البطارية</b><br>يشرح الجهد بلغة بسيطة، ويعتمد على قراءة السيارة نفسها إذا توفرت.</td>
<td valign="top"><b>مسح محميّ</b><br>لا يعمل مسح الرموز إلا والمحرك متوقف، وبعد أن تكتب <code>CLEAR</code>.</td>
</tr>
<tr>
<td valign="top"><b>البحث عن رمز</b><br>ابحث برمز، أو بكلمات مثل «حساس الأكسجين»، دون الحاجة إلى سيارة. ستجد الأسباب الشائعة والأعراض لأي رمز عام، وخطط إصلاح بالعربية والإنجليزية لنحو 90 رمزًا. وتُرجمت إلى العربية أسباب نحو 1,500 رمز وأعراضها.</td>
<td valign="top"><b>رسوم بيانية</b><br>تابع حتى أربع قيم مباشرة في رسوم بيانية داخل التطبيق.</td>
</tr>
<tr>
<td valign="top"><b>التسجيل وملخص الرحلة</b><br>ابدأ التسجيل وأوقفه من التطبيق، أو دعه يسجّل كل رحلة تلقائيًا. ثم افتح أي تسجيل لترى رسومه البيانية، وكل قيمة في أي لحظة، وما لاحظه فاحص. وكل تسجيل ملف CSV أيضًا.</td>
<td valign="top"><b>تنبيهات</b><br>تحذيرات من ارتفاع الحرارة ومشكلات الشحن وانخفاض البطارية ولمبة فحص المحرك، مع صوت يمكنك إيقافه.</td>
</tr>
<tr>
<td valign="top"><b>مستكشف الحواسيب</b><br>يبيّن أي حواسيب السيارة تستجيب وما يشاركه كل منها، ثم يقرأها مرة أخرى ليعرض ما تغيّر. وهو للقراءة فقط.</td>
<td valign="top"><b>وضع داكن ووضع فاتح</b><br>زر واحد يبدّل بينهما، ويحفظ التطبيق اختيارك. والوضع الفاتح أسهل قراءة في ضوء النهار.</td>
</tr>
<tr>
<td valign="top"><b>فحص سيارة مستعملة</b><br>يبحث عن علامات على أعطال مخفية، مثل رموز مُسحت حديثًا، أو رقم هيكل لا يطابق السيارة، أو عدد مرات تشغيل أقل مما يناسب عمرها. ويمكنك حفظه أو طباعته.</td>
<td valign="top"><b>اختيار المحوّل</b><br>يجد فاحص محوّلات Bluetooth LE المعتادة وحده. وإذا كان لمحوّلك اسم آخر، أو كان يعمل عبر Wi-Fi، فاختره من التطبيق.</td>
</tr>
</table>

### البدء السريع

هناك طريقتان للحصول على فاحص، وكلتاهما تحتاج إلى نظام Windows 10 أو 11، ومحوّل ELM327 يعمل بتقنية Bluetooth LE أو عبر Wi-Fi، وسيارة تستخدم CAN. وتشترط كاليفورنيا CAN في السيارات الجديدة منذ طراز 2008. وإذا كانت سيارتك تستخدم غيره فسيخبرك التطبيق عند الاتصال.

| | التطبيق الجاهز | من الشيفرة المصدرية |
|---|---|---|
| **السعر** | مدفوع، وسيتوفر قريبًا | مجاني للأفراد |
| **التثبيت** | ملف تثبيت واحد، دون أي إعداد | يحتاج إلى Git و‏Python 3.12 و‏Node.js و‏Rust وأدوات C++‎ من Microsoft |
| **المزايا** | المزايا نفسها | المزايا نفسها |

التطبيق الجاهز غير متاح للبيع بعد، وسيدعم شراؤه تطوير فاحص. يمكنك الآن تشغيله من الشيفرة المصدرية بالخطوات التالية.

**للتشغيل من الشيفرة المصدرية:**

</div>

```powershell
git clone https://github.com/alequab/Fahis.git
cd Fahis
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
npm install
npm start
```

<div dir="rtl" lang="ar">

يحتاج ذلك أولًا إلى تثبيت [Rust](https://rustup.rs) و[أدوات Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) مع مكوّن «تطوير سطح المكتب باستخدام C++‎». ويستغرق أول تشغيل بضع دقائق لأنه يبني النافذة.

لتجربته دون سيارة ببيانات محاكاة، شغّل `npm run demo`.

**للاتصال بالسيارة:**

1. وصّل المحوّل بمنفذ OBD-II في السيارة.
2. شغّل المحرك في مكان مفتوح، أو ضع الإشعال على وضع ON.
3. أقرن المحوّل من إعدادات Bluetooth في Windows. إذا طلب رمز PIN فجرّب `1234` أو `0000` أو `6789`. أما محوّل Wi-Fi فاتصل بشبكته بدلًا من ذلك.
4. أوقف Bluetooth في أي هاتف اتصل بالمحوّل من قبل.

يواصل التطبيق البحث عن المحوّل حتى تستجيب السيارة. إذا لم يجد محوّلك، أو كان محوّلك يعمل عبر Wi-Fi، فافتح **لم يُعثر على المحوّل؟ اختره بنفسك**. هناك يمكنك البحث عن الأجهزة القريبة، أو كتابة عنوان محوّل Wi-Fi والضغط على **الاتصال عبر Wi-Fi**. لإيقاف البحث اضغط **إيقاف البحث**. قبل فصل المحوّل اضغط **قطع الاتصال** وانتظر رسالة أن الفصل آمن، وبعدها لا يعيد التطبيق الاتصال حتى تطلب ذلك. وإغلاق النافذة يقطع الاتصال أيضًا.

### كيف يعمل

</div>

```mermaid
flowchart RL
    A["نافذة Tauri"] <-- "قناة خاصة" --> B["خدمة Python"]
    B <-- "Bluetooth LE أو Wi-Fi" --> C["محوّل ELM327"]
    C <-- "OBD-II" --> D["السيارة"]
```

<div dir="rtl" lang="ar">

### السلامة والخصوصية

- **لا تستخدم التطبيق أثناء القيادة.** استخدم &lrm;`.\obd log`&lrm;، أو اجعل أحد الركاب يتابعه.
- **انتبه إلى البطارية.** تُستنزف البطارية عندما يكون الإشعال يعمل والمحرك متوقفًا. افصل المحوّل عند الانتهاء.
- **مسح الرموز لا يصلح العطل.** وهو يمحو أيضًا بيانات الأعطال المحفوظة ويعيد ضبط اختبارات الانبعاثات الذاتية.
- **كل الأوامر ما عدا `clear` تقرأ البيانات فقط.**
- **بياناتك على جهازك.** تتصل النافذة بخدمتها الخلفية عبر قناة خاصة دون خادم ويب أو منفذ شبكة مفتوح. وتنزيل ملف سيارة هو المرة الوحيدة التي يتصل فيها التطبيق نفسه بالإنترنت. ومع محوّل Wi-Fi يتصل التطبيق أيضًا بالمحوّل عبر شبكة المحوّل نفسه.
- **نسخ السيارات والسيارات المحفوظة والتقارير تتضمن رقم الهيكل.** تبقى على جهازك، فلا تشاركها مع من لا تثق به، ويمكنك حذفها من التطبيق. ويظهر رقم الهيكل أيضًا في الصفحات التي تطبعها أثناء الاتصال بالسيارة.
- **التسجيلات لا تتضمن رقم الهيكل،** لكنها تبيّن أوقات قيادتك. ويحفظ التطبيق تلقائيًا القراءات المحيطة بأي خلل جديد، لكنه لا يسجّل كل رحلة إلا إذا فعّلت ذلك. وتُحفظ التسجيلات في مجلد &lrm;`logs\`&lrm;، ويفتحه زر **فتح المجلد** في صفحة التسجيلات. ويمكنك حذفها من التطبيق.

### ما يجب معرفته

- اختُبر مع محوّل BLE واحد يعرّف نفسه بأنه `ELM327 v2.1` على سيارتين من Kia، إحداهما بنزين والأخرى ديزل. ومعظم السيارات في القائمة لم تُختبر.
- اختُبرت الأوامر التي تُشغَّل من صفحة الأوامر على سيارة حقيقية واحدة، وهي سيارة البنزين. أما `clear` و`starttest` فلم يُشغَّلا على أي سيارة حتى الآن.
- لم يُجرَّب أحدث ما في التطبيق حتى الآن إلا ببيانات محاكاة، لا مع سيارة: التصميم الجديد للنافذة، والتسجيل التلقائي، وإيقاف الأوامر، وما يحتاج إليه كل اختبار ذاتي، وصوت التحذير، ومنع Windows من الدخول في وضع السكون، واختيار المحوّل.
- جُرّبت صفحة التسجيلات والرسوم البيانية بين الزيارات على تسجيلات وزيارات محفوظة من سيارات حقيقية.
- لم تُجرَّب محوّلات Wi-Fi، ولا محوّلات Bluetooth LE الأخرى، ولا السيارات التي تستخدم CAN بعناوين 29 بت. ودعمها مبني على أوصاف منشورة.
- اختُبرت الرسوم البيانية والتسجيل من التطبيق والقراءات السابقة على سيارة البنزين. أما ظهور عطل أثناء الجلسة والتنبيه المؤجل لمشكلات الشحن فلم يُختبرا حتى الآن إلا دون سيارة. وحدود التنبيهات إرشادات عامة، وليست حدودًا لسيارة بعينها.
- قد لا تستجيب إحدى الوحدات أحيانًا رغم تكرار الطلب، وعندها يوضّح التطبيق ذلك، فأعد المحاولة قبل أن تعتبرها خالية من الأعطال.
- في السيارتين المختبرتين لم يستجب إلا وحدتا المحرك وناقل الحركة، فلم تُقرأ أعطال ABS والوسائد الهوائية والهيكل. وتختلف النتائج من سيارة إلى أخرى.

<details>
<summary><b>أوامر الطرفية</b></summary>

<br>

أغلق التطبيق قبل تشغيل أمر في الطرفية، لأن المحوّل يخدم برنامجًا واحدًا في كل مرة.

| الأمر | ماذا يفعل |
|---|---|
| &lrm;`.\obd report`&lrm; | يقرأ كل البيانات مرة واحدة ويحفظها في مجلد &lrm;`reports\`&lrm; |
| &lrm;`.\obd info`&lrm; | المحوّل والجهد ولمبة فحص المحرك والاختبارات الذاتية |
| &lrm;`.\obd battery`&lrm; | جهد البطارية مع شرح بلغة بسيطة |
| &lrm;`.\obd starttest`&lrm; | يراقب جهد البطارية وأنت تشغّل المحرك |
| &lrm;`.\obd codes`&lrm; | رموز الأعطال المخزّنة والمعلّقة والدائمة |
| &lrm;`.\obd scan`&lrm; | يبحث عن وحدات أخرى ويقرأ رموز أعطالها إذا سُمح بذلك |
| &lrm;`.\obd ecuread`&lrm; | يقرأ كل بيانات الهوية التي يشاركها كل حاسوب |
| &lrm;`.\obd explore`&lrm; | يرسم خريطة للحواسيب التي تستجيب وما يشاركه كل منها |
| &lrm;`.\obd exploredeep`&lrm; | مثل `explore`، ويجرّب أيضًا نطاقات أرقام الشركة المصنعة |
| &lrm;`.\obd exploreagain`&lrm; | يقرأ بنود آخر خريطة مرة أخرى ويبيّن ما تغيّر |
| &lrm;`.\obd cars`&lrm; | يعرض السيارات المحفوظة على هذا الجهاز |
| &lrm;`.\obd profiles toyota`&lrm; | يبحث في قائمة ملفات السيارات |
| &lrm;`.\obd profile --name kia-picanto --year 2017`&lrm; | يقرأ قيمًا إضافية لسيارتك، وينزّل ملفها عند الحاجة |
| &lrm;`.\obd live`&lrm; | القيم المباشرة في الطرفية |
| &lrm;`.\obd log`&lrm; | القيم المباشرة مع حفظها بصيغة CSV في مجلد &lrm;`logs\`&lrm; |
| &lrm;`.\obd clear`&lrm; | يمسح رموز الأعطال بعد أن يطلب منك التأكيد |

**الخيارات**

- ‏&lrm;`--lang ar`&lrm; أو &lrm;`--lang en`&lrm; يحدد اللغة ويحفظها، ويُكتب قبل الأمر، مثل &lrm;`.\obd --lang ar report`&lrm;.
- ‏&lrm;`--address AA:BB:CC:DD:EE:FF`&lrm; يختار محوّلًا محددًا، ويُكتب قبل الأمر. ولمحوّل Wi-Fi اكتب عنوانه ومنفذه، مثل &lrm;`--address 192.168.0.10:35000`&lrm;.
- ‏&lrm;`--interval 1`&lrm; يحدد عدد الثواني بين القراءات، و&lrm;`--samples 20`&lrm; يوقف البرنامج بعد 20 قراءة، للأمرين `live` و`log`.
- ‏&lrm;`.\obd profiles --get toyota-camry`&lrm; ينزّل ملف السيارة الآن لتستخدمه لاحقًا دون إنترنت.

</details>

<details>
<summary><b>كل الحدود</b></summary>

<br>

- لم يُنشر برنامج التثبيت الجاهز بعد، لذلك يعمل التطبيق من الشيفرة المصدرية.
- قيم ملفات السيارات مصدرها بيانات المجتمع، وقد لا تطابق سنة سيارتك بالضبط، وقد لا ينطبق بعضها على سيارتك أصلًا.
- يتخطى `profile` الأوامر التي لا يستطيع إرسالها بأمان أو لا يدعمها: وهي التي تفتح جلسة تشخيص خاصة، والتي تستخدم عناوين 29 بت أو العناوين الموسّعة. ولا يعمل `profile` على سيارة تستخدم CAN بعناوين 29 بت.
- يدعم فاحص السيارات التي تستخدم CAN فقط، ولا يدعم المحوّلات التي تعمل بتقنية Bluetooth التقليدية أو USB.
- يمنع التطبيق Windows من الدخول في وضع السكون أثناء التسجيل، أو عندما يعمل المحرك، أو أثناء تنفيذ أمر. وقد تنطفئ الشاشة مع ذلك.
- تغطي أوصاف رموز الأعطال نحو 9,500 رمز عام. وتغطي أسماء الرموز الخاصة بالشركات نحو 6,600 رمز لـ 32 شركة بالإنجليزية، وتتفاوت التغطية كثيرًا، فلكيا 76 رمزًا فقط ولا توجد قائمة لهيونداي. ويظهر التصنيف فقط لما عدا ذلك.
- تعرض خطط الإصلاح خطوات عامة وتقديرات أمريكية للتكلفة، وهي للاطلاع ولا تغني عن دليل الخدمة.
- في العربية تُرجمت أسماء نحو 80 رمز عطل شائعًا، وأسباب نحو 1,500 رمز وأعراضها. وتبقى أسماء بقية الرموز وأسبابها وأعراضها، وأسماء قيم ملفات السيارات، بالإنجليزية.
- قد تظهر العربية بشكل سيئ في طرفية Windows. التطبيق وملفات التقارير أفضل لقراءتها.
- تسرد سيارات قليلة حساسات الأكسجين بطريقة قياسية ثانية (PID 1D). وفي هذه السيارات يعطي التطبيق بعض الحساسات اسمًا خاطئًا، فيظهر الحساس الأول في البنك 2 باسم B1S3.
- قد تكون قراءة الجهد من المحوّل غير دقيقة: ففي الإعداد الذي جرى اختباره كانت أعلى بنحو 1 فولت من قراءة وحدة السيارة.

</details>

<details>
<summary><b>التطوير وملفات المشروع</b></summary>

<br>

شغّل الاختبارات التي لا تحتاج إلى سيارة أو محوّل بالأمر &lrm;`.venv\Scripts\python -m unittest test_obd_tool`&lrm;

| الملف | وظيفته |
|---|---|
| `obd_tool.py` | الاتصال بالمحوّل وتفسير بيانات OBD-II والأوامر |
| `car_modules.py` | البحث عن الوحدات وتفسير ملفات السيارات |
| `car_explorer.py` | خريطة حواسيب السيارة وما يشاركه كل منها |
| `garage.py` | سجلات السيارات المحفوظة |
| `car_systems.py` | توزيع القراءات والأعطال على أنظمة السيارة |
| `car_copy.py` | حفظ نسخة من بيانات السيارة وتشغيل التطبيق منها |
| `car_analysis.py` | رصد الأنماط في القراءات طوال الاتصال |
| `car_recordings.py` | قراءة التسجيلات المحفوظة وحذفها |
| `car_selftests.py` | ما يحتاج إليه كل اختبار انبعاثات ذاتي حتى يكتمل |
| `car_address.py` | عناوين حواسيب السيارة على CAN، بطول 11 بت و29 بت |
| `settings.py` | اختياراتك المحفوظة، مثل اللغة والمحوّل |
| `i18n.py` | النصوص العربية والإنجليزية |
| `bridge.py` | القناة الخاصة بين النافذة والخدمة الخلفية |
| &lrm;`app/`&lrm; | صفحات التطبيق والأيقونة |
| &lrm;`src-tauri/`&lrm; | نافذة سطح المكتب، مكتوبة بلغة Rust |
| `demo.py` | محوّل محاكاة للوضع التجريبي |
| `dtc_codes.py` | البحث عن أوصاف رموز الأعطال |
| &lrm;`profiles\`&lrm; | قائمة السيارات وملف Kia Picanto، من OBDb |
| &lrm;`data\`&lrm; | أوصاف رموز الأعطال من OBDex، وأسماء رموز الشركات من dtc-database، وخطط الإصلاح من MechanicDB |
| `paths.py` | يحدد مكان حفظ بيانات المستخدم |
| `obd.bat` | يشغّل أوامر الطرفية |
| `build.bat` | يبني ملف تثبيت Windows |
| `test_obd_tool.py` | اختبارات لا تحتاج إلى سيارة أو محوّل |
| [`docs/CODE_NOTES.md`](docs/CODE_NOTES.md) | أسباب ما في الشيفرة، وما لوحظ على سيارات حقيقية ومحوّل حقيقي، بالإنجليزية |

</details>

### إخلاء المسؤولية

يُقدَّم فاحص **كما هو، دون أي ضمان**، و**تستخدمه على مسؤوليتك الخاصة**.

- مؤلف فاحص **غير مسؤول** عن أي ضرر يلحق بسيارتك أو بالمحوّل أو بحاسوبك أو ببياناتك، ولا عن أي إصابة أو تكلفة أو خسارة تنتج عن استخدامه، بما في ذلك ما يحدث بعد مسح رموز الأعطال.
- فاحص **ليس تشخيصًا احترافيًا** ولا يغني عن فحص ميكانيكي مؤهل. والأوصاف والتلميحات وخطط الإصلاح فيه إرشادية وقد تكون خاطئة أو لا تنطبق على سيارتك.
- **لا تستخدمه أثناء القيادة**، والتزم بالقوانين المعمول بها حيث تعيش، ومنها قوانين الانبعاثات.
- لا صلة لفاحص بشركة Kia أو Hyundai أو أي شركة سيارات أخرى، ولم تعتمده أي منها، وأسماؤها علامات تجارية لأصحابها.

الشروط الكاملة في ملف [LICENSE](LICENSE).

### الترخيص

يمكن **للأفراد** استخدام الشيفرة المصدرية لفاحص وتعديلها ومشاركتها مجانًا للأغراض الشخصية. **ولا يحق للشركات والمؤسسات استخدامه** بدون إذن كتابي، ويشمل ذلك العاملين لحسابهم الخاص والأعمال الفردية عند استخدامه في عملهم، ولو اشتروا التطبيق الجاهز. ولا يجوز لأي شخص آخر بيعه.

**التطبيق الجاهز** سيبيعه صاحب الحقوق للاستخدام الشخصي، ولا يجوز بيع ملف التثبيت أو مشاركته أو نشره. راجع ملف [LICENSE](LICENSE) للاطلاع على الشروط كاملة، والنص الإنجليزي هو المعتمد.

بسبب هذه القيود، يُعد فاحص مشروعًا متاح الشيفرة المصدرية (source-available) وليس مفتوح المصدر بالمعنى المعروف. وتبقى المكونات الخارجية المضمنة فيه خاضعة لرخصها الخاصة، وهي مذكورة في [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

</div>

---

## English

Many ELM327 adapters are Bluetooth LE. Windows gives them no COM port, so most OBD-II programs can't find them. **Fahis** talks to the adapter directly and shows your car's data in a desktop app, in Arabic and English.

> [!CAUTION]
> **Warning:** Use Fahis at your own risk. It isn't a professional diagnosis, and its author isn't responsible for any damage. See the [disclaimer](#disclaimer).

<table>
<tr>
<td width="50%"><img src="docs/overview-en.png" alt="The Overview page with simulated data"><p align="center"><b>Overview</b></p></td>
<td width="50%"><img src="docs/faults-en.png" alt="The Fault codes page with simulated data"><p align="center"><b>Fault codes</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/commands-en.png" alt="The Commands page showing a command result with simulated data"><p align="center"><b>Commands and results</b></p></td>
<td width="50%"><img src="docs/cars-en.png" alt="The Supported cars page"><p align="center"><b>Supported cars</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/home-en.png" alt="The start screen with its two choices and car copies"><p align="center"><b>Start screen</b></p></td>
<td width="50%"><img src="docs/systems-en.png" alt="The Car systems page with simulated data"><p align="center"><b>Car systems</b></p></td>
</tr>
<tr>
<td width="50%"><img src="docs/recordings-en.png" alt="An open recording with graphs of simulated data"><p align="center"><b>Recordings</b></p></td>
<td width="50%"><img src="docs/check-en.png" alt="The Used-car check page with simulated data"><p align="center"><b>Used-car check</b></p></td>
</tr>
</table>

<p align="center">Screenshots are from demo mode, so the data is simulated.</p>

### Features

<table>
<tr>
<td width="50%" valign="top"><b>Desktop app</b><br>A start screen to choose live monitoring and fault clearing or the ECU section, a Disconnect button for unplugging the adapter safely, and saved car copies for testing with no car. Then pages for: overview with adapter status, car systems, an analysis that spots patterns in the readings, compares visits, follows each fault and saves the readings around any new problem, a used-car check that looks for signs of hidden faults, a battery start test, ECU tools that spot software changes between visits and read every identity item the computers share, ECU details, live data, fault codes, commands, recordings, supported cars, saved cars, code lookup, reports, and a live log with an automatic review.</td>
<td width="50%" valign="top"><b>Commands in the app</b><br>Run a battery check, report, module scan and more, and read the result on the page. You can stop a long command before it ends. Reports are saved, so you can open, print or delete them later.</td>
</tr>
<tr>
<td valign="top"><b>Fault codes</b><br>Stored, pending and permanent, with descriptions for about 9,500 generic codes, plus the records inside modules and detailed self-test results. For each emissions self-test that hasn't finished, it says what the car needs to finish it.</td>
<td valign="top"><b>Many cars</b><br>A searchable catalog of about 880 community car profiles, downloaded when you need one.</td>
</tr>
<tr>
<td valign="top"><b>Arabic and English</b><br>One button switches language and flips the app to right-to-left.</td>
<td valign="top"><b>Saved cars</b><br>Remembers each car that connects, with its fault history, past tests and command results, on your laptop only. Graphs show what changed from visit to visit.</td>
</tr>
<tr>
<td valign="top"><b>Battery check</b><br>Explains the voltage in plain language, using the car's own reading when available.</td>
<td valign="top"><b>Protected clearing</b><br>Clearing codes only works with the engine off, and after you type <code>CLEAR</code>.</td>
</tr>
<tr>
<td valign="top"><b>Code lookup</b><br>Search by a code, or by words such as "oxygen sensor", with no car needed. You get common causes and symptoms for any generic code, and repair plans in Arabic and English for about 90 codes. The causes and symptoms of about 1,500 codes are also in Arabic.</td>
<td valign="top"><b>Live graphs</b><br>Follow up to four live values on graphs inside the app.</td>
</tr>
<tr>
<td valign="top"><b>Recording and trip summary</b><br>Start and stop recording from the app, or let it record every drive by itself. Then open any recording to see its graphs, every value at any moment, and what Fahis noticed. Each recording is also a CSV file.</td>
<td valign="top"><b>Alerts</b><br>Warnings for overheating, charging problems, a low battery and the check engine light, with a sound you can turn off.</td>
</tr>
<tr>
<td valign="top"><b>ECU explorer</b><br>Shows which of the car's computers answer and what each one shares, then reads them again to show what changed. It only reads.</td>
<td valign="top"><b>Dark and light modes</b><br>One button switches between them, and the app remembers your choice. Light mode is easier to read in daylight.</td>
</tr>
<tr>
<td valign="top"><b>Used-car check</b><br>Looks for signs of hidden faults, such as codes cleared recently, a VIN that doesn't match the car, or fewer engine starts than its age suggests. You can save it or print it.</td>
<td valign="top"><b>Choosing an adapter</b><br>Fahis finds the usual Bluetooth LE adapters by itself. If yours has another name, or uses Wi-Fi, choose it in the app.</td>
</tr>
</table>

### Quick start

There are two ways to get Fahis. Both need Windows 10 or 11, an ELM327 adapter that uses Bluetooth LE or Wi-Fi, and a car that uses CAN. California has required CAN on new cars since the 2008 model year. If your car uses something else, the app tells you when you connect.

| | Ready-made app | From source |
|---|---|---|
| **Price** | Paid, coming soon | Free for individuals |
| **Install** | One installer, no setup | Needs Git, Python 3.12, Node.js, Rust and Microsoft's C++ Build Tools |
| **Features** | The same | The same |

The ready-made app isn't on sale yet, and buying it will support Fahis's development. For now, you can run it from source with the steps below.

**To run from source:**

```powershell
git clone https://github.com/alequab/Fahis.git
cd Fahis
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
npm install
npm start
```

This first needs [Rust](https://rustup.rs) and [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) with "Desktop development with C++". The first start takes a few minutes, as it builds the window.

To try it with simulated data and no car, run `npm run demo`.

**To connect to a car:**

1. Plug the adapter into the car's OBD-II port.
2. Start the engine outdoors, or turn the ignition ON.
3. Pair the adapter in Windows Bluetooth settings. If it asks for a PIN, try `1234`, `0000` or `6789`. For a Wi-Fi adapter, join its network instead.
4. Turn off Bluetooth on any phone that has connected to the adapter.

The app keeps looking for the adapter until the car answers. If it doesn't find yours, or yours uses Wi-Fi, open **Adapter not found? Choose it yourself**. There you can look for nearby devices, or type a Wi-Fi adapter's address and press **Connect over Wi-Fi**. To stop the search, press **Stop looking**. Before unplugging the adapter, press **Disconnect** and wait for the message that it's safe. After that the app doesn't reconnect until you ask. Closing the window disconnects too.

### How it works

```mermaid
flowchart LR
    A["Tauri window"] <-- "private pipe" --> B["Python backend"]
    B <-- "Bluetooth LE or Wi-Fi" --> C["ELM327 adapter"]
    C <-- "OBD-II" --> D["Your car"]
```

### Safety and privacy

- **Don't use the app while driving.** Use `.\obd log`, or have a passenger watch it.
- **Watch your battery.** With the ignition on and the engine off, the battery drains. Unplug the adapter when you finish.
- **Clearing codes doesn't fix a fault.** It also erases saved fault data and resets the emissions self-tests.
- **Every command except `clear` only reads data.**
- **Your data stays on your laptop.** The window talks to its backend through a private pipe, with no web server or open network port. Downloading a car profile is the only time the app itself goes online. With a Wi-Fi adapter, the app also connects to the adapter over the adapter's own network.
- **Car copies, saved cars and reports include the VIN.** They stay on your laptop, so don't share them with anyone you don't trust. You can delete them in the app. Pages you print while connected to the car show the VIN too.
- **Recordings don't include the VIN,** but they show when you drove. The app saves the readings around a new problem by itself, but it records every drive only if you turn that on. Recordings are saved in `logs\`, which **Open the folder** on the Recordings page opens. You can delete them in the app.

### Good to know

- It's been tested with one BLE adapter reporting `ELM327 v2.1` on two Kia cars, one gasoline and one diesel. Most cars in the catalog are untested.
- Commands run from the Commands page have been tested on one real car, the gasoline one. `clear` and `starttest` haven't been run on any car yet.
- The newest parts have only been tried with simulated data so far, not with a car: the window's new design, recording by itself, stopping a command, what each self-test needs, the warning sound, keeping Windows awake, and choosing an adapter.
- The recordings page and the graphs from visit to visit have been tried on recordings and saved visits from real cars.
- Wi-Fi adapters, other Bluetooth LE adapters, and cars that use 29-bit CAN haven't been tried. Support for them follows published descriptions.
- Live graphs, recording from the app and past readings have been tested on the gasoline car. A fault appearing during a session and the delayed charging alert have only been tested offline so far. Alert limits are general guides, not limits for a specific car.
- A module sometimes doesn't answer even after repeated requests. The app says when this happens, so try again before assuming it has no faults.
- On both tested cars, only the engine and transmission modules answered, so ABS, airbag and body faults weren't readable. Results depend on the car.

<details>
<summary><b>Terminal commands</b></summary>

<br>

Close the app before running a command in a terminal, because the adapter serves one program at a time.

| Command | What it does |
|---|---|
| `.\obd report` | Reads everything once and saves it in `reports\` |
| `.\obd info` | Adapter, voltage, check engine light and self-tests |
| `.\obd battery` | Battery voltage with a plain-language explanation |
| `.\obd starttest` | Watches the battery voltage while you start the engine |
| `.\obd codes` | Stored, pending and permanent fault codes |
| `.\obd scan` | Looks for other modules and reads their fault codes where allowed |
| `.\obd ecuread` | Reads every identity item each computer shares |
| `.\obd explore` | Maps which computers answer and what each one shares |
| `.\obd exploredeep` | Like `explore`, and also tries the maker's own number ranges |
| `.\obd exploreagain` | Reads the items in the last map again and shows what changed |
| `.\obd cars` | Lists cars saved on this laptop |
| `.\obd profiles toyota` | Searches the car profile catalog |
| `.\obd profile --name kia-picanto --year 2017` | Reads extra values for your car, downloading its profile if needed |
| `.\obd live` | Live values in the terminal |
| `.\obd log` | Live values, saved as CSV in `logs\` |
| `.\obd clear` | Clears fault codes, after asking you to confirm |

**Options**

- `--lang ar` or `--lang en` sets the language and remembers it. It goes before the command, such as `.\obd --lang ar report`.
- `--address AA:BB:CC:DD:EE:FF` picks a specific adapter. It goes before the command. For a Wi-Fi adapter, give its address and port, such as `--address 192.168.0.10:35000`.
- `--interval 1` sets the seconds between readings, and `--samples 20` stops after 20 readings, for `live` and `log`.
- `.\obd profiles --get toyota-camry` downloads a profile now, so you can use it later without internet.

</details>

<details>
<summary><b>All limits</b></summary>

<br>

- The ready-made installer isn't published yet, so the app is run from source.
- Profile values come from community data and may not match your car's exact year, and some may not apply to your car at all.
- `profile` skips commands it can't send safely or doesn't support: those that open a special diagnostic session, and those using 29-bit or extended addressing. `profile` doesn't run on a car that uses 29-bit CAN.
- Fahis only supports cars that use CAN. It doesn't support classic Bluetooth or USB adapters.
- The app keeps Windows awake while it records, while the engine runs, and while it runs a command. The screen may still turn off.
- Fault code descriptions cover about 9,500 generic codes. Manufacturer code names cover about 6,600 codes for 32 makes, in English. Coverage varies widely: Kia has only 76 codes, and there's no Hyundai list. Anything else only shows a category.
- Repair plans give general steps and US cost estimates. They're for reference and don't replace a service manual.
- In Arabic, the names of about 80 common fault codes are translated, and the causes and symptoms of about 1,500 codes. Others, and profile value names, stay in English.
- Arabic may display poorly in the Windows terminal. The app and saved report files are better for reading it.
- A few cars list their oxygen sensors in a second standard way (PID 1D). On those cars the app gives some sensors the wrong name: the first sensor of bank 2 shows as B1S3.
- The adapter's own voltage reading can be off: on the tested setup it read about 1 V above the car's module.

</details>

<details>
<summary><b>Development and project files</b></summary>

<br>

Run the offline tests, which don't need a car or adapter:

```powershell
.venv\Scripts\python -m unittest test_obd_tool
```

| File | Purpose |
|---|---|
| `obd_tool.py` | Adapter connection, OBD-II decoding and commands |
| `car_modules.py` | Module scan and car profile decoding |
| `car_explorer.py` | Maps the car's computers and what each one shares |
| `garage.py` | Saved car records |
| `car_systems.py` | Sorts readings and faults into car systems |
| `car_copy.py` | Saves a copy of a car's data and runs the app from it |
| `car_analysis.py` | Spots patterns in the readings over a connection |
| `car_recordings.py` | Reads and deletes saved recordings |
| `car_selftests.py` | What each emissions self-test needs before it can finish |
| `car_address.py` | Addresses of the car's computers on CAN, 11-bit and 29-bit |
| `settings.py` | Your saved choices, such as the language and the adapter |
| `i18n.py` | English and Arabic text |
| `bridge.py` | Private pipe between the window and the backend |
| `app/` | The app's pages and the icon |
| `src-tauri/` | The desktop window, written in Rust |
| `demo.py` | Simulated adapter for demo mode |
| `dtc_codes.py` | Fault code lookups |
| `profiles\` | Car catalog and the Kia Picanto profile, from OBDb |
| `data\` | Fault code descriptions from OBDex, manufacturer code names from dtc-database and repair plans from MechanicDB |
| `paths.py` | Sets where user data is saved |
| `obd.bat` | Runs the terminal commands |
| `build.bat` | Builds the Windows installer |
| `test_obd_tool.py` | Offline tests |
| [`docs/CODE_NOTES.md`](docs/CODE_NOTES.md) | Why the code does what it does, and what was seen on real cars and a real adapter |

</details>

### Disclaimer

Fahis is provided **as is, without any warranty**, and **you use it at your own risk**.

- Its author **isn't responsible** for any damage to your car, adapter, computer or data, or for any injury, cost or loss that comes from using it, including after clearing fault codes.
- Fahis **isn't a professional diagnosis** and doesn't replace a qualified mechanic. Its descriptions, hints and repair plans are guidance and may be wrong or not apply to your car.
- **Don't use it while driving**, and follow the laws where you live, including emissions laws.
- Fahis isn't connected with or endorsed by Kia, Hyundai or any other car maker. Their names are trademarks of their owners.

The full terms are in the [LICENSE](LICENSE) file.

### License

Fahis's source code is free for **individuals** to use, modify and share for personal purposes. **Companies and organizations may not use it** without written permission, including freelancers and one-person businesses using it for their work, even if they buy the ready-made app. Nobody else may sell it.

The **ready-made app** will be sold by the copyright holder for personal use, and its installer may not be sold, shared or posted. See [LICENSE](LICENSE) for the full terms.

Because of these limits, Fahis is source-available rather than open source. The third-party components it includes keep their own licenses, listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
