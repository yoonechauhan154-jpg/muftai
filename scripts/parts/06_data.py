
# ─── Blog metadata ───────────────────────────────────────────────────────────
# The old template emitted the same sentence for all 28 guides:
#   "Step-by-step guide to X in 2026 with tips, best practices, ..."
# which produced 28 near-identical meta descriptions. Each description is now
# built from that tool's own unique facts, so no two pages read alike.
_GUIDE_ANGLES = {
    'kling-ai': 'What 66 daily credits actually gets you, what each scene costs, and where Kling falls short.',
    'veo-3': 'How to get a usable free render from Veo 3, and the credit maths before you start.',
    'runway': 'Runway credits explained: what a free export really includes and when the trial runs out.',
    'heygen': 'Avatar quality, minute limits and the honest cost of a free HeyGen video.',
    'capcut': 'Which CapCut AI features are genuinely free, and which quietly need a subscription.',
    'leonardo-ai': 'Leonardo free tokens, what they buy, and how to stop wasting them on re-rolls.',
    'bing-image-creator': 'Bing Image Creator speed credits explained, with prompt patterns that actually work.',
    'stable-diffusion': 'Running Stable Diffusion locally for free, and the hardware you actually need.',
    'playground-ai': 'Playground free generations: model choice, token budget and export limits.',
    'adobe-firefly': 'Firefly free credits, commercial safety, and how it compares on output quality.',
    'chatgpt': 'ChatGPT free tier limits in practice, and which free alternatives close the gap.',
    'claude': 'Claude free plan limits compared with free ChatGPT and Gemini, for real workloads.',
    'gemini': 'Gemini free tier explained: upload limits, context window and where it beats rivals.',
    'perplexity': 'Perplexity free searches per day, and when a normal search engine is the better answer.',
    'huggingchat': 'HuggingChat free access, model choice, and honest limits versus hosted chatbots.',
    'suno-ai': 'Suno free credits, song length limits and commercial rights on the free tier.',
    'elevenlabs': 'ElevenLabs free character limits and how the free tier sounds compared with paid.',
    'mubert': 'Mubert free generation limits for background music and loop creation.',
    'uberduck': 'UberDuck royalty-free sound effects and what the free library does not cover.',
    'cursor': 'Cursor free requests, tab completion limits and when the free tier runs dry.',
    'codeium': 'Codeium/Windsurf free completion limits and how it compares with Copilot free.',
    'replit-ai': 'Replit free Agent credits, what a full app build actually costs in iterations.',
    'github-copilot': 'Copilot free monthly completions, chat limits and chat vs autocomplete tradeoffs.',
    'llama-3': 'Running Llama 3 locally: VRAM requirements, quantisation and expected quality.',
    'mistral': 'Mistral free API and open weights: rate limits, context length and use cases.',
    'sdxl': 'SDXL local generation, VRAM needs and why people still choose it over newer models.',
    'whisper': 'Whisper for free transcription: accuracy tiers, speed and language coverage.',
}


def _guide_description(tool):
    angle = _GUIDE_ANGLES.get(tool['slug'])
    if angle:
        return angle
    return (f"{tool['name']} explained for beginners: {tool['tagline'][0].lower()}"
            f"{tool['tagline'][1:]} What is free, what is not, and when to skip it.")


BLOGS = [
    {'slug': f"{t['slug']}-guide", 'tool_slug': t['slug'],
     'title': (f"ChatGPT Free Tier Limits and Alternatives in 2026"
               if t['slug'] == 'chatgpt' else f"How to Use {t['name']} in 2026 — Complete Guide"),
     'description': _guide_description(t),
     'category': t['category'], 'published': 'July 28, 2026', 'reading_time': '8 min read'}
    for t in TOOLS
]

CUSTOM_BLOGS = [
    {'slug': 'free-ai-tools-jaisa-chatgpt-2026',
     'title': 'Free ChatGPT Jaisa AI Tools 2026 — Practical Guide',
     'description': 'ChatGPT jaise text, image aur video tasks ke liye alternatives ko login, limits aur pricing ke saath compare karne wali Hindi guide.',
     'published': 'July 9, 2026', 'reading_time': '9 min read',
     'faqs': [
          {'q': 'Kya ChatGPT bina login ke use kar sakte hain?', 'a': 'Access aur account prompts product, region aur session ke hisaab se badal sakte hain. ChatGPT aur alternatives ko current official page par kholkar login requirement check kijiye.'},
          {'q': 'Sabse accha free AI tool India ke liye kaunsa hai?', 'a': 'Ek universal answer nahi hai. Apna task, current free allowance, language quality, account requirement aur data terms compare karke chuniye.'},
          {'q': 'Kya free AI tools safe hain use karne ke liye?', 'a': 'Kisi hosted service ko automatically safe na maaniye. Privacy policy, account settings aur data-sharing terms padhein; sensitive information upload na karein.'},
         {'q': 'AI tools se paisa kaise kama sakte hain?', 'a': 'Content writing, image generation, aur video editing mein AI tools use karke freelancing ya apna blog/YouTube channel bana sakte hain.'},
     ]},
    {'slug': 'claude-fable-5-free-hindi',
     'title': 'Claude Fable 5 Free Kaise Use Kare? Last Day Guide',
     'description': 'Claude Fable 5 ka free access khatam ho raha hai. Jaaniye kaise use karein, kya options hain aur free access khatam hone ke baad kya karein.',
     'published': 'July 12, 2026', 'reading_time': '5 min read', 'faqs': []},
    {'slug': 'claude-code-free-trial-kaise-le',
     'title': 'Claude Code Free Trial 2026 — Bina Card Hindi Guide',
     'description': 'Claude Code free mein kaise use karein: claude.ai free plan, $5 free API credits, aur open-source maintainers ke liye 6 mahine free Max plan ki poori Hindi guide.',
     'published': 'July 13, 2026', 'reading_time': '7 min read',
     'faqs': [
         {'q': 'Claude Code bilkul free hai kya?', 'a': 'Claude.ai ke free plan mein Claude Code limited daily messages ke saath mil jata hai.'},
         {'q': 'Naye API account mein kitne free credits milte hain?', 'a': 'Naye Anthropic API account ko lagbhag $5 free credits milte hain, jo 14 din baad expire ho jaate hain.'},
         {'q': 'Open-source maintainers ke liye kya special offer hai?', 'a': '5000+ stars ya 1M+ downloads wale maintainers ko 6 mahine ka Max 20x plan free milta hai.'},
     ]},
    {'slug': 'glm-5-2-free-api-key-hindi',
     'title': 'GLM 5.2 Free API Key Kaise Banaye 2026 — Hindi Guide',
     'description': 'GLM 5.2 aur GLM-4.5-Flash ki free API key kaise banaye. z.ai aur bigmodel.cn dono platforms ka step-by-step tarika Hindi mein samjhaaya gaya hai.',
     'published': 'July 13, 2026', 'reading_time': '6 min read',
     'faqs': [
         {'q': 'GLM 5.2 bilkul free hai kya?', 'a': 'Poora GLM 5.2 model paid hai, lekin GLM-4.5-Flash aur GLM-4.7-Flash permanently free hain z.ai par.'},
         {'q': 'z.ai aur bigmodel.cn mein kya farak hai?', 'a': 'z.ai global users ke liye hai, jabki bigmodel.cn Zhipu ka China-focused platform hai jo 20M free tokens deta hai.'},
         {'q': 'GLM API OpenAI jaisi hi hai kya?', 'a': 'Haan, GLM ka API OpenAI-compatible hai, sirf base_url aur model name change karna hota hai.'},
     ]},
    {'slug': 'nvidia-free-ai-model-kaise-use-kare',
     'title': 'NVIDIA Free AI Models 2026 — build.nvidia.com Guide',
     'description': 'NVIDIA ke free AI models (Llama, DeepSeek, Sarvam) kaise use karein bina card ke. build.nvidia.com se free API credits lene ka poora Hindi tarika.',
     'published': 'July 13, 2026', 'reading_time': '6 min read',
     'faqs': [
         {'q': 'build.nvidia.com par kitne free credits milte hain?', 'a': 'Signup karte hi lagbhag 1,000 free inference credits milte hain, request par 5,000 tak badh sakte hain.'},
         {'q': 'Kya NVIDIA API OpenAI jaisa hi hai?', 'a': 'Haan, NVIDIA NIM API OpenAI-compatible hai, existing code ko thoda change karke chala sakte hain.'},
         {'q': 'India ke liye koi special model hai?', 'a': 'Haan, Sarvam-M model specifically Indian languages ke liye optimize kiya gaya hai.'},
     ]},
    {'slug': 'puterjs-free-ai-bina-api-key',
     'title': 'Puter.js Se Free AI Kaise Use Kare Bina API Key 2026',
     'description': 'Puter.js ek unique free AI library hai jisme kabhi API key ki zaroorat nahi padti. 400+ models free use karne ka tarika Hindi mein samjhaaya gaya hai.',
     'published': 'July 13, 2026', 'reading_time': '5 min read',
     'faqs': [
         {'q': 'Puter.js free kaise hai?', 'a': 'Puter.js User Pays model par chalta hai — visitor ka usage uske apne free Puter account se cover hota hai.'},
         {'q': 'Kya production website mein use kar sakte hain?', 'a': 'Haan, ye ek stable library hai. Bas end-user ko pehli baar free Puter account banana padta hai.'},
         {'q': 'Puter.js se kaunse AI models milte hain?', 'a': 'GPT-5.x, Claude, Gemini, DeepSeek, Qwen, Llama sahit 400+ models text, image aur speech ke liye.'},
     ]},
]

# The six July posts were description + FAQs only. Each now has an authored
# Markdown body in content/blog/, so publish_post.py renders them and this
# fallback generator is never reached. THIN_CUSTOM_BLOGS is kept empty: a post
# added here without a .md source would still render as a stub, so the safety
# net stays in place but currently excludes nothing.
THIN_CUSTOM_BLOGS = set()


COMMON_NAV_LINKS = [
    {'href': '/', 'label': 'Home'},
    {'href': '/cv-builder/', 'label': 'CV Builder'},
    {'href': '/pages/video-tools', 'label': 'Video'},
    {'href': '/pages/image-tools', 'label': 'Image'},
    {'href': '/pages/text-tools', 'label': 'Text'},
    {'href': '/pages/audio-tools', 'label': 'Audio'},
    {'href': '/pages/code-tools', 'label': 'Code'},
    {'href': '/pages/models-tools', 'label': 'Models'},
    {'href': '/pages/blog', 'label': 'Blog'},
    {'href': '/pages/search', 'label': 'Search'},
]

POLICY_PAGES = [
    {'slug': 'privacy-policy', 'title': 'Privacy Policy', 'filename': 'privacy-policy.html',
     'meta_title': 'Privacy Policy — MuftAI AI Tools Directory',
     'meta_desc': 'Read MuftAI privacy policy. Learn how we handle data, cookies, and third-party links on our free AI tools directory.',
      'summary': 'What data MuftAI touches, what it deliberately does not, and how to reach us about it.',
      'summary_hi': 'Hindi mein: MuftAI par koi account nahi, koi data store nahi hota. CV Builder aapke browser me chalta hai, humare server par nahi.',
     'content': '<h2>Information We Collect</h2><p>MuftAI is a static informational website. We do not require user accounts or collect personal information directly. When you visit our site, standard web server logs may record your IP address, browser type, and pages visited.</p><h2>Cookies and Analytics</h2><p>We use cookies for site functionality and may use analytics services (such as Google Analytics) to understand traffic patterns. You can control cookie preferences through your browser settings or our cookie consent banner.</p><h2>Third-Party Links</h2><p>MuftAI links to external AI tool providers. Each provider has its own privacy policy and data practices. We recommend reviewing their policies before sharing personal information.</p><h2>Advertising</h2><p>We may display advertisements through Google AdSense. These services may use cookies to serve relevant ads. See Google privacy policy for details.</p><h2>Data Security</h2><p>Our site is served over HTTPS via Cloudflare Pages. We do not store user data on our servers. All tool recommendations and guides are publicly available information.</p><h2>Children Privacy</h2><p>MuftAI is not directed at children under 13. We do not knowingly collect information from minors.</p><h2>Changes to This Policy</h2><p>We may update this policy periodically. Changes will be reflected on this page with an updated date.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'terms', 'title': 'Terms of Service', 'filename': 'terms.html',
     'meta_title': 'Terms of Service — MuftAI AI Tools Directory',
     'meta_desc': 'Terms and conditions for using MuftAI free AI tools directory. Understand your rights, limitations, and usage guidelines.',
      'summary': 'The rules for using MuftAI, what we do and do not promise, and where liability sits.',
      'summary_hi': 'Hindi mein: site padhna free hai, hum koi tool bechte nahi. Information dated snapshot hai, guarantee nahi.',
     'content': '<h2>Acceptance of Terms</h2><p>By accessing MuftAI, you agree to these terms. If you do not agree, please do not use the site.</p><h2>Nature of Service</h2><p>MuftAI is an informational directory that lists free AI tools with guides, comparisons, and reviews. We do not host, operate, or control any of the AI tools listed. All tool access is provided through their respective official websites.</p><h2>Accuracy of Information</h2><p>We strive to keep our guides and tool listings accurate and up-to-date. However, free tier limits, features, and availability may change without notice. Always verify details on official provider websites before making decisions.</p><h2>Intellectual Property</h2><p>All original content on MuftAI (guides, reviews, comparisons) is owned by MuftAI. Tool names, logos, and trademarks belong to their respective owners.</p><h2>Limitation of Liability</h2><p>MuftAI is provided as-is without warranties. We are not responsible for any losses arising from the use of listed tools or reliance on our content.</p><h2>External Links</h2><p>Our site contains links to third-party websites. We are not responsible for their content, privacy practices, or terms of service.</p><h2>Modifications</h2><p>We reserve the right to modify these terms at any time. Continued use of MuftAI constitutes acceptance of updated terms.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'disclaimer', 'title': 'Disclaimer', 'filename': 'disclaimer.html',
     'meta_title': 'Disclaimer — MuftAI AI Tools Directory',
     'meta_desc': 'Important disclaimer for MuftAI. Understand the limitations of our AI tool recommendations, guides, and directory listings.',
      'summary': 'The honest limits of a free directory: snapshots, not guarantees, and always verify on the official site.',
      'summary_hi': 'Hindi mein: har free-tier figure ek dated snapshot hai, guarantee nahi. Har page par "Last verified" date hai.',
     'content': '<h2>General Disclaimer</h2><p>The information provided on MuftAI is for general informational purposes only. We make no representations or warranties about the accuracy, completeness, or reliability of any content.</p><h2>No Professional Advice</h2><p>MuftAI content does not constitute professional, legal, financial, or technical advice. Always consult qualified professionals for specific decisions.</p><h2>AI Tool Recommendations</h2><p>Our tool recommendations are based on publicly available information about free tiers and features. Tool availability, pricing, and capabilities may change at any time. We encourage users to verify all details on official provider websites.</p><h2>Affiliate Relationships</h2><p>Some links on MuftAI may be affiliate links. This does not affect our editorial independence or the accuracy of our reviews. See our <a href="/pages/affiliate-disclosure">Affiliate Disclosure</a> for details.</p><h2>Use at Your Own Risk</h2><p>Use of any AI tool listed on MuftAI is at your own risk. We are not responsible for any outcomes resulting from the use of recommended tools.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'cookie-policy', 'title': 'Cookie Policy', 'filename': 'cookie-policy.html',
     'meta_title': 'Cookie Policy — MuftAI AI Tools Directory',
     'meta_desc': 'Learn about the cookies MuftAI uses for site functionality, analytics, and advertising. Manage your cookie preferences.',
      'summary': 'The cookies MuftAI actually sets, why each one exists, and how to refuse them.',
      'summary_hi': 'Hindi mein: MuftAI sirf do kaam ke cookies lagata hai — consent yaad rakhna aur search history. Tracking cookies Google AdSense lagata hai.',
     'content': '<h2>What Are Cookies</h2><p>Cookies are small text files stored on your device when you visit a website. They help improve your browsing experience and provide site functionality.</p><h2>Cookies We Use</h2><p><strong>Essential cookies:</strong> Required for basic site functionality like cookie consent preferences and navigation.</p><p><strong>Analytics cookies:</strong> Help us understand how visitors interact with MuftAI using services like Google Analytics. These cookies collect anonymous usage data.</p><p><strong>Advertising cookies:</strong> Used by Google AdSense to display relevant advertisements. These may track browsing activity across websites.</p><h2>Managing Cookies</h2><p>You can control cookies through your browser settings. Most browsers allow you to block or delete cookies. Note that blocking essential cookies may affect site functionality.</p><h2>Third-Party Cookies</h2><p>Some cookies are set by third-party services (Google Analytics, Google AdSense). These services have their own privacy and cookie policies.</p><h2>Updates</h2><p>We may update this cookie policy as our practices change. Check this page periodically for updates.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'editorial-policy', 'title': 'Editorial Policy', 'filename': 'editorial-policy.html',
     'meta_title': 'Editorial Policy — MuftAI AI Tools Directory',
     'meta_desc': 'How MuftAI selects, reviews, and updates AI tool listings. Our commitment to accuracy, fairness, and editorial independence.',
      'summary': 'How a tool earns a MuftAI listing, how we verify free-tier claims, and how to get one corrected.',
      'summary_hi': 'Hindi mein: chaar sharte — aaj reachable free tier, ek sentence me limit, asal free path, aur working documentation.',
     'content': '<h2>Our Mission</h2><p>MuftAI aims to be the most useful and accurate directory of free AI tools. We help creators, developers, and teams discover tools that actually work without a credit card. This page explains exactly how a tool gets listed, so you can hold us to it.</p><h2>What earns a listing</h2><p>Four things, and all four must be true:</p><ul class="list-panel"><li><strong>A free tier that is reachable today.</strong> Not a trial that has already ended, and not a trial that needs a card you do not have.</li><li><strong>A limit we can describe in one sentence.</strong> If the free allowance is too vague to state, we cannot help a reader make a decision, so we do not list it.</li><li><strong>A real free tier, not an advertisement for one.</strong> Some "free" tiers exist only to lead into a paid flow. We check where the free path actually leads.</li><li><strong>Working documentation.</strong> If a provider cannot explain its own product, that is a signal we take seriously.</li></ul><h2>How we verify a free-tier claim</h2><p>The process is deliberately boring, because boring is what reliable looks like:</p><ol class="list-panel"><li>We read the provider\'s own pricing and help pages, not third-party summaries. Where those disagree with marketing copy, we follow the pricing page.</li><li>We record the figure we found, and we date it.</li><li>Where a number comes from the provider\'s own marketing rather than independent testing, we attribute it instead of asserting it. You will see the difference on the page.</li><li>Where we could not verify something, we say the page could not confirm it, rather than quietly dropping the claim or quietly keeping it.</li></ol><h2>What "Last verified" means, and what it does not</h2><p>Every listing carries a <strong>Last verified</strong> date. It means we checked the provider\'s public information on that date. It does not mean the figure is guaranteed on the following day, and it does not mean the tool will keep that allowance.</p><p>Free tiers in this category change often — sometimes quietly. Treat every figure as a snapshot and confirm on the official site before you rely on it, especially before you spend money on a paid plan.</p><h2>What we will not list</h2><ul class="list-panel"><li>Tools whose free tier is permanently expiring trial language with no free path afterwards.</li><li>Tools that require a payment method to receive a free tier, without that being stated plainly on the provider\'s own page.</li><li>Anything we cannot find an official source for. We would rather have a shorter directory than a longer one built on guesses.</li></ul><h2>Editorial independence</h2><p>Advertising and affiliate relationships do not decide what we list or what we conclude. Some outbound links earn us a commission, and our <a href="/pages/affiliate-disclosure">affiliate disclosure</a> explains exactly how that works. A paid plan never becomes a "free" listing because it pays us.</p><h2>Corrections</h2><p>If a listing is wrong or out of date, tell us and we will fix it. Use the <a href="/pages/contact">contact page</a> and include the page URL plus what you are seeing on the official site. We treat pricing errors as priority, because a wrong price costs readers actual money.</p><h2>AI-assisted content</h2><p>AI assists with drafting, formatting and structure. It does not make editorial decisions, verify claims, or decide which tools we recommend. Our <a href="/pages/ai-content-disclosure">AI content disclosure</a> sets out the detail, and every article carries a named author.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'ai-content-disclosure', 'title': 'AI Content Disclosure', 'filename': 'ai-content-disclosure.html',
     'meta_title': 'AI Content Disclosure — MuftAI AI Tools Directory',
     'meta_desc': 'How MuftAI uses AI in content creation. Our transparent approach to AI-assisted writing, fact-checking, and editorial review.',
      'summary': 'Exactly where AI assists in our writing, where it does not, and who checks the output.',
      'summary_hi': 'Hindi mein: AI drafting aur formatting me madad karta hai. Editorial faisla aur verification AI nahi karta.',
     'content': '<h2>Our Approach to AI Content</h2><p>MuftAI uses AI tools as part of our content creation workflow. We believe in transparency about how AI is used on our site.</p><h2>What AI Helps With</h2><p>AI assists with: initial draft generation for tool descriptions and guides, structuring and formatting content, grammar and style improvements, and generating code examples and technical explanations.</p><h2>Human Oversight</h2><p>All AI-generated content is reviewed and edited by our editorial team. We verify factual claims, check tool availability and pricing, ensure accuracy of technical details, and maintain consistent quality and tone.</p><h2>What We Do Not Use AI For</h2><p>AI does not make editorial decisions about which tools to recommend or how to rate them. Our tool evaluations are based on genuine research and testing.</p><h2>Continuous Improvement</h2><p>We regularly review our AI content practices and update this disclosure as our processes evolve.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'affiliate-disclosure', 'title': 'Affiliate Disclosure', 'filename': 'affiliate-disclosure.html',
     'meta_title': 'Affiliate Disclosure — MuftAI AI Tools Directory',
     'meta_desc': 'MuftAI affiliate disclosure. How affiliate links work on our site and our commitment to honest, unbiased AI tool reviews.',
      'summary': 'Some outbound links pay us a commission. Here is what that does and does not change.',
      'summary_hi': 'Hindi mein: kuch links affiliate hain. Isse ranking nahi badalti — jo tool free nahi hai wahan hum "free nahi" likhte hain.',
     'content': '<h2>Affiliate Relationships</h2><p>MuftAI may participate in affiliate programs with some AI tool providers. This means we may earn a commission if you sign up for a paid plan through our links.</p><h2>How This Affects Our Content</h2><p>Affiliate relationships do not influence our tool recommendations, ratings, or reviews. We recommend tools based on their merit, free tier quality, and usefulness to our audience.</p><h2>Transparency</h2><p>We strive to clearly identify affiliate links where applicable. Our primary goal is to help users find the best free AI tools, regardless of affiliate opportunities.</p><h2>Free Tool Focus</h2><p>MuftAI primarily focuses on free tiers and free tools. We do not prioritize paid tools over free alternatives for affiliate revenue.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'copyright-notice', 'title': 'Copyright Notice', 'filename': 'copyright-notice.html',
     'meta_title': 'Copyright Notice — MuftAI AI Tools Directory',
     'meta_desc': 'Copyright information for MuftAI content, guides, and original material. Learn about permitted use and DMCA procedures.',
      'summary': 'Who owns what on MuftAI, what is fair to quote, and what is not.',
      'summary_hi': 'Hindi mein: chhota quote sahi attribution ke saath allowed hai, poora article nahi. Tool ke naam unke owners ke hain.',
     'content': '<h2>Copyright Ownership</h2><p>All original content on MuftAI, including guides, reviews, comparisons, and original graphics, is copyright MuftAI 2026. All rights reserved.</p><h2>Third-Party Trademarks</h2><p>Tool names, logos, and trademarks mentioned on MuftAI belong to their respective owners. Their use on our site is for informational purposes only and does not imply endorsement.</p><h2>Permitted Use</h2><p>You may share links to MuftAI content and quote brief excerpts with proper attribution. Reproducing substantial portions of our content without permission is not allowed.</p><h2>DMCA</h2><p>If you believe content on MuftAI infringes your copyright, please see our <a href="/pages/dmca">DMCA Policy</a> for takedown procedures.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'dmca', 'title': 'DMCA Policy', 'filename': 'dmca.html',
     'meta_title': 'DMCA Policy — MuftAI AI Tools Directory',
     'meta_desc': 'DMCA takedown policy for MuftAI. How to report copyright infringement and our process for handling DMCA notices.',
      'summary': 'How to file a takedown notice with us, and what happens after you do.',
      'summary_hi': 'Hindi mein: notice me copyrighted work, URL, contact info, good-faith statement aur signature hona chahiye.',
     'content': '<h2>DMCA Compliance</h2><p>MuftAI respects intellectual property rights and complies with the Digital Millennium Copyright Act (DMCA).</p><h2>Filing a DMCA Notice</h2><p>If you believe content on MuftAI infringes your copyright, please provide: identification of the copyrighted work, the URL of the infringing content, your contact information, a statement of good faith belief, and your physical or electronic signature.</p><h2>Response Process</h2><p>Upon receiving a valid DMCA notice, we will: promptly review the claim, remove or disable access to the infringing content, notify the content provider if applicable, and document the takedown for our records.</p><h2>Counter-Notification</h2><p>If you believe content was removed in error, you may file a counter-notification with the required legal information.</p><h2>Contact</h2><p>Send DMCA notices to our designated agent via the contact information on our <a href="/pages/contact">Contact</a> page.</p><p><strong>Last updated:</strong> September 2026</p>'},
    {'slug': 'accessibility', 'title': 'Accessibility Statement', 'filename': 'accessibility.html',
     'meta_title': 'Accessibility Statement — MuftAI AI Tools Directory',
     'meta_desc': 'MuftAI commitment to web accessibility. Learn about our WCAG compliance efforts and how to report accessibility issues.',
      'summary': 'The accessibility bar MuftAI holds itself to, and how to report a barrier.',
      'summary_hi': 'Hindi mein: hum WCAG 2.1 Level AA target karte hain. Koi barrier ho to contact page par report kijiye.',
     'content': '<h2>Our Commitment</h2><p>MuftAI is committed to making our website accessible to all users, including those with disabilities. We aim to conform to WCAG 2.1 Level AA guidelines.</p><h2>Accessibility Features</h2><p>Our site includes: semantic HTML structure for screen readers, keyboard navigation support, sufficient color contrast ratios, responsive design for all device sizes, descriptive alt text for images, ARIA labels for interactive elements, and skip navigation links.</p><h2>Known Limitations</h2><p>Some third-party content (advertisements, embedded widgets) may not fully meet accessibility standards. We continuously work to improve accessibility across the site.</p><h2>Reporting Issues</h2><p>If you encounter accessibility barriers on MuftAI, please contact us through our <a href="/pages/contact">Contact</a> page. We take all accessibility feedback seriously and will work to address issues promptly.</p><h2>Testing</h2><p>We regularly test our site with screen readers, keyboard-only navigation, and automated accessibility tools.</p><p><strong>Last updated:</strong> September 2026</p>'},
]

CUSTOM_APP_PAGES = [
    {'path': 'cv-builder/', 'title': 'Free CV Builder'},
    # The four sub-guides are generated by 08b_cv_pages.py with full metadata,
    # schema, images and cross-links, so they are no longer registered here.
]

EXTRA_PAGES = [
    {'path': 'pages/contact.html', 'title': 'Humein contact kijiye',
     'meta_title': 'Contact MuftAI — Report a Wrong Free Tier or Claim a Listing',
     'description': 'Report a wrong free-tier figure, request a correction, suggest a tool, or ask about a listing on MuftAI. We prioritise pricing errors.',
     'intro': 'Galat free-tier figure, koi missing tool, ya koi tooti hui link — yahan bataiye. Hum teen '
              'tarah ki report par kaam karte hain, aur pricing wali sabse pehle.',
     'caption': 'MuftAI contact page — galat free-tier figure, missing tool ya page ki galti kaise report karein.',
     'content':
      '<h2>Kis cheez ki report karein</h2>'
      '<p>Teen cheezein hain jo hum sabse seriously lete hain, aur teeno mein aapka seedha faayda hai:</p>'
      '<ul class="list-panel">'
      '<li><strong>Galat free-tier figure.</strong> Humne kisi tool par number likha hai jo provider ke apne pricing page se alag hai. Ye sabse urgent hai, kyunki galat price se aapka paisa nuksaan hota hai.</li>'
      '<li><strong>Tool missing hai.</strong> Aapko ek free AI tool mila hai jo humne list nahi kiya. Bataiye, hum check karenge.</li>'
      '<li><strong>Page ki galti.</strong> Link toota hua hai, figure galat hai, ya kuch aisa jo is list se baat karta ho.</li>'
      '</ul>'
      '<h2>Report karne ke liye kya bhejein</h2>'
      '<p>Teen cheezein bhejne se report turant actionable ban jaati hai:</p>'
      '<ol class="list-panel">'
      '<li><strong>Page ka URL</strong> — jaise <code>muftai.pages.dev/tools/kling-ai</code></li>'
      '<li><strong>Jo galat hai</strong> — "free credits 66 hain, official page par 30 likha hai" jaisa</li>'
      '<li><strong>Official page par kya likha hai</strong> — link ke saath, taaki hum khud dekh sakein</li>'
      '</ol>'
      '<h2>Sabse aasan tarika: feedback form</h2>'
      '<p>Har page par neeche ek <strong>Feedback</strong> button hai, aur footer me bhi '
      '<em>Found a mistake or a problem? Send feedback</em> likha hota hai. Wahan form '
      'bhar dijiye — message seedha site owner ke inbox me chali jaati hai. Login ki '
      'zaroorat nahi, aur kuch bhi save nahi hota. Galat free-tier figure ho toh '
      'type <em>Wrong information</em> chuniye. <a href="/pages/feedback">Feedback '
      'page par poori form</a> bhi hai.</p>'
      '<h2>Email kahan hai</h2>'
      f'<p>Is page par jo email address likha hai, wahi sahi hai. Hum {CONTACT_EMAIL} par '
      'sunte hain. Yeh abhi ek placeholder address hai — live domain par apna asli contact '
      'email daal lijiye, warna reader mail nahi kar paayega.</p>'
      '<h2>Response time</h2>'
      '<p>Hum 48 ghante ke andar reply karne ki koshish karte hain. Pricing error me hum '
      'priority dete hain, kyunki wahan delay ka nuksaan reader ko hota hai, humein nahi.</p>'
      '<h2>Jo hum nahi kar sakte</h2>'
      '<ul class="list-panel">'
      '<li><strong>Paid placement nahi.</strong> Hum kisi tool ko paid ranking nahi dete. Agar aap paid placement chahte hain, toh hum mana kar denge — aur yehi reason hai ki hamari ranking independent hai.</li>'
      '<li><strong>Bulk link nahi.</strong> Hum guest post aur link exchange ke liye khud nahi likhte. Kisi bhi commercial backlink offer par deal nahi hoga.</li>'
      '<li><strong>Legal advice nahi.</strong> Copyright ya trademark dispute me hum DMCA policy ke through process follow karte hain — <a href="/pages/dmca">DMCA policy</a> dekhiye.</li>'
      '</ul>'
      '<h2>Correction ka process</h2>'
      '<p>Report milne par hum teen cheezein karte hain: provider ka apna pricing page dobara '
      'check karte hain, figure update karte hain, aur page ka "Last verified" date update karte '
      'hain. Iska matlab hai ki har correction page par date ki tarah dikhta hai — aap dekh sakte '
      'hain ki ek claim kab theek hua.</p>'
      '<p>Detail <a href="/pages/editorial-policy">editorial policy</a> me hai.'},
]
