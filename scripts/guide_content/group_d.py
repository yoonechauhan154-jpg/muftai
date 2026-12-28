# Long-form guide bodies, group D — models / speech.
# Kept separate from 06b_expanded_guides.py so the four groups can be written
# and reviewed independently. This file holds Mistral, SDXL and Whisper.
#
# Hard rule applied throughout: no price, credit figure, free-tier number,
# context size or benchmark score appears that is not present in the tool's
# own record in 05_tools_cm.py. Where a number was wanted and the data did
# not support one, the guidance points the reader at the official page instead.

GUIDES = {

    'mistral-guide': {
        'intro': (
            '<p>Mistral is the family people meet when they want a capable model '
            'without a frontier bill. Two properties make it distinctive, and '
            'they pull in opposite directions. The models are small enough to run '
            'on ordinary hardware, and the smaller ones are fast enough that '
            'you can serve several at once.</p>'
            '<p>That second property is the one people underestimate. On this site '
            'Mistral appears in the <a href="/pages/models-tools">open models</a> '
            'category next to Llama 3, and the honest comparison is not "which is '
            'smarter". It is "which one will actually fit, and which one you can '
            'run a service on". This guide covers where the line between the '
            'families actually sits, why fast-and-local beats big-and-remote for '
            'a lot of work, and where Mistral is the wrong pick.</p>'
        ),
        'sections': [
            ('Do you need a frontier model? Probably not',
             '<p>Most people reach for a large hosted model out of habit rather '
             'than need. If your task is classification, extraction, routing, '
             'summarising text you already trust, or a first-draft response with '
             'a human editing it. A smaller local model is usually the better '
             'engineering decision. It is faster, it costs nothing per call, and '
             'the text never leaves your machine.</p>'
             '<p>The moment the requirement genuinely changes, the reasoning changes '
             'with it. Long multi-step reasoning across a large document, code '
             'refactoring across a big repository, or anything where a wrong '
             'answer is expensive rather than merely annoying. Those are cases where '
             'the larger hosted model earns its cost.</p>'
             '<table class="compare-table"><thead><tr><th>Your task</th>'
             '<th>What you need</th><th>Why</th></tr></thead><tbody>'
             '<tr><td>Classifying text, routing, extraction</td>'
             '<td>A small local model</td><td>Fast, free per call, and the data never leaves your machine</td></tr>'
             '<tr><td>Drafting, then a human edit</td><td>A small local model</td>'
             '<td>Editing costs more than generation</td></tr>'
             '<tr><td>Reasoning over a long document</td><td>A large hosted model</td>'
             '<td>Small models degrade over a long chain</td></tr>'
             '<tr><td>Multi-file refactoring</td><td>A large hosted model</td>'
             '<td>You have to load the whole repository at once</td></tr>'
             '</tbody></table>'),
            ('Small and fast — that combination is the real argument',
             '<p>Two properties define Mistral: it is fast and '
             'lightweight, good for local use and for prototypes. Combined with '
             'the open weights, that unlocks the thing hosted APIs will not sell '
             'you — <strong>a service where the model runs on your own machines</strong>.</p>'
             '<p>That changes the economics. There is no per-token cost, so a '
             'request that is too small, too frequent, or too boring to be worth '
             'an API call is simply free. Batch classification, log triage, a '
             'search re-ranker, a preview environment — all of these become '
             'practical when the marginal cost of one more request is zero.</p>'
             '<p>It also changes the privacy posture, and for a lot of '
             'organisations that alone settles the question. Client data, '
             'internal documents, unreleased code: with a local model none of it '
             'goes anywhere, because there is nowhere to send it.</p>'),
            ('From prototype to production: what changes',
             '<p>The prototype phase is where Mistral is at its most comfortable. '
             'You can try several approaches, keep the best one, and discard the '
             'rest without a bill. Strong text capabilities and fast iteration '
             'make that loop cheap.</p>'
             '<p>Production is where the constraints bite. Three things need an '
             'answer before you commit:</p>'
             '<ol class="list-panel">'
             '<li><strong>Serving.</strong> Someone has to run this. Whether that '
             'is a single machine you already own or a small cluster is a '
             'decision about your operations, not about the model.</li>'
             '<li><strong>Headroom.</strong> Real traffic is bursty. Size for the '
             'peak you actually see, not the average.</li>'
             '<li><strong>Fallback.</strong> Have a path for when the local model '
             'is down or when a request genuinely needs more capability than you host.</li>'
             '</ol>'
             '<p>Running the weights locally needs a compatible runtime, so treat '
             'that setup as part of the work rather than an afterthought. Our '
             '<a href="/pages/blog/ollama-local-ai-models-free-hindi">Ollama guide</a> '
             'covers the runtime side in detail.</p>'),
            ('Mistral or Llama 3 — how to choose',
             '<p>Both sit in the open-models category and both run locally. The '
             'useful axes are size and what the licence permits, not benchmark '
             'position.</p>'
             '<table class="compare-table"><thead><tr><th></th>'
             '<th>Mistral</th><th>Llama 3</th></tr></thead><tbody>'
             '<tr><td>Primary emphasis</td><td>Fast and lightweight</td>'
             '<td>Privacy-friendly local use, open access</td></tr>'
             '<tr><td>Local hardware</td><td>Lower</td><td>Higher</td></tr>'
             '<tr><td>Community</td><td>Strong</td><td>Strong</td></tr>'
             '<tr><td>Swapping when it is too small</td><td>Cheaper — less hardware sunk</td>'
             '<td>More expensive to move off</td></tr>'
             '</tbody></table>'
             '<p>The practical consequence: if you are unsure, start with the '
             'lighter one. Upgrading is easy; downgrading after you have built '
             'around a bigger model is not.</p>'),
            ('Common mistakes',
             '<ul class="list-panel">'
             '<li><strong>Sending everything to one model.</strong> Routing '
             'small jobs to small models is what stops you burning expensive '
             'compute on work a free tier could have handled.</li>'
             '<li><strong>Underestimating the hardware.</strong> "Local" still '
             'means memory. Launching your own setup without checking your '
             'machine\'s capacity is the most common mistake.</li>'
             '<li><strong>Reading local as free access.</strong> Compute '
             'is not free — it is electricity, hardware and your time. The '
             'per-request cost is zero; the total cost is not.</li>'
             '</ul>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> teams with real volume, sensitive '
            'data, or a need for zero per-request cost — and anyone prototyping '
            'freely before committing.</p>'
            '<p><strong>Who it does not suit:</strong> single small projects, or '
            'any task where the largest available model is genuinely required. '
            'A hosted plan you pay for only on the requests that need it '
            'serves those cases better.</p>'
        ),
        'faqs': [
            ('Will Mistral\'s small models run on my laptop?',
             'They need weights, and those load into memory. Do not start '
             'without checking your laptop\'s capacity — being "local" does not '
             'mean it runs on every machine. The official model card lists the '
             'minimum requirement.'),
            ('Will a small model be enough, or do I need a big one?',
             'Start small. If the output falls short of what you need, move '
             'up. Local compute is free, so switching is cheap — but every '
             'switch means checking your setup again.'),
            ('Hosted API or local model — which should I choose?',
             'Go local if the data is confidential or the request volume is '
             'high enough for per-token cost to matter. Go hosted if you need '
             'a single file, quickly, with no setup at all.'),
            ('How do you move from prototype to production?',
             'Decide three things in advance: how serving will work, how much '
             'headroom you need for peak load, and what the fallback is if the '
             'tool goes down. A prototype cannot answer any of the three.'),
        ],
    },

    'sdxl-guide': {
        'intro': (
            '<p>SDXL sits in an awkward and useful place: it is old enough to be '
            'completely settled, and good enough that a great deal of production '
            'work still gets done with it. Newer models get the headlines, but '
            '"newer" and "better for your job" are different claims.</p>'
            '<p>This guide covers the case for SDXL specifically, what the open '
            'image tools actually give you, how local generation works in '
            'practice. And — the part that decides commercial questions — where the '
            'licensing line sits.</p>'
        ),
        'sections': [
            ('What open image quality actually means',
             '<p>Open image generation gives you three things a hosted service '
             'cannot: unlimited runs with no credit counter, no queue behind '
             'anyone else, and images that never leave your machine. For '
             'iteration-heavy work — finding a look, testing a composition, '
             'generating a hundred variations of one idea — that is worth more '
             'than any single quality difference.</p>'
             '<p>Production visuals is where SDXL is a genuine answer rather than '
             'a compromise. Flexible generation, strong editing capabilities, and '
             'the maturity that comes from being widely deployed, all count for '
             'something when a pipeline has to be predictable.</p>'
             '<table class="compare-table"><thead><tr><th></th>'
             '<th>Open/local (SDXL)</th><th>Hosted service</th></tr></thead><tbody>'
             '<tr><td>Runs</td><td>Unlimited, on your own machine</td><td>Credit-limited</td></tr>'
             '<tr><td>Queue</td><td>None — it is your own</td><td>Shared, and you may have to wait</td></tr>'
             '<tr><td>Data</td><td>Never leaves your machine</td><td>Goes to the provider</td></tr>'
             '<tr><td>Setup cost</td><td>Time + hardware</td><td>Zero</td></tr>'
             '<tr><td>Batch work</td><td>Free after the machine exists</td><td>Paid per image</td></tr>'
             '</tbody></table>'),
            ('How local generation is set up',
             '<p>The pattern is always the same, whichever tool you pick: you '
             'obtain model weights, install a runtime, load the model, then run '
             'it against prompts and settings until the output matches what you want.</p>'
             '<p>Two practical points that save real time. First, a <strong>seed</strong> '
             'lets you reproduce an image exactly. Change the prompt without '
             'noting the seed and you cannot get back to the version you liked. '
             'Record it every time.</p>'
             '<p>Second, layer the iteration. Establish composition and '
             'subject at a cheap resolution, then move to full resolution only '
             'once the framing is right. Re-rolling at full quality while you are '
             'still deciding the composition is the most common waste of local '
             'compute.</p>'
             '<p>Our <a href="/pages/blog/ollama-local-ai-models-free-hindi">Ollama '
             'guide</a> covers the runtime and hardware side for text models; the '
             'principles carry over, and the memory requirement is higher.</p>'),
            ('But is SDXL still the right pick?',
             '<p>Honestly: often yes, and the test is specific. Choose it when:</p>'
             '<ul class="list-panel">'
             '<li>You need unlimited runs and are worried about the credit meter</li>'
             '<li>You need predictable, settled behaviour — a new model '
             'changes every month, SDXL does not</li>'
             '<li>Your pipeline needs one repeatable step that has to run '
             'again and again</li>'
             '<li>Data must not leave your machine</li>'
             '</ul>'
             '<p>Choose something else when you need the highest possible quality '
             'on a hero image and can afford a hosted run, or when the tool needs '
             'a level of prompt adherence you would rather not fight.</p>'
             '<p>The "which is newest" framing is the wrong question for image '
             'work. What matters is which one you can run a hundred times and get '
             'the same kind of result.</p>'),
            ('Licensing: read this before commercial work',
             '<p>This is the section that decides real projects, and it is the one '
             'most often skipped. Open weights and a commercial licence are '
             '<strong>different things</strong>. Running a model locally is free; '
             'using its <em>output</em> commercially is governed by the licence '
             'that ships with it.</p>'
             '<p>Before any client or brand work, check two things: what the '
             'model licence permits for commercial output, and whether it '
             'requires attribution or restricts certain uses. Where you are '
             'unsure, the model card is the authoritative source — not a forum '
             'answer, and not a tool page including this one.</p>'
             '<p>Our general position is on the <a href="/pages/editorial-policy">'
             'editorial policy</a> page: the licence answers the licence '
             'question, and we will not guess at it on a tool page.</p>'),
            ('Common mistakes',
             '<ul class="list-panel">'
             '<li><strong>Not recording the seed.</strong> A favourite result '
             'you cannot reproduce.</li>'
             '<li><strong>Iterating at full resolution.</strong> Decide the '
             'composition first; the cost comes second.</li>'
             '<li><strong>Equating a free licence with free output.</strong> '
             'Running it is free; commercial use is a separate question.</li>'
             '<li><strong>Underestimating setup.</strong> Weights, runtime, '
             'memory, settings — four separate steps, and the first takes the '
             'longest.</li>'
             '</ul>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> anyone with volume, a repeat '
            'pipeline, or a data-handling requirement that rules out a hosted '
            'service — and anyone who wants predictable settled behaviour.</p>'
            '<p><strong>Who it does not suit:</strong> a single hero image where '
            'maximum quality matters more than cost, or anyone unwilling to do '
            'the one-time setup.</p>'
        ),
        'faqs': [
            ('Is SDXL still as good as newer models?',
             'Do not judge it by model identity at the start. Run one test on '
             'your own work — composition, style, output — and the model that '
             'gives you predictable results is the right pick. SDXL\'s '
             'advantage is still settled behaviour, not being the newest.'),
            ('How much hardware do I need to generate locally?',
             'It depends on model size, and the exact minimum is written on '
             'the model card — that is the authoritative source. Larger '
             'versions need more memory; smaller versions were built to run on '
             'an ordinary laptop.'),
            ('Can I use SDXL output commercially?',
             'That is a licence question, and the answer is on the model card. '
             'Open weights do not mean a commercial licence. Read the licence '
             'before doing client or brand work — a tool page or a forum answer '
             'is not enough.'),
            ('Why does every image look different when the prompt is the same?',
             'Fix the seed. Note the seed on every generation, and only then can '
             'you rebuild the same image. Without the seed you cannot '
             'reproduce your favourite result.'),
        ],
    },

    'whisper-guide': {
        'intro': (
            '<p>Whisper is the tool to reach for when you have audio and you need '
            'text, and the reason it became the default is not accuracy alone. It '
            'is that it works offline, on languages most hosted services '
            'handle badly, and it does it without a subscription.</p>'
            '<p>That combination makes it quietly important. Journalism, research, '
            'interviews, lecture recordings, support calls, a language your '
            'provider has weak coverage for. Whisper is free and open source, it '
            'works locally, and its multilingual support is the strongest thing '
            'in this category. This guide covers when it beats a hosted '
            'transcriber, the accuracy tiers, and where it will let you down.</p>'
        ),
        'sections': [
            ('When to use a hosted service, when to use Whisper',
             '<p>Hosted transcription services are excellent when you need one '
             'clean file turned around quickly. And their speaker diarisation and '
             'punctuation are usually better than anything you will assemble '
             'locally. They charge per minute, and they upload your audio.</p>'
             '<p>Whisper wins on a different set of conditions, and those are '
             'commoner than the marketing suggests:</p>'
             '<table class="compare-table"><thead><tr><th>Question</th>'
             '<th>Local (Whisper)</th><th>Hosted service</th></tr></thead><tbody>'
             '<tr><td>Cost at volume</td><td>Free after the machine exists</td><td>Paid per minute</td></tr>'
             '<tr><td>Privacy</td><td>Audio stays on your machine</td><td>Uploaded</td></tr>'
             '<tr><td>Weak language coverage</td><td>Strong multilingual support</td><td>Varies by provider</td></tr>'
             '<tr><td>Offline / no connectivity</td><td>Works fully offline</td><td>Needs an internet connection</td></tr>'
             '<tr><td>Turnaround for one file</td><td>Depends on your hardware</td><td>Usually fastest</td></tr>'
             '<tr><td>Speaker labels</td><td>You have to assemble them</td><td>Often included</td></tr>'
             '</tbody></table>'
             '<p>If your audio is confidential, is in a language with thin hosted '
             'support, or is arriving in enough volume that per-minute cost '
             'bites, local is the obvious answer.</p>'),
            ('There are accuracy tiers — pick the right one',
             '<p>Whisper comes in sizes, and the size you choose is the main '
             'accuracy decision you make. Bigger models handle accents, background '
             'noise, overlapping speakers and technical vocabulary better. Smaller '
             'models are fast and are fine for clean, single-speaker audio.</p>'
             '<p>The mistake is running the largest model on everything. If most '
             'of your audio is clean and single-speaker, a mid-size model will be '
             'close enough and considerably faster. Save the largest model for '
             'the difficult recordings — it is roughly where the extra time goes.</p>'
             '<p>Whisper works offline and you can install it from a package '
             'repository, so the practical barrier is the runtime rather than an '
             'account. Our <a href="/pages/blog/ollama-local-ai-models-free-hindi">'
             'Ollama guide</a> covers local runtimes generally.</p>'),
            ('What the output will not give you',
             '<p>Raw transcript text is not a usable document. Three things almost '
             'always need attention, and knowing which are missing saves you from '
             'shipping something unusable:</p>'
             '<ul class="list-panel">'
             '<li><strong>Speaker labels.</strong> The model often returns '
             'two people talking as one run of text. Expect to assign speakers '
             'yourself or '
             'use a tool that does it.</li>'
             '<li><strong>Punctuation.</strong> Whisper adds some, not reliable '
             'paragraphing. Assume a cleanup pass.</li>'
             '<li><strong>Proper nouns.</strong> Names, product terms and jargon '
             'come out as phonetic guesses. A short word list of terms you care '
             'about makes a large difference.</li>'
             '</ul>'
             '<p>For search, indexing or a summary, a slightly imperfect '
             'transcript is fine. For quoting someone verbatim, it is not — check '
             'the exact words against the audio.</p>'),
            ('Hindi aur regional languages',
             '<p>This is where Whisper earns its reputation. Its multilingual '
             'support is the strongest reason to prefer it locally, and for '
             'Hindi, Hinglish and code-mixed speech it is often the only realistic '
             'free option.</p>'
             '<p>Two honest caveats. Code-mixed audio — Hindi and English in the '
             'same sentence — is harder than either language alone, and you will '
             'see more errors on the English technical terms. And the output has '
             'no punctuation conventions you can rely on, so the transcript reads '
             'as a wall unless you segment it.</p>'
             '<p>For research, support-ticket triage and lecture archives in these '
             'languages, running it locally is normally both cheaper and more '
             'accurate than anything a foreign provider would return.</p>'),
            ('Common mistakes',
             '<ul class="list-panel">'
             '<li><strong>Running everything on the largest model.</strong> Clean '
             'audio does not need it, and a mid-size model is faster.</li>'
             '<li><strong>Treating the raw transcript as final.</strong> You '
             'have to add the speaker labels and punctuation yourself.</li>'
             '<li><strong>Ignoring technical vocabulary.</strong> A short term '
             'list makes a large difference to accuracy.</li>'
             '<li><strong>Quoting verbatim without checking.</strong> Fine for a '
             'summary, not for a direct quote.</li>'
             '</ul>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> anyone with volume, confidential '
            'audio, a language that hosted services handle badly, or no reliable '
            'connectivity.</p>'
            '<p><strong>Who it does not suit:</strong> a single quick file where '
            'you want speaker labels already done and someone else handling the '
            'hardware.</p>'
        ),
        'faqs': [
            ('Is Hindi good in Whisper?',
             'Its multilingual support is its single biggest strength, and for '
             'Hinglish it is often the only realistic free option. Two caveats '
             'stay true: code-mixed audio (Hindi and English together) is harder '
             'than either language alone, and you have to add the punctuation '
             'yourself.'),
            ('Is free transcription better than a hosted service?',
             'It wins where volume, confidentiality or language coverage is the '
             'concern. For a single file you need quickly, with speaker labels '
             'already done, a hosted service stays easier.'),
            ('What will Whisper give me?',
             'Plain text. Speaker labels, reliable punctuation and paragraphs '
             'are yours to build. That is fine for search or a summary; if you '
             'need to quote someone verbatim, check it against the audio.'),
            ('Do my product names come through correctly?',
             'Often not — they come out as phonetic guesses. Give it a short '
             'list of the terms you care about and run the transcript again. '
             'For names, that is usually the single biggest improvement.'),
        ],
    },
}
