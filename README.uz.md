# Founder skill

Biznesni ishga tushirishdan oldin sinab ko'radigan o'n bitta Claude skill. Bepul,
MIT litsenziya, ro'yxatdan o'tish, API kaliti yoki ulanish kerak emas.

[English](README.md) · [To'liq misol](examples/matcha-cafe/)

Ulardan biri sizning direktorlar kengashingiz: Alex Hormozi, Peter Thiel va Steve
Jobs ramkalari asosida ishlaydi. Biri marketing direktori. Biri moliya direktori
(CFO) bo'lib, haqiqiy foyda marjangizni topadi. Yana biri iste'molchilar paneli:
maqsadli mijozingiz asosida 100 ta xaridor-agent yaratadi va biznesingizni 100 ta
xaridor ssenariysidan o'tkazadi.

Shunday qilib, minglab dollar sarflab qiyin yo'l bilan bilib olishdan oldin, qanday
ishga tushirish, qanday sotish va qanday qilib haqiqatan pul topishni bilasiz.

## O'rnatish

Claude Code'da plagin sifatida:

```
/plugin marketplace add shoyim/founder-skill
/plugin install founder-skill@founder-skill
```

Plagin sifatida o'rnatilganda skill'lar `/founder-skill:founder-board` kabi nom
bilan chiqadi. Oddiy `/founder-board` kerak bo'lsa, papkalarni nusxalang:

```bash
git clone https://github.com/shoyim/founder-skill.git
cp -r founder-skill/skills/founder-* ~/.claude/skills/
```

Faqat bitta loyiha uchun: o'sha papkalarni loyihangizdagi `.claude/skills/` ga
nusxalang. Claude Code yo'qmi? Istalgan `SKILL.md` ni chat boshiga joylashtiring,
u rejim sifatida ishlaydi (sub-agentlar va Python vositalari bo'lmaydi, lekin
usul ishlaydi).

Vositalar uchun Python 3.8 yoki undan yangisi kerak. Hech narsa o'rnatish shart
emas.

## O'n bitta skill

| buyruq | rol | nima qiladi |
| --- | --- | --- |
| `/founder-board` | Direktorlar kengashi | Uch a'zo, har biri bitta nashr etilgan ramka orqali (Takliflar: *$100M Offers*; Monopoliya: *Zero to One*; Mahsulot: Isaacsonning *Steve Jobs* kitobi) g'oyani baholaydi, uni nima o'ldirishi mumkinligini aytadi va ovoz beradi. |
| `/founder-competitors` | Raqobatchilar | To'g'ridan-to'g'ri va bilvosita raqobatchilar hamda o'rinbosarlarni ochiq manbalardan topadi: narxlar, joylashuv, mijozlar shikoyatlari, har bir fakt havolasi bilan. |
| `/founder-consumer` | Iste'molchilar paneli | Maqsadli mijozdan xaridor-agentlar to'dasini (standart 100 ta) yaratadi, har birining daromadi, odati va e'tirozi bor. Kim sotib oladi, kim yo'q va nima uchun, hisoblab beradi. |
| `/founder-pricing` | Narx strategi | Panelning narx javoblaridan maqbul narx oralig'ini topadi, raqobatchilar va marja bilan solishtiradi. |
| `/founder-offer` | Taklif arxitektori | Panel e'tirozlariga javob beradigan taklif (bonuslar, kafolat, haqiqiy shoshilinchlik, nom) tuzadi va uni panelda qayta sinaydi. |
| `/founder-cfo` | Moliya direktori | Unit economics: bitta sotuvdan qoladigan pul, haqiqiy foyda marjasi, kunlik zararsizlik nuqtasi, 1-yil oyma-oy, kerakli pul, qoplanish muddati. |
| `/founder-marketing` | Marketing direktori | Pozitsiyalash, xaridorlar ishlatadigan kanallar, sanali 30 kunlik kampaniya, o'nta hook va bitta mijoz uchun to'lash mumkin bo'lgan eng ko'p summa. |
| `/founder-brand` | Brend dizayner | Nom variantlari (tovar belgisi, domen va akkaunt tekshiruvlari bilan), ovoz, va'da va ko'rinish uchun brif. |
| `/founder-ops` | Operatsiyalar | Yetkazib beruvchilar, xodimlar, kundalik tartib, vositalar, ruxsatnomalar va xavflar ro'yxati. Haqiqiy xarajatlarni CFO'ga qaytaradi. |
| `/founder-launch` | Ishga tushirish | Avval arzon real sinov, keyin sanali hisob, ishga tushirish kuni rejasi va birinchi 30 kun. |
| `/founder-plan` | Biznes-reja | Hammasini bitta biznes-rejaga yig'adi va raqamlardan hisoblangan verdikt chiqaradi: Profitable, Not yet yoki Incomplete. |

## Qanday ishlatiladi

Shu tartibda ishga tushiring. Har biri boshqalari loyihangizdagi `founder/`
papkasiga yozganini o'qiydi.

```
board -> competitors -> consumer -> pricing -> offer -> cfo -> marketing -> brand -> ops -> launch -> plan
```

Skill'lar siz qaysi tilda yozsangiz, o'sha tilda javob beradi. Fayl nomlari, JSON
kalitlari va buyruqlar inglizcha qoladi, chunki vositalar ularni o'qiydi.

Istalganini alohida ham ishlatish mumkin. Hali o'ylab yurgan g'oyangizni sinash
uchun `/founder-consumer --quick` (20 ta xaridor) yaxshi boshlanish.

## Vositalar

To'rtta, faqat Python standart kutubxonasi. Hech biri internetga ulanmaydi.

```bash
python3 skills/founder-cfo/unit_economics.py founder/numbers.json --out founder/cfo.md   # marja, zararsizlik, 1-yil
python3 skills/founder-consumer/panel.py init --customer founder/customer.json --pitch founder/pitch.md
python3 skills/founder-pricing/van_westendorp.py founder/panel/answers --price 6.50       # maqbul narx oralig'i
python3 skills/founder-plan/compile.py --dir founder                                     # reja va verdikt
```

Windows'da `python3` o'rniga `python` yoki `py` yozing.

Testlar:

```bash
python3 -m unittest discover -s tests -v
```

## Muhim eslatmalar

**Kengash nashr etilgan ramkalarni qo'llaydi, u o'sha odamlar emas.** Kengash
hech qachon ular nomidan gapirmaydi, ulardan iqtibos keltirmaydi va ular biror
narsani qo'llab-quvvatlaydi deb da'vo qilmaydi. Loyiha ular bilan bog'liq emas.

**Iste'molchilar paneli simulyatsiya, haqiqiy mijozlar emas.** U e'tirozlar,
segmentlar va so'zlarni tez va arzon topish uchun yaxshi, lekin bashorat emas:
til modellari rozi bo'lishga moyil, shuning uchun sotib olish ulushini yuqori
chegara deb o'qing. Katta qarorlarni haqiqiy odamlar bilan tasdiqlang. Panel
javoblarini hech qachon mijoz sharhi sifatida ishlatmang.

**Raqamlar kiritilgan ma'lumotlar qadar yaxshi.** Xarajatlarni yetkazib
beruvchilar bilan, soliq va huquqiy tuzilmani buxgalter bilan tekshiring.

**Bu moliyaviy, huquqiy yoki soliq maslahati emas.**

## Muallif

Jake Schincariol yaratgan, [opusjake.ai](https://opusjake.ai). Bu repo
[Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill)
ning fork'i, [shoyim](https://github.com/shoyim) qo'llab-quvvatlaydi.

## Litsenziya

MIT. Oling, o'zgartiring, ishlating.
