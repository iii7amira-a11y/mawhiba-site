/*
 * سجل مواهب الطلبة — المصدر المركزي الوحيد لقسم «مبدعونا» في صفحة المواهب الخاصة.
 *
 * طريقة التحديث:
 *  - لإضافة طالب/ة: أضف سطرًا في students بالاسم ورموز المجالات، مثل:
 *      { name: "الاسم الثلاثي", talents: ["drawing", "sports"] }
 *  - الطالب متعدد المواهب يُكتب مرة واحدة فقط، وتُذكر جميع مجالاته في talents.
 *  - لإضافة مجال جديد: أضف عنصرًا في fields برمز id جديد، ثم استخدم الرمز مع الطلبة.
 *  - الأيقونات المتاحة: mic, palette, scissors, masks, bulb, music, sport, pencil, layers, spark
 *
 * الإحصائيات (إجمالي الطلبة، المجالات، المواهب المرصودة، متعددو المواهب) وعدد كل مجال
 * تُحسب تلقائيًا من هذه البيانات، ولا تحتاج إلى تعديل يدوي.
 */
window.TALENT_ROSTER = {
  fields: [
    { id: "oratory", title: "الإلقاء والتعبير", tag: "موهبة تُسمع", icon: "mic",
      description: "حضور واثق وكلمة مؤثرة وتعبير يصل إلى القلوب." },
    { id: "drawing", title: "الرسم والتلوين", tag: "موهبة تُرى", icon: "palette",
      description: "خيال يتحوّل إلى خطوط وألوان تحكي حكايتها." },
    { id: "creative-arts", title: "الفنون الإبداعية والأعمال اليدوية", tag: "إبداع تصنعه الأيدي", icon: "scissors",
      description: "أفكار تتشكّل بالأيدي في أعمال فنية وتصاميم مبتكرة." },
    { id: "acting", title: "التمثيل والأداء المسرحي", tag: "موهبة على الخشبة", icon: "masks",
      description: "أداء معبّر يمنح الشخصيات صوتًا وحياة على المسرح." },
    { id: "innovation", title: "الابتكار والاختراع", tag: "أفكار من أصحابها", icon: "bulb",
      description: "عقول فضولية تحوّل الأسئلة إلى حلول وأفكار جديدة." },
    { id: "voice", title: "الإنشاد والصوت", tag: "موهبة تُطرب", icon: "music",
      description: "أصوات عذبة وأداء جميل يُضفي على المناسبات بهجتها." },
    { id: "sports", title: "الرياضة والحركة", tag: "طاقة وحركة", icon: "sport",
      description: "لياقة وروح رياضية ومهارات حركية تُلهم من حولها." }
  ],
  students: [
    { name: "ريسان سعود العنزي", talents: ["oratory", "acting", "innovation"] },
    { name: "رسيل حامد العنزي", talents: ["oratory", "acting", "voice"] },
    { name: "العنود بدر العنزي", talents: ["drawing"] },
    { name: "سما عبدالعزيز المزيد", talents: ["drawing"] },
    { name: "ريم محمد البراهيم", talents: ["drawing"] },
    { name: "المهره عبدالعزيز المجلاد", talents: ["drawing", "creative-arts", "sports"] },
    { name: "لمار دهام العنزي", talents: ["creative-arts"] },
    { name: "أزيان أحمد العنزي", talents: ["acting"] },
    { name: "ديما محمد العنزي", talents: ["acting"] },
    { name: "مازن رائد العنزي", talents: ["voice"] },
    { name: "ماريا أحمد المزيد", talents: ["sports"] },
    { name: "رهى فلاح العنزي", talents: ["sports"] },
    { name: "قصي فواز الخليوي", talents: ["sports"] },
    { name: "محمد طلال المجلاد", talents: ["sports"] },
    { name: "المزن سعود الحازمي", talents: ["sports"] },
    { name: "راكان فهد الدوسري", talents: ["sports"] },
    { name: "لجين لافي العنزي", talents: ["sports"] }
  ]
};
