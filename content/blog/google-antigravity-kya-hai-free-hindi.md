---
title: Google Antigravity Kya Hai? Free Kaise Chalein
meta_title: Google Antigravity Kya Hai? Free Kaise Chalein
meta_description: Google Antigravity ka agent-first app ab bhi $0 par free hai — kaunsa model milta hai, download se pehle task tak ke official steps, aur free limits.
slug: google-antigravity-kya-hai-free-hindi
primary_keyword: Google Antigravity
secondary_keywords: Google Antigravity free, Antigravity 2.0 setup, Antigravity IDE download
keywords: Google Antigravity, Google Antigravity free, Antigravity 2.0, Antigravity kya hai, Antigravity IDE download, Google Antigravity setup
published: September 23, 2026
---

**Google Antigravity Google ka agent-first development platform hai — aur September 2026 mein bhi iska Individual plan $0/month par live hai.** Iske andar Gemini ke Flash/Pro models, khud ke Claude aur GPT-OSS tak ka access milta hai, bina subscription ke. Ye post official docs, pricing page aur Google ke blog se verify karke batati hai ye kya hai, free kaise chalta hai, aur 10 minute mein kaise shuru karte hain.

## Google Antigravity kya hai

Google ne ise **18 November 2025** ko launch kiya tha — AI IDE nahi, balki ek **agentic development platform**. Isme browser control, async agent conversations aur agent-first UI hai, jahan agent khud plan karke end-to-end software tasks chalata hai. Launch ke waqt public preview "at no charge" tha, Gemini 3 Pro par generous rate limits ke saath.

Ab ye do hisso mein chalta hai:

- **Antigravity 2.0** (19 May 2026 ko aaya) — ek **standalone desktop app jisme IDE hi nahi hai**. Agent conversations Projects ke around group hote hain (ek project mein multiple folders/repos), aur isme **dynamic subagents, JSON hooks aur scheduled tasks (crons)** hain. Slash commands jaise `/goal` (task khatam hone tak bina ruke), `/grill-me` (implement se pehle sawaal poochho), `/schedule` aur `/browser` iske core hain.
- **Antigravity IDE** — purana agent-powered IDE ab bhi available hai (developers ke liye recommended), aur **Antigravity CLI (`agy`)** + SDK bhi. Purana IDE app update hoke 2.0 ban jaata hai, aur dono icons alag dikhhte hain (2.0 = white background, IDE = black grid).

Platforms: **macOS (Monterey 12+), Windows 10 64-bit, Linux** (Ubuntu 20+, Debian 10+, Fedora 36+, RHEL 8+ — glibc 2.28+).

## Google Antigravity free kaise hai — $0 plan ka asli padta-khaata

Pricing page (September 2026 mein live verify kiya) ke mutabik **Individual plan $0/month** par milta hai, jisme:

- **Agent models:** Gemini 3.8 Flash, 3.7 Flash, 3.6 Flash, **3.1 Pro**, **Claude Sonnet & Opus 4.6**, aur **gpt-oss-120b** — teeno families ek hi free plan mein.
- **Unlimited tab completions** aur **unlimited command requests**.
- **Basic weekly rate limits** — bas yahi free ka asli boundary hai.

Yaani "free" ka matlab hai: model access aur core features sab mile, sirf weekly quota basic hai. Launch waqt rate limits har 5 ghante mein reset hoti the (footnote ke mutabik, workload ke hisaab se); ab weekly basic limit wala model hai.

Ek official nuance: **non-Gemini models (Claude/GPT-OSS) capacity ke chakkar mein alag fixed rate limit par chalte hain** — Gemini quota unke liye shared nahi.

Paid ladder sirf limit badhane ke liye hai: **Google AI Pro $20/month** (India mein lagbhag ₹1,700-1,800, rate badalti rehti hai). Iske upar **Google AI Ultra $100/month** (Pro ka 5x tokens) aur **$200/month** (20x) aate hain.

Google ne 19 May 2026 ko top tier $250 se $200 kiya aur $100 wala naya tier add kiya. Base plans se AI credits hata diye gaye hain — credits ab sirf overage ke liye. Yaani shuru karne ke liye paisa **$0**.

## Download se pehle task tak: setup steps

Official getting-started ke according:

1. **Download:** `antigravity.google/download` par jaake apna OS chuno (Apple Silicon/Intel, Windows x64/ARM64, Linux x64/ARM64). Installer "Keep Both" vs "Replace" poochhe to **Replace** chuno.
2. **Project banao:** app kholo → left sidebar mein **"+" icon → New Project → Add Folder** (ek ya zyada local folders/Git repos — multiple folders se agent ko cross-repo context milta hai) → **Create**.
3. **Pehla agent task:** naya conversation (⌘N/Ctrl+N) mein apna kaam likho. Agent plan banata hai, artifacts (plans, screenshots, diffs) produce karta hai — jin par aap comment karke feedback de sakte ho bina agent roke.
4. **Verify karte jao:** Antigravity ka core philosophy hai task-level artifacts + verification results — "trust" ka point yahi hai. Har diff approval par rakho.

Handy slash commands shuru mein: `/goal` (bina ruke task pura karo) aur `/grill-me` (implement se pehle clarifying questions). Iske saath `/browser` (Chrome-based browser debugging) bhi hai.

Ek practical baat: 2.0 mein conversations repo ke bajaye **project** ke around group hote hain. Matlab ek hi project se frontend folder, backend repo aur docs — teenon ka context agent ko ek saath mil jaata hai. Har project apne agent settings aur permissions khud rakhta hai. Non-dev users bhi isi liye Agent Manager jise "knowledge work" ke liye use kar rahe hain.

## CLI se chalna ho toh: `agy` wala raasta

Terminal wale log ke liye same platform CLI par bhi hai:

- **macOS/Linux:** `curl -fsSL https://antigravity.google/cli/install.sh | bash`
- **Windows (PowerShell):** `irm https://antigravity.google/cli/install.ps1 | iex`

Phir project folder mein `agy` chalao. Pehli baar color scheme, rendering mode (Alt-Screen/Inline) aur **workspace trust** poocha jaata hai. Trust confirm karte hi agent files index kar leta hai — bas prompt likho, jaise *"Write a simple python script to fetch web page text"*.

## Kya ye India mein available hai?

Seedhi baat: **ye post India ke liye is platform ki availability confirm nahi kar sakti.** Is post ke sab verification official docs, pricing page aur Google ke blog par the, aur unme kisi country allowlist ya region block ka koi mention nahi mila. Lekin unka matlab ye nahi ki availability confirm ho gayi.

Jo pata hai aur jo nahi, wo alag-alag:

- **Pata hai:** Individual plan $0/month hai aur agents, models aur docs par koi country restriction mention nahi hai. Windows 10 64-bit bhi officially supported platform list mein hai.
- **Nahi pata:** kya India specifically listed hai, aur kya koi sign-up, billing ya sanctioned-region check lagta hai. Ye main verify nahi kar paya, to guess nahi karunga.

Abhi ye karo (5 minute ka kaam hai):

- `antigravity.google/download` kholo aur apne OS ka installer actually milta hai ya nahi, ye dekh lo
- App kholke ek project bana lo — **tabhi pata chalega ki sign-up par koi block hai ya nahi**
- Pricing page par apne region ka final confirmation lo

Agar install ho jaye aur Individual plan $0 dikhe, to availability ka masla khatam — aur jo bhi dikhe, wahi sabse authoritative source hai.

## Free plan ki limitations (ye mat bhoolna)

- **Weekly basic quota** — heavy multi-agent days par limit jaldi touch ho sakti hai. Tab Pro $20 ka rasta hai; koi "unlimited free" nahi hai.
- **Non-Gemini fixed limits** — Claude/OSS models alag fixed quota par hain, capacity ke waqt pehle Gemini hi zyada chalega.
- **Rate limits workload-based** — simple tasks zyada prompts chalate hain, mushkil tasks kam. Google khud kehta hai "very small fraction" power users 5-hour/weekly limits tak pahunchte the.
- **Credits ab overage hain** — base plan mein included credits nahi, limit ke baad paisa extra.
- Enterprise Google Cloud wala route (Gemini Enterprise Agent Platform) consumption-based billing par hai — free list mein mat gino.

Ek tip se khatam: Antigravity free hai, lekin **quota usage aapka sabse pehla signal hai**. `/usage` command har model-quota dikhata hai, to pehle hafte ise khula chhod do aur dekho ki weekly limit aapke real workflow ke liye enough hai ya nahi. Aur haan — ye model-based quota page abhi bhi badal raha hai, isliye plan ka page hamesha official pricing se verify karo.

## Free limit khatam ho jaye toh kya karein?

Teen raaste hain, aur teenon ke liye pehle `/usage` dekh lo:

- **Weekly quota khatam** — Pro $20/month, Google AI Ultra $100/month (5x) ya $200/month (20x). Google ne dono Ultra tiers 19 May 2026 ko re-price kiya tha.
- **Base plan ke baad extra kaam** — AI credits ab overage ke liye hain, plan mein included nahi.
- **Model ek hi slow chal raha hai** — non-Gemini models capacity ke waqt fixed limit par hain, to Gemini wale model par switch karna quota bachata hai.

CLI aur IDE dono mein `/usage` se live quota dekh sakte ho.

## Common failure states aur fix

- **Installer mil hi nahi raha** — `antigravity.google/download` par apna OS select karna mat bhoolna; bina selection ke direct download nahi milta.
- **"Replace" vs "Keep Both" confusion** — upgrade karte waqt **Replace** chuno, warna purana IDE aur 2.0 dono alag-alag icons ke saath reh jaate hain.
- **CLI pehli baar kaam nahi kar raha** — `agy` ko project folder ke andar chalao, aur **workspace trust** confirm karo. Trust ke bina agent files index hi nahi karta.
- **Agent plan hi nahi bana raha** — naya conversation `⌘N/Ctrl+N` se kholo, purane project view mein type kar rahe ho.
- **Quota jaldi khatam ho raha hai** — `/usage` se dekho kaunsa model sabse zyada consume kar raha hai, aur simple tasks ek hi model par rakho.
- **Non-Gemini model ruk raha hai** — ye capacity signal hai, bug nahi. Gemini wale model par shift karo.
- **Credit se related error** — base plan mein included credits nahi hain, to overage billing enable honi chahiye.

## FAQs

### Google Antigravity kya hai aur ye free kya hai?

Ye Google ka agent-first development platform hai (launch 18 November 2025). Isme agent browser, terminal aur artifacts ke saath end-to-end tasks khud karta hai. Ab iska **Individual plan $0/month** hai: Gemini 3.8/3.7/3.6 Flash, 3.1 Pro, Claude Sonnet & Opus 4.6 aur gpt-oss-120b tak free access. Unlimited tab completions aur basic weekly rate limits bhi iske saath aate hain.

### Antigravity 2.0 aur Antigravity IDE mein kya farak hai?

2.0 (19 May 2026) ek standalone desktop app hai jisme **IDE nahi** — sirf agent-first surface: projects, dynamic subagents, JSON hooks aur scheduled tasks. Isme `/goal` aur `/grill-me` jaise commands bhi hain. Antigravity IDE wahi purana agent-powered IDE hai jo abhi bhi separately available hai, aur developers dono ko saath "dual-wield" karte hain.

### Free plan mein kaunse models milte hain?

Gemini 3.8 Flash, 3.7 Flash, 3.6 Flash, Gemini 3.1 Pro, Claude Sonnet & Opus 4.6 aur gpt-oss-120b. Non-Gemini models capacity ke kaaran alag fixed rate limit par chalte hain — free Gemini quota unke liye shared nahi hai.

### Free ke baad limit hit ho jaye toh kya karna hai?

Teen options: Google AI Pro $20/month (generous limits), Google AI Ultra $100/month (5x) ya $200/month (20x) — dono Ultra tiers 19 May 2026 ko re-price hue the. Base plans mein AI credits ab overage ke liye hain, included nahi. CLI aur IDE dono mein `/usage` se live quota dekh sakte ho.
