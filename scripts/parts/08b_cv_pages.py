
# ─── CV builder cluster ──────────────────────────────────────────────────────
# The four /cv-builder sub-pages were hand-written stubs: roughly 130 words
# each, no Open Graph or Twitter tags at all (so every share of them rendered
# as a bare URL), no structured data, and almost no links between them. They
# are the site's best asset — a real working tool — buried behind one nav item,
# so they get proper pages, schema, images and cross-links here.

CV_HERO_IMAGE = 'page-cv-builder'

CV_GUIDE_PAGES = [
    {
        'slug': 'ats-resume-guide',
        'title': 'ATS Resume Guide: Keywords, Format and Mistakes',
        'h1': 'ATS resume guide: keywords, format aur common galtiyan',
        'eyebrow': 'ATS Resume Guide',
        'intro': '<p>Applicant tracking system kisi resume ko isliye reject nahi karte ki woh burha likha gaya hai. Reject karte hain isliye ki woh padha hi nahi ja sakta — image ke andar ka text, do-column layout jo ulat-pheir parse hota hai, ya woh file jise parser khol hi nahi paata.</p><p>Jo log "ATS problem" kehte hain, uska zyadatar hissa formatting ki problem hai, aur woh lagbhag das minute me theek ho jaati hai.</p><p>Neeche bataya gaya hai ki parser actually kya padhta hai, kya structure expect karta hai, aur woh konsi galtiyan chup-chaap reject karwa deti hain.</p>',
        'description': 'A practical ATS resume guide covering keyword matching, simple formatting, sections and common mistakes to avoid.',
        'caption': 'ATS resume guide — parser kya padhta hai, sahi file format, standard section headings, aur paanch silent killers.',
        'sections': [
            ('ATS actually karta kya hai',
             '<p>ATS koi AI judge nahi hai. Woh ek parser hai plus ek search index. Parser aapki file ko plain text tak utaarta hai, usse fields me todta hai, aur unhe job description se milata hai. Company me us raw text ko padhne wala koi aksar hota hi nahi — recruiter usse banaya hua rendered view padhta hai.</p>'
             '<p>Isliye problem yeh nahi hoti ki "aapka resume burha judge hua". Problem hoti hai yeh ki "parser ne experience ka field khaali bana diya", aur resume kisi insaan tak pahunchta hi nahi. Isi liye saaf, predictable layout sundar design se jeet jaata hai.</p>'),
            ('Design se zyada file format ki baat hai',
             '<p>Jab tak posting na kahe, PDF me save kijiye, aur dhyan rakhiye ki text select ho sake. Agar aap apne PDF ka text select karke copy kar sakte hain, toh parser bhi padh sakta hai. Agar text image ke andar hai, parser ko kuch nahi dikhta.</p>'
             '<p>Ek asal exception: kuch applicant tracking systems docx format ko PDF se zyada sambhalte hain, kyunki Word files me labelled styles hote hain. Agar kisi job me likha ho "preferred format: docx", toh docx hi bhejiye, chahe aap PDF bhejna chahte rahein.</p>'),
            ('Standard section headings rakhiye',
             '<p>Parser wo heading text dhoondhta hai jo use pehchan me aata hai. Aam naam rakhiye, apna koi naya naam mat godo:</p>'
             '<ul class="list-panel"><li>Professional Summary ya Summary</li>'
             '<li>Work Experience ya Experience</li>'
             '<li>Education</li>'
             '<li>Skills</li>'
             '<li>Certifications, agar aapke paas hain</li></ul>'
             '<p>"My Journey So Far" portfolio ke liye bahut accha heading hai. Parser use experience field se nahi jodega. Yehi ek sabse bada faayda hai, aur iske liye ek paisa nahi lagta.</p>'),
            ('Job description ko seedha mirror kijiye',
             '<p>Posting padhiye, usme bataye gaye tools, methods aur responsibilities pehchan lijiye, aur confirm kar lijiye ki aapke paas jo sach me hain woh aapke resume me kahin dikh rahe hain &mdash; aam taur par summary aur skills section me. Uske baad ruk jijiye.</p>'
             '<p>Keywords ki bharamat nahi kijiye. Jo resume "project management project management project management" baar baar likhta hai, woh us recruiter ko spam jaisa lagta hai jo use kholta hai, aur parser matching par uska koi measurable fayda bhi nahi hota. Vocabulary mirror kijiye, frequency nahi.</p>'),
            ('Paanch silent killers se bachiye',
             '<ol class="list-panel">'
             '<li><strong>Image ya text box me text.</strong> Khaali parse ka sabse aam wajah.</li>'
             '<li><strong>Headers, footers aur sidebars.</strong> Bahut se parsers inhe poora chhod dete hain, isliye wahan rakha hua naam ya key skill system ke liye exist hi nahi karta.</li>'
             '<li><strong>Multi-column layouts.</strong> Parser aksar left column ko seedha upar se neeche padhta hai, phir right ko, jisse aapka experience aur skills aapas me ulat-pheir jaate hain.</li>'
             '<li><strong>Layout ke liye tables.</strong> Aksar chhoot jaate hain, aur kabhi ulat-pheir order me parse hote hain.</li>'
             '<li><strong>Unusual file names.</strong> "final_FINAL_v2_rahul_new.docx" kisi ko kuch nahi batata. "Rahul-Sharma-Product-Designer.pdf" chhota, muft ka jeet hai.</li></ol>'),
            ('Bhejne se pehle check kar lijiye',
             '<p>Do check me paanch minute lagte hain. Pehla: apna export hua PDF kholiye, saara text select karke plain editor me paste kijiye, aur seedha padh kar dekhiye. Agar order ulat-pheir hai, toh parser ko wahi ulat-pheir dikhega. Doosra: pasted text me job description ke teen sabse zaroori requirements dhoondhiye — agar wahan nahi hain aur sach hain, toh add kar dijiye.</p>'
             '<p>Uske baad, agar doosri raai chahiye, toh use <a href="/cv-builder/">{SITE_NAME} CV Builder</a> ke free checker se chalaiye. Woh poora aapke browser me chalta hai, isliye kuch upload nahi hota.</p>'),
        ],
        'related': ['resume-tips-hindi', 'templates', 'sample-resumes'],
    },
    {
        'slug': 'resume-tips-hindi',
        'title': 'Resume Tips in Hindi: Strong CV Kaise Banaye',
        'h1': 'Resume tips in Hindi: strong CV kaise banaye',
        'eyebrow': 'Hindi Resume Guide',
        'lang': 'hi',
        'intro': '<p>Ek resume ki taakat us mein likhi baatein nahi, us mein likhi gayi <em>sakshya</em> (evidence) hoti hai. "Social media handle kiya" sabhi likhte hain. "Organic reach 40% badhaaya, 4 mahine mein" sirf wahi likh sakta hai jo sach ho. Neeche wale steps ko follow karein — har step mein ek farq dikhega, aur total waqt aapke paas jitna hai.</p>',
        'description': 'Hindi mein practical resume tips: CV format, achievements, skills aur fresher resume banane ka simple guide.',
        'sections': [
            ('1. Job ke hisaab se headline likhiye',
             '<p>"Marketing Executive" ya "Junior Front-end Developer" jaise clear role title se shuru karein. Role title vague na ho — "Doer of Things" ya "Hardworking Professional" kuch nahi batata. Har application ke liye summary aur skills ko job description ki language se match karein, lekin sirf wahi jo sach hai.</p>'),
            ('2. Duties nahi, achievements dikhaiye',
             '<p>Yeh sabse bada farak hai. Ek line mein teen kaam karein: <strong>kya kiya, kaise kiya, aur kya result hua</strong>.</p>'
             '<ul class="list-panel">'
             '<li><em>Weak:</em> Social media content banaya.</li>'
             '<li><em>Strong:</em> Instagram content calendar banaya aur 4 mahine mein organic reach 40% badhaaya.</li>'
             '<li><em>Weak:</em> Team ko sales support kiya.</li>'
             '<li><em>Strong:</em> 3 sales agents ko CRM process train kiya; monthly conversion 18% se 24% hua.</li></ul>'
             '<p>Sirf wahi numbers likhein jo aapka apna hain. Interview mein koi bhi ek number verify kar sakta hai, aur aapko farak pata chal jayega.</p>'),
            ('3. CV short aur readable rakhiye',
             '<p>Fresher ke liye ek page lagbhag hamesha kaafi hota hai. Do saal ke experience ke baad do page reasonable hai. Waise bhi: 7 saal se zyada purani experience hat dijiye, kyunki woh aapko aaj define nahi karti.</p>'
             '<p>Simple headings rakhein, relevant skills upar rakhein, aur latest experience pehle. Gaps ko cover karne ke liye "freelance" ya "family responsibilities" chhota sa mention karna accha hai — silence se behtar hai, kyunki recruiter khud sochta hai.</p>'),
            ('4. Skills ko do tareeke se likhiye',
             '<p>Sirf list mat likhiye. Har skill ke saath uska <em>context</em> dijiye:</p>'
             '<ul class="list-panel"><li><em>Weak:</em> Python, SQL, Excel</li>'
             '<li><em>Strong:</em> Python (pandas) — monthly sales data ka automated report banaya; SQL — 8 reporting queries maintain kiye; Excel — pivot tables aur VLOOKUP</li></ul>'
             '<p>Format ki bhi jaanch karein: parser ko simple, single-column layout dikhna chahiye. Multi-column CV bhi visually sundar lagta hai, lekin bohot se ATS usse khaali padh lete hain. [ATS resume guide](/cv-builder/ats-resume-guide) mein poora detail hai.</p>'),
            ('5. Free builder se PDF export kijiye',
             '<p>MuftAI CV Builder mein skills, sections aur ATS-friendly template customize karke watermark-free PDF export kar sakte hain. Poori cheez aapke browser mein chalti hai — koi login nahi, koi upload nahi, aapka data aapke device par hi rehta hai. Aap multiple versions save kar sakte hain, to har role ke liye alag CV bana kar ek hi master resume se compare kar sakte hain.</p>'
             '<p>Export karne ke baad ek kaam zaroor karein: PDF ko kholiye, saara text select karke paste kijiye, aur line by line padhiye. Jo text sahi order mein aata hai, wahi ATS ko bhi sahi milega.</p>'),
        ],
        'related': ['ats-resume-guide', 'templates', 'sample-resumes'],
    },
    {
        'slug': 'templates',
        'title': 'Free Resume Templates for Freshers and Jobs',
        'h1': 'Apne role ke hisaab se sahi resume template chuniye',
        'eyebrow': 'Free ATS-Friendly Templates',
        'intro': '<p>Template sirf typography aur section order decide karta hai — woh aapka content nahi likh sakta. Jo karta hai woh hai formatting ke decisions hata dena, aur formatting hi woh jagah hai jahan zyadatar resumes padhne layak nahi reh jaate.</p><p>Neeche har layout me ek hi text column hai, section headings standard hain aur text select hota hai, isliye koi bhi applicant tracking system ko bhejne layak hai.</p><p>Role ke sabse qareeb wala chuniye, phir har line apne asli kaam se badal dijiye.</p>',
        'description': 'Browse free ATS-friendly resume templates for freshers, corporate jobs, creative roles and government applications. Choose a template and start building your CV.',
        'caption': 'Free ATS-friendly resume templates — fresher, corporate, design aur government roles ke liye sahi layout chuniye.',
        'sections': [
            ('Aapke liye kaunsa template hai',
             '<p>Galat template chunne ki wajah se hi zyada resumes reject hote hain. Isliye pehle '
             '<strong>role</strong> chuniye, phir layout. Role ke against galat layout dikhta hai — '
             'bade design ki zaroorat nahi, sahi padhne layak structure ki hai.</p>'
             '<table class="compare-table"><thead><tr><th>Aapka role</th><th>Template</th><th>Kyun</th></tr></thead><tbody>'
             '<tr><td>Student / fresher</td><td>Minimal ya Modern</td><td>Ek page kaafi hai, aur simple structure parser ko sahi order mein padhne deta hai.</td></tr>'
             '<tr><td>Corporate / operations</td><td>Corporate ya Professional</td><td>Upar se neeche ka clear order recruiter ko 5 second mein summary de deta hai.</td></tr>'
             '<tr><td>Design / marketing</td><td>Creative</td><td>Portfolio link ka space milta hai, phir bhi single-column structure bana rehta hai.</td></tr>'
             '<tr><td>Government / academic</td><td>Professional ya Minimal</td><td>Strict parser walay portals yahi do tolerate karte hain.</td></tr>'
             '</tbody></table>'),
            ('Har layout me kya common hai',
             '<p>Paanchon templates me teen cheezein jaan-boojh kar same rakhi hain, aur yahi wajah hai ki woh kaam karti hain:</p>'
             '<ul class="list-panel">'
             '<li><strong>Ek text column.</strong> Koi do-column layout nahi, koi sidebar nahi.</li>'
             '<li><strong>Standard section headings.</strong> Summary, Experience, Education, Skills — apna koi creative naam nahi.</li>'
             '<li><strong>Selectable text.</strong> Koi text image ke andar nahi, koi text box nahi.</li>'
             '</ul>'
             '<p>Ye teenon cheezein hi ATS parser ko woh dete hain jo wo dhoondh raha hota hai. '
             'Jo layout in teenon ko todta hai, wo sundar lag sakta hai par reject ho sakta hai.</p>'),
            ('Ek rule jo sabse zyada nuksaan deta hai',
             '<p>Naam, email aur top skills ko header ya footer me mat rakhiye. Bahut se parsers un '
             'regions ko poora ignore kar dete hain — matlab aapka naam parser ke paas hota hi nahi. '
             'Aapko jo important lagta hai, software ko wahan nahi dikhta.</p>'
             '<p>Isi tarah multi-column layout bhi avoid kijiye: parser aksar left column ko pehle '
             'aur phir right column padhta hai, jisse aapka experience aur skills aapas mein ulat-pheir '
             'jaate hain.</p>'),
            ('Export karne ke baad do minute ka test',
             '<p>PDF kholiye, saara text select karke paste kijiye, aur line by line padhiye. Jo order '
             'aapko sahi lage, wahi order parser ko milega.</p>'
             '<ol class="list-panel">'
             '<li>Text select hota hai ya nahi? Agar nahi, parser ko bhi nahi milega.</li>'
             '<li>Kya naam, role aur shuruaat ke teen skills normal text me hain?</li>'
             '<li>Kya file ka naam aapka naam aur role batata hai, "final_v3_new" nahi?</li>'
             '</ol>'
             '<p>Aapki job ki description ke teen sabse zaroori requirements is pasted text me '
             'dhoondhiye. Nahi hain aur sach hain toh add kijiye.</p>'
             '<p>Aapke role ke liye sahi structure <a href="/cv-builder/sample-resumes">sample resumes</a> '
             'page par hai, aur format ki poori baat <a href="/cv-builder/ats-resume-guide">ATS resume guide</a> me.</p>'),
        ],
        'related': ['ats-resume-guide', 'sample-resumes', 'resume-tips-hindi'],
    },
    {
        'slug': 'sample-resumes',
        'title': 'Role-Wise Resume Samples: Designer, Developer, Sales and Marketing',
        'h1': 'Popular roles ke liye sample resume ideas',
        'eyebrow': 'Role-Wise Examples',
        'intro': '<p>Inhe text ki tarah copy mat kijiye, structure ki tarah lijiye. Har role me jo pattern kaam karta hai woh wahi teen hisson wali line hai: kaam aapka tha, aapne kaise kiya, aur isse kya badla. Bas farak yeh hai ki aap kis evidence se shuru karte hain — designer user behaviour ka farak aage rakhta hai, developer reliability aur performance, salesman pipeline aur revenue. Shape copy kijiye, phir apne asal facts usme bhariye.</p>',
        'description': 'Role-wise resume examples and achievement ideas for designers, developers, marketers, sales professionals and managers.',
        'caption': 'Role-wise resume examples — designer, developer, marketing, sales aur manager roles ke liye achievement ideas.',
        'sections': [
            ('Ek line ka formula',
             '<p>Har role me wahi kaam karta hai, sirf evidence badalta hai. Har achievement line '
             'teen hisson se bani hoti hai: <strong>aapne kya kiya, kaise kiya, aur isse kya badla</strong>.</p>'
             '<table class="compare-table"><thead><tr><th>Role</th><th>Evidence par focus</th></tr></thead><tbody>'
              '<tr><td>Product designer</td><td>Research, product decisions, design system, aur user behaviour ka farak (activation, task completion, accessibility).</td></tr>'
              '<tr><td>Software developer</td><td>Ship kiye gaye features, reliability, performance, collaboration. Technology ki list nahi — woh problem batayiye jo aapka code solve karta hai.</td></tr>'
             '<tr><td>Marketing</td><td>Channel, audience, campaign ka purpose, aur qualified leads / conversion / engagement jaisa measurable outcome.</td></tr>'
             '<tr><td>Sales aur manager</td><td>Territory, account type, pipeline ownership, coaching aur leadership — sab par sach me numbers.</td></tr>'
             '</tbody></table>'),
            ('Sach wale numbers likhiye, bade nahi',
             '<p>Har sample me impressive numbers hote hain, aur unhe copy karna dono taur par '
             'obvious hai aur risky. Interviewer ek sawaal pooch kar pakad leta hai: "us 40% '
             'increase se pehle baseline kya tha?"</p>'
             '<p>Apne numbers likhiye, chhote bhi sahi hain. "Support tickets 30 se 12 per week '
             'kam kiye" — ye borrowed "revenue 300% badhaya" se behtar line hai, kyunki pehli '
             'survive karti hai aur doosri nahi.</p>'
             '<p>Har role ke liye kaam ka structure <a href="/cv-builder/templates">templates</a> '
             'page par hai, aur export karne ke baad ka do-minute test wahi page par hai.</p>'),
            ('Fresher hai toh number kahan se laayein?',
             '<p>Yeh sabse zyada poochha jaane wala sawaal hai, aur jawaab saaf hai: '
             '<strong>aapki koi bhi cheez count ho sakti hai.</strong></p>'
             '<ul class="list-panel">'
             '<li>Kisi project ya assignment me kitne ghante lage?</li>'
             '<li>Kitne logon ne use kiya, ya kitne members ko manage kiya?</li>'
             '<li>Process me kya badla — kitne errors kam, kitna time bacha?</li>'
             '<li>Koi certificate, rank, ya participation tha koi?</li>'
             '</ul>'
             '<p>In par se koi bhi ek line apne CV ko bhaarak banati hai. Fresher CV ki asli '
             'kamzori number nahi, structure aur length hai — <a href="/cv-builder/resume-tips-hindi">'
             'Hindi resume tips</a> me dono bataye gaye hain.</p>'),
        ],
        'related': ['templates', 'ats-resume-guide', 'resume-tips-hindi'],
    },
]

_CV_RELATED_TITLES = {p['slug']: p['h1'] for p in CV_GUIDE_PAGES}


def generate_cv_guide_pages():
    """Regenerate the four /cv-builder sub-pages with full metadata, schema,
    an image, and a real internal-linking cluster between them."""
    for page in CV_GUIDE_PAGES:
        slug = page['slug']
        lang = page.get('lang', 'en')
        image = og_image_url(f'cv-{slug}')
        ensure_dir(os.path.join(ROOT_DIR, 'images', 'og'))
        build_og_image(f'cv-{slug}', page['eyebrow'], page['h1'], page['description'][:130],
                       accent='#10b981')
        canonical = url_for(f'cv-builder/{slug}')
        bc = [('Home', '/'), ('CV Builder', '/cv-builder/'),
              (truncate_title(page['h1'], 40), f'/cv-builder/{slug}')]

        faq = [
            (f'Is the {SITE_NAME} CV Builder really free?',
             'Yes. Creating, previewing and exporting a resume is free, with no signup and no watermark on the exported PDF.'),
            ('Will my resume pass ATS screening?',
             'The builder produces clean, selectable text in a single column with standard section headings, which is what parsers need. Screening outcomes also depend on the employer and on how closely your experience matches the role.'),
            ('Where is my resume data stored?',
             'In your browser, on your device. Nothing is uploaded to a server, and you can clear it at any time from your browser settings.'),
        ]
        extra = ''.join([
            render_json_ld(breadcrumb_schema(bc)),
            render_json_ld({
                '@context': 'https://schema.org', '@type': 'WebPage',
                'name': page['h1'], 'url': canonical,
                'description': page['description'], 'inLanguage': lang,
                'isPartOf': {'@type': 'WebSite', 'url': BASE_URL + '/'},
                'dateModified': ISO_DATE,
            }),
            render_json_ld(image_object_schema(image, page['h1'])),
            render_json_ld({
                '@context': 'https://schema.org', '@type': 'SoftwareApplication',
                'name': f'{SITE_NAME} CV Builder', 'url': BASE_URL + '/cv-builder/',
                'applicationCategory': 'BusinessApplication',
                'applicationSubCategory': 'Resume Builder',
                'operatingSystem': 'Any modern web browser',
                'image': og_image_url(CV_HERO_IMAGE),
                'description': 'Free Hindi and English ATS-friendly CV and resume builder with live preview and PDF export. Runs entirely in the browser.',
                'isAccessibleForFree': True,
                'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR',
                           'availability': 'https://schema.org/InStock'},
            }),
            render_json_ld(faq_schema(faq)),
        ])

        sections_html = ''.join(
            f'<h2>{heading}</h2>{body}' for heading, body in page['sections'])
        related = [(truncate_title(_CV_RELATED_TITLES[r], 52), f'/cv-builder/{r}')
                   for r in page['related']]
        related_html = render_related_cards(related, heading='Aur CV Builder guides')
        # The FAQPage schema above is only valid if the same questions and answers
        # are visible on the page. These four pages shipped the schema with no
        # rendered FAQ at all, so the block is now emitted from the same `faq`
        # list — one source, so schema and visible text cannot drift apart.
        faq_html = tool_faq_block(faq, heading='Aksar poochhe jaane wale sawaal')

        body = f'''<section class="article-hero"><span class="eyebrow">{page['eyebrow']}</span>
<h1>{page['h1']}</h1>{page['intro']}
{render_verified_note()}</section>
<article class="article glass-card">
{render_figure('/' + f'images/og/cv-{slug}.png', page['h1'], page.get('caption', page['description']))}
{sections_html}
{faq_html}
<footer class="blog-footer"><p>Try karne ka time hai? <a href="/cv-builder/">{SITE_NAME} ka free CV Builder</a> poora aapke browser me chalta hai — na koi signup, na koi upload, na koi watermark.</p></footer>
{render_author_box()}
</article>
{related_html}'''

        content = render_head(page['title'] + f' | {SITE_NAME}', page['description'],
                              f'cv-builder/{slug}', breadcrumbs=bc, og_image=image,
                              lang=lang, in_language=lang, extra_links=extra)
        content = content.replace('<link rel="stylesheet" href="/assets/styles.css">',
                                  '<link rel="stylesheet" href="/assets/styles.css">\n'
                                  '<link rel="stylesheet" href="/cv-builder/assets/styles.css">')
        content += body + render_footer()
        write_file(os.path.join(ROOT_DIR, 'cv-builder', f'{slug}.html'), content)
        ALL_PAGES.append({'path': f'cv-builder/{slug}.html',
                          'title': truncate_title(page['h1'], 40),
                          'priority': '0.7', 'lastmod': ISO_DATE})


def patch_cv_builder_index():
    """The CV builder app page is hand-written, so it is patched rather than
    generated. Its og:image pointed at assets/og-image.svg, which no social
    platform renders — every share of the site's best asset showed as blank."""
    path = os.path.join(ROOT_DIR, 'cv-builder', 'index.html')
    if not os.path.exists(path):
        return False
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()
    original = html
    png = BASE_URL + '/' + og_image_path(CV_HERO_IMAGE)
    html = html.replace(BASE_URL + '/assets/og-image.svg', png)
    if 'twitter:image' not in html:
        html = html.replace(
            f'<meta property="og:image" content="{png}">',
            f'<meta property="og:image" content="{png}">'
            f'<meta property="og:image:type" content="image/png">'
            f'<meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="Free CV Builder - ATS Friendly Resume Maker | MuftAI">'
            f'<meta name="twitter:image" content="{png}">', 1)
    if html != original:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        return True
    return False
