import html
src = open('/workspace/bolisa/index.html', encoding='utf-8').read()
CSS = src.split('<style>')[1].split('</style>')[0]

def card(n, t, d):
    return '<div class="card"><div class="n">%s</div><div class="t">%s</div><div class="d">%s</div></div>' % (n, html.escape(t), html.escape(d))

def section(title, cards, cls='cards'):
    return '<section class="sec"><h2>%s</h2><div class="%s">%s</div></section>' % (html.escape(title), cls, ''.join(cards))

def faq(title, items):
    rows = ''.join('<div class="row"><p class="q">%s</p><p class="a">%s</p></div>' % (html.escape(q), html.escape(a)) for q, a in items)
    return '<section class="sec faq"><h2>%s</h2>%s</section>' % (html.escape(title), rows)

WA = 'https://wa.me/201041665487?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B9%D9%85%D9%84%20%D8%B5%D9%81%D8%AD%D8%A9%20%D8%B4%D8%B1%D9%88%D8%B7%20%D9%84%D9%85%D8%AA%D8%AC%D8%B1%D9%8A'

secs = [
    section('من غير شروط، كل خلاف بيتحسم ضدك', [
        card('1', '«أرجع امتى؟»', 'مفيش مدة مكتوبة = أي مدة يطلبها'),
        card('2', 'مين يدفع الرجوع', 'كل مرة بتتفق من الأول'),
        card('3', 'الخصوصية', 'عميل بيسأل بتعملوا ببياناتي إيه'),
        card('4', 'الثقة', 'صفحة شروط بتبان أأمن من كلام في الشات'),
    ], 'cards'),
    section('الصفحة فيها إيه', [
        card('1', 'الاستبدال والاسترجاع', 'مدة، شروط، مين بيدفع الشحن'),
        card('2', 'الشحن والتوصيل', 'المحافظات والمدة والتأخير'),
        card('3', 'الدفع', 'الطرق والسعر شامل إيه'),
        card('4', 'الخصوصية', 'البيانات اللي بتاخدها وليه'),
        card('5', 'التواصل', 'رقمك ومواعيد الرد'),
        card('6', 'نسخة جاهزة', 'تنسخها أو تطبعها PDF'),
    ], 'cards three'),
    section('لمين', [
        card('1', 'متجر على إنستجرام', 'عملاء بيسألوا نفس الأسئلة'),
        card('2', 'بائع دفع عند الاستلام', 'خلافات المرتجع بتتكرر'),
        card('3', 'صفحة جديدة', 'محتاجة شروط من أول يوم'),
        card('4', 'أي حد بيكبر', 'عايز يبان متجر مش بيع بالصدفة'),
    ], 'cards three'),
]

faq_items = [
    ('ده كلام قانوني؟', 'ده قالب شروط مبني على اللي انت كتبته بلغة واضحة. لو محتاج صياغة قانونية رسمية راجع محامي، بس للبيع اليومي على واتساب ده كفاية وأحسن من مفيش.'),
    ('بيتطبع؟', 'أيوه، طباعة → حفظ PDF. وتقدر تنسخ النص كله تحطه في صفحتك أو في رسالة مثبتة.'),
    ('بيفرق عن «هدّي العميل»؟', 'هدّي العميل ردود على عميل زعلان بعد المشكلة. دي الصفحة اللي بتمنع المشكلة من الأول: الشروط مكتوبة قبل البيع.'),
    ('بقية الصفحة بتتغير لوحدها؟', 'أيوه، كل ما تغيّر مدة أو طريقة دفع، النص كله يتحدث على طول.'),
    ('فيه بيانات بتطلع من جهازي؟', 'لأ، كل حاجة بتتكتب على جهازك. مفيش سيرفر ولا حساب.'),
]
final = ('<section class="finalCta"><h2>شروطك مكتوبة النهاردة</h2>'
         '<p>ابعتلنا على واتساب ونجهزلك الصفحة على شروط متجرك.</p>'
         '<div class="ctas"><a class="cta" href="%s">اطلب الديمو على واتساب</a>'
         '<a class="cta alt" href="./app.html">جرّب الأداة دلوقتي</a></div></section>') % WA

chips = [('5', 'أقسام جاهزة'), ('1', 'صفحة تنسخها'), ('0', 'محامي محتاج')]
chip = ''.join('<div class="chip"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in chips)
title = 'شروطك — صفحة سياسات متجرك جاهزة في دقيقة'
lead = 'الاسترجاع والاستبدال والشحن والدفع والخصوصية: املا شروطك مرة واحدة، واطلع صفحة كاملة تنسخها في صفحتك أو تبعتها للعميل.'

out = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(lead)s">
<style>%(css)s</style></head><body><div class="page">
<header class="bar"><div class="brand"><a href="./">شروطك</a></div></header>
<div class="hero"><div class="heroGrid"><div class="heroText">
<h1>%(h1)s</h1><p class="lead">%(lead)s</p>
<div class="chips">%(chip)s</div>
<div class="priceRow"><b>750 ج.م</b><span>دفعة واحدة · مفيش اشتراك شهري</span></div>
<div class="ctas"><a class="cta" href="%(wa)s">اطلب الديمو على واتساب</a><a class="cta alt" href="./app.html">جرّب الأداة دلوقتي</a></div>
</div><div class="phone"><img src="shot.png" alt="لقطة من التطبيق"></div></div></div>
%(secs)s
<footer class="foot">شروطك — صفحة سياسات للمتاجر الصغيرة على واتساب. النص قالب: راجعه على شروطك الفعلية قبل النشر.</footer>
</div></body></html>""" % dict(
    title=html.escape(title), css=CSS,
    h1=html.escape('«أرجع امتى؟» — الإجابة مكتوبة قبل ما يسأل'),
    lead=html.escape(lead), chip=chip, wa=WA,
    secs=''.join(secs) + faq('أسئلة بتتكرر', faq_items) + final)

open('/workspace/shorot/index.html', 'w', encoding='utf-8').write(out)
print('index ok')
