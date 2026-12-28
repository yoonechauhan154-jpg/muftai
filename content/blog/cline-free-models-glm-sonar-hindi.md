---
title: Cline Free Models Setup: GLM, Sonar Kaise Chalein
meta_title: Cline Free Models Setup: GLM, Sonar Kaise Chalein
meta_description: Cline free models ka asli setup — FREE-tagged promos, OpenRouter :free se GLM 5.2 aur Sonar ka sach. September 2026 ke verified steps ke saath.
slug: cline-free-models-glm-sonar-hindi
primary_keyword: Cline free models
secondary_keywords: GLM 5.2 Cline setup, OpenRouter free models, Cline API provider settings
keywords: Cline free models, GLM 5.2 Cline, OpenRouter free models, Cline API provider settings, Cline free model select, Sonar Cline free
published: September 23, 2026
---

**Cline free models chalane ke teen raaste hain, aur un teenon ka setup alag hai** — Cline ke apne FREE-tagged promo models, OpenRouter ke `:free` variants (jahan GLM 5.2 milta hai), aur Z AI ka native provider. Ye sab September 2026 mein live verify karke likha gaya hai. Ek imandar correction pehle hi: **Sonar (Perplexity) ka abhi koi free variant nahi hai** — neeche iska asli status detail mein hai.

## Cline ki API provider settings hoti kahan hai

Saare routes ek hi jagah se shuru hote hain: Cline panel mein **settings icon (⚙️)** press karo → **"API Provider" dropdown**. Yahi se aap provider badalte ho — Anthropic, OpenRouter, Z AI, OpenAI Compatible, Cline aur ClinePass sab isi ek dropdown mein hain.

Neeche **"Model" dropdown** mein aap specific model choose karte ho. Jo bhi route chuno, shuruaat yahin se hai.

## Route 1: Cline ke apne FREE-tagged models (bina API key)

Cline khud limited-time free model promotions chalata hai. Official docs ke mutabik ye models kisi bhi **Cline account** wale user ko milte hain, bina kisi API key ke. Current promos mein **GLM 5.2 aur DeepSeek V4 Flash** jaise models FREE tag ke saath aate hain — community setups ise "no API key needed" bata kar dikhate hain.

Setup:

1. Cline extension settings kholo → **API Provider = Cline** chuno (CLI mein `/settings` → Cline).
2. Model dropdown mein **FREE** tag wale models dhoondho — yahi unki pehchaan hai.
3. Sign-in/magic-link se Cline account banao aur quota use karo.

Teen catch hain jo docs saaf-saaf batate hain. Inhein alag-alag dhyan se padh lijiye:

- **Quota khatam hone par shift** — free quota khatam hone ke baad aapko **ClinePass ($9.99/month)** ya usage-billing par shift hona padta hai. ClinePass India mein lagbhag ₹900 (rate badalti rehti hai).
- **Sirf IDE aur CLI mein** — free models **sirf IDE extension aur CLI mein hain, Cline API mein nahi**. Agar aap API ke through kaam kar rahe ho, to ye route wahan kaam nahi karega.
- **Privacy warning — prompts training/improvement mein ja sakte hain** — docs kehta hain "**free model usage may be used to help improve model performance**". Yaani aapke code prompts training ya improvement mein use ho sakte hain. Agar aapka client ka private code hai, to ye route avoid karo.

## Route 2: OpenRouter `:free` variants — GLM 5.2 bilkul free

Doosra sabse stable raasta: OpenRouter par har model ka ek **`:free` catalog variant** hota hai (jo model list mein ho). September 2026 ki live list (22 free models) mein **`z-ai/glm-5.2:free`** hai — yaani GLM 5.2 aap Cline mein zero cost par chala sakte ho.

Setup:

1. openrouter.ai par sign up karo (credit card nahi chahiye) → **keys page** se API key copy karo.
2. Cline settings → **API Provider = OpenRouter** → key paste karo ("OpenRouter API Key" field mein).
3. Model dropdown mein `glm-5.2:free` type ya select karo. Chaaho to poori free pool ke liye **`openrouter/free`** router rakh sakte ho — wo support, context aur tool-calling ke hisaab se random free model pick karta hai.

Free models ki asli limits: **~20 requests/minute aur ~200 requests/day** (429 aaye matlab limit khatam). Sabse bada trap ye hai: **GLM 5.2 ka free variant sirf 33K context** deta hai — jabki paid GLM ka 1M hai.

Cline har turn aapka file tree aur open buffers bhejta hai, to 33K par lambi agent tasks jaldi bhar jayengi. Chhote tasks ke liye ye perfect hai, bade refactor ke liye nahi.

## Route 3: Z AI provider — GLM ka official (paid par sasta) raasta

Agar GLM ka regular driver banana hai, to OpenRouter free ke bajaye **native Z AI provider** use karo: settings → **API Provider = Z AI** → region (International/China) → Z AI API key → Model dropdown. Key `z.ai/model-api` se milti hai.

GLM Coding Plans (`z.ai/subscribe`) subscribe karke wahi key Cline mein paste kar sakte ho — ye prompt-based plan hai, traditional token billing nahi.

**OpenAI Compatible** provider chuno, Base URL `https://api.z.ai/api/coding/paas/v4`, model `glm-5.2`, aur **context window 1000000** set karo. Warna Cline default window par purana context chhod deta hai.

Do cheezein GLM + Cline mein already known hain: **thinking UI se off nahi hota** (thinking tokens output mein bill hote hain), aur tool-call parsing par open-weight models kabhi kabhi reh jaate hain — pehle turns par command approval on rakho.

## Sonar ka sach: free variant abhi nahi hai

Topic mein Sonar zaroor tha, to imandari se: **September 22, 2026 ki OpenRouter free list (22 models) mein Perplexity Sonar kahin nahi hai** — koi `sonar:free` variant exist nahi karta. Sonar paid hai (Perplexity API ya paid aggregator credits).

Jo videos "Sonar free in Cline" bolti hain, wo ya toh purani news hain ya Cline ke rotating promo ki baat kar rahi hain. Aaj verify karke chalein toh free dropdown mein Sonar nahi dikhega. Sonar chahiye toh OpenRouter par credits daalo ya Perplexity API key lo. Free mein abhi GLM 5.2, Qwen, Gemma aur Nemotron jaise models mil rahe hain.

## Free models ki Cline-specific limitations

- **Rate limits** — 20/min, 200/day. Ek agent ek hi session mein easily 40-50 calls kar leta hai, to quota poore din nahi chalta.
- **Context traps** — free variant har model ka alag context deta hai (GLM 5.2 free = 33K). Cline mein context window manually match karo.
- **Data policy** — Cline FREE promo models "improve model quality" mein use ho sakte hain. OpenRouter free models par bhi provider logging aur training clauses alag-alag hote hain. Sensitive repo ke liye paid provider hi lo.
- **Tool-call reliability** — free aur open-weight models par diff-edit calls kabhi kabhi miss hoti hain. Plan mode mein task define karke Act mode chalana better rehta hai.
- **No free lunch forever** — free quota ke baad ClinePass ($9.99/mo) ya credits. OpenRouter free models bhi bina notice ke badal sakte hain.

Recap: **Cline free models ka formula = Cline FREE promo (bina key) + OpenRouter `:free` (GLM 5.2, 33K context ke saath) + Z AI native (jab kaam serious ho jaye). Sonar abhi ke liye free nahi hai.** Settings ka rasta ek hi hai: ⚙️ → API Provider → Model dropdown.

## Kya ye India ke users ke liye chalega?

Iss post ke live checks mein India ke liye koi alag restriction nahi mili — free limits aur Cline ke promo models documented tarah se Cline account wale kisi bhi user ko milte hain. Lekin ye main verify nahi kar paya, to do honest points:

- **Koi bhi region-locking ya country allowlist** ka mention official Cline docs mein nahi mila. Ye OpenRouter aur Cline dono ke liye alag-alag check maangta hai.
- **Jahan country, billing ya sanctions se doubt ho**, wahan OpenRouter aur Cline ke official pricing/terms pages dekh lo — yahin ek se badhkar official source hai.

Exact current status ke liye apne OpenRouter account ke credits page aur Cline account ka quota screen dekho, kyunki ye numbers roz badal sakte hain.

## Free quota khatam hone par kya hota hai?

Ye pehle se pata hona chahiye, warna beech mein surprise milta hai:

- **Cline FREE promo quota khatam** — aap ClinePass ($9.99/month) ya usage-billing par shift hote ho.
- **OpenRouter `:free` limit cross (200/day ya 20/min)** — **429 error** aata hai. Iska matlab model badal do ya agli window ka wait karo.
- **OpenRouter credits khatam** — GLM 5.2 abhi nahi chalegi; paid GLM 1M context ke saath lena padega.
- **ClinePass promo free models** — promo period khatam hone par woh models bhi paid list mein chale jaate hain.

## Free model na chal raha ho toh ye check karo

- **Model list mein `:free` tag nahi dikh raha** — wo model abhi free catalog mein nahi hai, ya aapke region mein available nahi hai.
- **Context error / prompt too long** — 33K limit cross ho rahi hai. Files chhoti rakho ya task ko tukdo mein todo.
- **Tool-call atak raha hai** — Plan mode mein task define karke Act mode chalao, aur pehle turns par approval on rakho.
- **429 error** — rate limit. Thoda ruko ya OpenRouter router badal do.
- **Cline mein model dikh raha hai par API call fail** — free models Cline API mein supported nahi hain; IDE extension ya CLI use karo.

## FAQs

### Cline mein free models kaise select karein?

Teen tarike. (1) API Provider dropdown mein **Cline** chuno aur **FREE** tag wale models pick karo — Cline account chahiye, API key nahi. (2) **OpenRouter** provider aur API key se model dropdown mein `glm-5.2` jaise `:free` variants chuno. (3) Promo period mein **ClinePass** provider bhi free models dikhata hai. Teeno settings icon (⚙️) ke API Provider section mein hi hain.

### Kya Cline mein GLM 5.2 sach mein free chal sakta hai?

Haan — OpenRouter ke `z-ai/glm-5.2:free` variant se, credit card ke bina (sirf account + API key). Limits: ~20 req/min, 200 req/day, aur **sirf 33K context**. Zyada serious usage ke liye Z AI ka native provider ya GLM Coding Plan better hai, kyunki usme full 1M context aur stable rate limits milte hain.

### Sonar ko Cline mein free kaise chalayein?

Abhi nahi chal sakta. September 2026 tak OpenRouter par Sonar ka koi `:free` variant nahi hai, aur Cline ke FREE promo models mein bhi Sonar officially listed nahi hai. Sonar ke liye Perplexity API key ya OpenRouter credits chahiye. Free chahiye toh GLM, Qwen aur Gemma free variants dekho.

### Cline FREE promo models aur OpenRouter free models mein kya farak hai?

Cline FREE models bina API key aate hain, lekin **sirf IDE aur CLI mein** (Cline API par nahi), quota-based hain, aur unka usage "model improvement" mein lag sakta hai. OpenRouter free models har OpenAI-compatible tool mein chalte hain, per-model rate limits (200/day) ke saath aate hain, aur har model ka context apna alag hota hai.
