# -*- coding: utf-8 -*-
# ─── Group A — expanded long-form guide bodies ───────────────────────────────
# Six guides (Runway, HeyGen, CapCut, Leonardo AI, Bing Image Creator,
# Stable Diffusion) that previously shared a single ~190-word skeleton with
# only the tool name swapped. Each body below is written specifically for its
# tool: different section headings, different argument, different decision
# rules. Deliberately informational in intent so it does not compete with the
# transactional /tools/<slug> page.
#
# Every fact here is taken from the tool record in
# scripts/parts/02_tools_vi.py and scripts/parts/03_tools_img.py.
# No prices, credit figures or scores appear that are not in that data.

GUIDES = {
    'runway-guide': {
        'intro': (
            '<p>Runway is the odd one out in the AI video category. Kling and Veo '
            'are prompt boxes that hand you a finished clip. Runway is an '
            'editing application that happens to contain a very good '
            'generator. That distinction is the whole reason to choose it, and '
            'also the whole reason people feel disappointed by it.</p>'
            '<p>If the job is one nice five-second shot, a prompt box will get '
            'you there faster and for less. If the job is to generate several '
            'shots, replace something inside the frame, pull a subject out of '
            'its background and land the result in a sequence with a real '
            'export pipeline. Then the timeline is worth the learning curve. '
             'Runway targets the second job and quietly assumes you are '
             'doing it.</p>'
            '<p>This guide covers where Runway earns its place, what the free '
            'plan will not let you do, an order of operations that stops '
            'credits disappearing, and the two settings people ignore and then regret.</p>'
        ),
        'sections': [
            ('Runway is an editor with a generator attached',
             '<p>Every strength Runway has is about the project rather than the '
             'single render. AI background removal, scene editing, a cloud '
             'export pipeline and integration with team projects all assume '
             'you are assembling something. Content creation, video editing, social '
             'ads and scene compositing all follow from that, because they are jobs '
             'where a shot has to sit next to other shots.</p>'
             '<p>The weaknesses come from the same place. Because the product '
             'is a studio rather than a generator, it has a learning curve for '
              'new users, and some of the most useful tools are paid locked. '
              'The free plan limits credits, which means the very '
             'workflow it encourages — experiment, refine, try again — is the '
             'one that runs out of credits first.</p>'
             '<p>The honest test is simple. If you would be annoyed to lose your '
             'edit history, Runway is the right shape. If you want one render '
             'and do not care what happens to it afterwards, it is heavier than '
             'you need.</p>'),
            ('Where the free plan actually stops you',
             '<p>The free plan offers limited credits and essential tools. Paid '
             'subscriptions unlock premium credits and extended exports. The two '
             'constraints that hurt most are not the tool list. They are the export '
             'ceiling and the credit ceiling, and both bite at the same '
             'moment: the point where your idea stops being a sketch and starts '
             'being something you have to deliver.</p>'
             '<p>Plan around that rather than discovering it. Decide how many '
             'finished clips the project needs before generating anything, then '
             'check the credit balance before each render rather than finding '
             'out mid-render. When processing slows down, switching to a lower '
             'resolution is a legitimate move, not a failure.</p>'
              '<p>Two smaller facts worth knowing. You need a Runway account '
              'at all, so there is no anonymous trial to evaluate with. And the '
             'model is actively updated rather than static — quality, '
             'customization controls and credit refresh all change — so do not '
             'assume last month\'s output is what you will get next month.</p>'),
            ('An order of operations that stops the credit drain',
              '<ol class="list-panel"><li><strong>Pick the aspect ratio '
              'first.</strong> It is the one decision that costs nothing to get '
              'right, because changing it later means re-generating.</li>'
              '<li><strong>Preview before you export.</strong> A preview costs '
              'seconds; a bad export costs credits and your afternoon.</li>'
             '<li><strong>Refine on the timeline, not by re-prompting.</strong> '
             'Use the timeline for adjustments instead of generating a fresh '
             'take. Re-prompting is the expensive way to change one thing.</li>'
             '<li><strong>Mix generated and manual edits.</strong> Combining AI '
             'tools with manual edits is the workflow the product is actually '
             'shaped around, and it is the reason to use it here rather than '
             'in a prompt box.</li>'
             '<li><strong>Save presets for anything you will repeat.</strong> '
             'Once a look is right, presets mean you stop paying to rediscover '
             'it on every clip.</li></ol>'
              '<p>One rule sits above all of these: if you can make a change on '
              'the timeline, make it there.</p>'),
            ('The two settings people ignore and regret',
              '<p>Default asset settings and export format options are both easy '
              'to overlook, and they produce the same outcome — '
             'a render you cannot use. Defaults are a starting point chosen by '
             'Runway, not by your project. Export format is chosen at the very '
             'end of the pipeline, which is the worst possible moment to '
             'discover you picked the wrong one.</p>'
             '<p>So set export format before you start generating, not at the '
             'finish. If other people are working in the same project, treat '
              'those settings as shared configuration rather than personal '
              'preference, because team integration is a genuine strength here. And '
              'mismatched settings quietly undo it.</p>'
              '<p>And keep prompts tight. An overly broad prompt, in a tool where '
              'you can fix things afterwards on a timeline, simply means you pay '
              'twice for the same shot.</p>'),
            ('A decision table for Runway',
             '<table class="compare-table"><thead><tr><th>Job</th>'
              '<th>Runway fit</th><th>Reason</th></tr></thead>'
             '<tbody>'
             '<tr><td>Content creation</td><td>Strong</td><td>Scene editing and '
             'a cloud export pipeline are built for assembly</td></tr>'
             '<tr><td>Video editing</td><td>Strong</td><td>Timeline-based '
             'refinement is the core workflow</td></tr>'
             '<tr><td>Social ads</td><td>Strong</td><td>Aspect ratio control '
             'plus a choice of export formats</td></tr>'
             '<tr><td>Scene compositing</td><td>Strong</td><td>Background '
             'removal and scene editing feed straight into it</td></tr>'
              '<tr><td>One-off casual clips</td><td>Weak</td><td>A poor fit; the '
              'studio overhead is wasted</td></tr>'
              '<tr><td>Heavy VFX pipelines</td><td>Weak</td><td>A poor '
              'fit</td></tr>'
             '<tr><td>Offline production</td><td>Weak</td><td>Generation and '
             'export both run through the cloud</td></tr>'
              '<tr><td>High-frame-rate cinema work</td><td>Weak</td><td>A poor '
              'fit</td></tr>'
              '</tbody></table>'),
             ('When Runway is the wrong choice',
              '<p>Its blind spots are unusually clear: '
              'one-off casual clips, heavy VFX pipelines, offline production and '
             'high-frame-rate cinema work. Two of those have a cheaper answer '
             'elsewhere in the same category.</p>'
             '<p>If the job is a single short clip and nothing more, a '
             'prompt-based generator with a daily free allowance is the '
             'sensible path — you pay nothing for the parts of a studio you '
             'will never open.</p>'
             '<p>If the job is a person delivering a script to camera, a '
             'script-driven avatar tool is built for that exact shape and '
             'reaches a usable result sooner.</p>'
             '<p>And if the work is frame-accurate or grading-led, no AI video '
             'tool in this category is the right instrument, including this '
             'one.</p>'
             '<p>Runway is for the middle case: multi-shot creator work where '
             'assembly matters as much as generation.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> creators producing multi-shot '
            'videos who want generated footage to sit inside a real editing '
            'timeline and export pipeline. And who are willing to learn the '
            'interface before the deadline rather than during it.</p>'
            '<p><strong>Who it does not suit:</strong> anyone producing a single '
            'quick clip on a small budget, or anyone whose credit balance is '
            'too thin to afford experimentation.</p>'
        ),
        'faqs': [
            ('How much can I realistically get out of Runway\'s free plan?',
             'Enough to learn the interface and land a small number of usable '
             'clips, not enough to iterate freely. The free plan covers limited '
             'credits and essential tools, and some features stay paid locked, '
             'so the experiment-refine-try-again loop the product encourages is '
             'what runs out first. Check the current allowance on the official '
             'site before you plan a project around it.'),
            ('What should I do when a Runway render gets slow partway through?',
             'Check your credit balance before you render, and switch to a lower '
             'resolution if processing is slowing down. If the editor itself '
             'freezes, reloading the project is the documented next step. Treat '
             'a slow render as a signal to adjust rather than to keep waiting.'),
            ('Should I choose the aspect ratio before or after generating?',
              'Before, because changing it afterwards means generating again. Set '
              'the export format at the same time rather than trusting the default '
              'asset settings and ignoring the export options.'),
             ('Is Runway overkill for a single short clip?',
              'For a one-off casual clip, yes. You would be paying in learning '
              'time for editing and export features you never open. A '
              'prompt-based generator with a '
             'daily free allowance is the cheaper route when the deliverable is '
             'one shot with nothing to assemble afterwards.'),
        ],
    },

    'heygen-guide': {
        'intro': (
            '<p>HeyGen is the only tool in this category whose basic unit of '
            'work is not a frame. It is a script. You choose an avatar, choose '
            'a voice, paste words, and get a video of a person saying them. '
            'That makes it the fastest route to a finished explainer and the '
            'least suited to anything that needs a performance.</p>'
            '<p>That is the whole trade, stated plainly. You get consistency, '
            'speed, a script-based workflow and support for over 175 languages. '
            'In exchange you give up cinematic control and you inherit the '
            'uncanny valley, where a face that reads as almost-right is more '
            'distracting than an obviously stylised one.</p>'
            '<p>This guide covers how to write for the medium, what the free '
            'tier actually gives you, where avatars break down, and when a '
            'different tool is the right call.</p>'
        ),
        'sections': [
            ('Write for the ear, not the page',
             '<p>Long verbatim scripts are the most common failure here, and the '
             'fix is mechanical: cut the script down. The guidance is short, '
             'clear scripts, and the troubleshooting note says the same thing '
             'from the other direction — reduce script length if the render fails.</p>'
             '<p>The reason is structural. A generated presenter is reading, not '
             'acting. Reading holds attention for a few sentences and then '
             'flattens, because there is no real breath, no change of emphasis, '
             'no reaction to the sentence that just finished. A dense '
             'two-paragraph script almost always needs to become several short '
             'segments cut together rather than one continuous take.</p>'
             '<p>Split long content at sentence boundaries, not at arbitrary '
             'character limits. That keeps the voice consistent across segments '
             'and keeps subtitle timing clean, which matters for the reason in '
             'the next section.</p>'),
            ('The watermark is the small problem',
              '<p>A free tier gives you sample avatars and basic exports. The '
              'friction people actually hit is that free exports '
             'are often watermarked and that customization on the free tier is '
              'limited. Both are real, and both are costs rather than blockers '
              '— you can crop a watermark or cover it in an edit.</p>'
             '<p>The bigger decision is the paid one. Paid subscriptions unlock '
             'premium presenters and commercial use rights, and voice cloning '
             'may itself require a paid plan. So the moment to think about '
             'paying is not when you run out of sample avatars — it is when you '
             'need to publish commercially, or when the voice has to be a '
             'specific person\'s.</p>'
             '<p>Settle that before you write the script, because a voice you '
             'cannot license means the script gets rewritten, not just '
             're-rendered.</p>'),
            ('Where the avatar breaks, and what subtitles do about it',
              '<p>Lip-sync that is slightly wrong is worse than lip-sync that is '
              'absent, so do not expect exact lip-sync in every language. The '
              'language coverage is broad — over 175 — but '
             'that breadth is a translation result, not a performance result. A '
             'sentence that lands well in one language can land flat in another, '
             'because the delivery was never re-authored for it.</p>'
             '<p>The fix is also the accessibility win. Review subtitles for '
             'accuracy before publishing. Accurate subtitles give the viewer '
             'permission to stop watching the mouth and start listening, which '
             'is exactly the behaviour you want when the mouth is not quite '
             'believable. Treat subtitles as quality control, not as an '
             'accessibility afterthought you add at the end.</p>'
              '<p>Related: preview the audio before rendering a full video. '
              'Swapping to a different voice if the audio sounds off is far '
              'cheaper than re-rendering the finished piece.</p>'),
            ('Tone is a setting, not an accident',
             '<p>Choosing overly dramatic avatar voices is a common mistake, and '
             'it comes from picking a voice to be impressive rather than to be '
              'understood. Training videos, explainer '
              'content, product demos and remote presentations are none of them '
              'performances. And the default should be the register of a good '
             'colleague explaining something once.</p>'
             '<ul class="list-panel"><li><strong>Pick a stable avatar style '
             'and reuse it.</strong> A consistent presenter across a series '
             'means viewers recognise the format instead of re-orienting on '
             'every video.</li>'
             '<li><strong>Adjust audio tone to match the message.</strong> If '
             'the content is a compliance notice, a warm and punchy delivery '
             'undermines it even when the words are right.</li>'
             '<li><strong>Keep the same avatar and voice across a course or a '
             'documentation set.</strong> In this category, consistency is most '
             'of the perceived quality.</li></ul>'),
            ('HeyGen or a different tool',
             '<table class="compare-table"><thead><tr><th>Factor</th>'
             '<th>Works in HeyGen\'s favour</th><th>Works against</th></tr>'
             '</thead><tbody>'
              '<tr><td>Presenter-led video</td><td>A primary '
              'strength</td><td>—</td></tr>'
             '<tr><td>Workflow</td><td>Script-based, so repeatable and '
             'reviewable</td><td>Built for reading, not for improvisation</td></tr>'
             '<tr><td>Language reach</td><td>Over 175 languages supported</td>'
              '<td>Do not expect exact lip-sync in all of them</td></tr>'
             '<tr><td>Corporate content</td><td>Strong fit for training and '
             'explainer work</td><td>Commercial use rights and voice cloning sit '
             'on paid plans</td></tr>'
             '<tr><td>Visual ambition</td><td>—</td><td>Not ideal for '
             'cinematic scenes</td></tr>'
             '<tr><td>Free output</td><td>3 videos a month, 1 minute each, 720p, '
             'watermarked</td><td>Watermark removal and 1080p both sit on paid '
             'plans</td></tr>'
              '<tr><td>Motion and animation</td><td>—</td><td>Complex animation '
              'needs are a poor fit</td></tr>'
              '</tbody></table>'),
             ('When HeyGen is the wrong tool',
              '<p>Its limits are explicit: high-end film content, complex '
              'animation, offline video editing and music video production. '
             'Those are genuine limits rather than polish gaps, and no amount of '
             'prompt discipline will change them.</p>'
             '<p>More usefully, two adjacent jobs are handled better elsewhere.</p>'
             '<p>If the deliverable is a short piece of motion — a product '
             'reveal, a clip with atmosphere and camera movement — a generative '
             'video tool will give you something HeyGen structurally cannot.</p>'
             '<p>This is because HeyGen is engineered to deliver speech rather '
             'than to direct a shot. And if the deliverable is a captioned '
             'social clip assembled from footage you already have, a general '
             'editor is the right instrument and an avatar is an unnecessary '
             'detour.</p>'
             '<p>The rule is short. If the words are the point, use HeyGen. If '
             'the picture is the point, do not.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> teams producing recurring '
            'training, explainer and product-demo video across several '
            'languages, who value consistency and script-driven repeatability '
            'over visual ambition.</p>'
            '<p><strong>Who it does not suit:</strong> anyone who needs a '
            'performance, a cinematic scene, or precise control over what appears '
            'in frame.</p>'
        ),
        'faqs': [
            ('Why does my HeyGen render keep failing?',
              'Cut the script length first. Long verbatim scripts are a common '
              'mistake, and reducing script length is the documented fix when a '
             'render fails. If it will not get past loading, try a different '
             'browser for the avatar preview or refresh the page before exporting.'),
            ('Can I use HeyGen output commercially without paying?',
             'Not safely. Commercial use rights and premium presenters sit behind '
             'a paid subscription, so treat free-tier output as something to '
             'evaluate rather than publish. Settle that before writing the '
             'script, because a licensing problem means rewriting the content, '
             'not simply re-rendering it.'),
            ('Should I keep the same avatar and voice across a whole series?',
              'Yes, reuse them. Pick a stable avatar style and adjust audio '
              'tone to match the message. And holding the '
              'presenter steady across training or documentation sets is most of '
             'what makes a series feel deliberate.'),
            ('When should I use a generative video tool instead of an avatar?',
              'When the picture is the point rather than the words. Cinematic '
              'scenes and high-end film content are what it does badly, and the '
              'tool is engineered to deliver speech rather than to direct a shot. '
             'For an atmospheric clip or a product reveal, a generative video '
             'tool gives you something this shape of software cannot.'),
        ],
    },

    'capcut-guide': {
        'intro': (
            '<p>CapCut is the only tool in this video category that does not '
            'generate anything. Every other option here manufactures footage. '
            'CapCut takes footage you already have — shot on a phone, exported '
            'from an AI video tool, captured on a webcam — and decides what '
            'survives, what gets cut, and what the viewer sees first.</p>'
            '<p>That is why it gets left out of AI tool lists, and why it should '
            'not be. AI generation is now abundant and cheap; the assembly step '
            'is where projects actually fail, and it is the step nobody budgets '
            'credits or time for.</p>'
            '<p>This guide covers where CapCut genuinely has no ceiling, the one '
            'ceiling that is real, an editing order that avoids the standard '
            'round of rework. And the point at which you should stop and open '
            'something else.</p>'
        ),
        'sections': [
            ('The free ceiling is real, and it is not where people look',
             '<p>The editor itself costs nothing, but every free export carries a '
             'watermark and the AI features sit behind a subscription. Watermark-free '
             '1080p starts around $10 a month, and the Pro tier near $20 adds 4K. '
              'For social shorts, TikTok videos, '
              'quick edits and storytelling clips, that combination is genuinely '
              'hard to beat.</p>'
             '<p>The real constraint is platform, not price. There are no '
             'advanced studio controls, some desktop features need an app '
             'install, and the mobile version can be limited. So the tool is '
             'free but not frictionless: desktop is the full path, mobile is a subset.</p>'
             '<p>Treat mobile as a capture and quick-cut environment rather than '
             'the main workstation, and decide which one you are using before '
             'you import. Starting a project on a phone and finishing it on '
             'desktop is a worse experience than picking one and staying there.</p>'),
            ('Your source files set the ceiling',
              '<p>Low-quality source files and a forgotten output resolution are '
              'the same error: treating the editor as capable of restoring what '
              'the capture never recorded. Effects, filters and templates operate '
              'on the footage you hand them. Compression artefacts, an underexposed '
             'phone clip, audio clipped at zero — none of that comes out in the '
             'timeline, and no template will hide it convincingly.</p>'
             '<ul class="list-panel"><li><strong>Check resolution and frame '
             'rate before importing.</strong> If the source is weak, re-shoot or '
             're-export rather than editing around it.</li>'
             '<li><strong>Set the output resolution deliberately,</strong> and '
             'match it to where the video will actually be posted.</li>'
              '<li><strong>Listen to the whole clip once, early.</strong> '
              'Neglecting audio balance is an easy mistake to make, and viewers '
              'forgive a mediocre image far more readily than bad sound.</li></ul>'
             '<p>None of this is glamorous, and all of it decides whether the '
             'finished video looks intentional or assembled. The uncomfortable '
             'truth is that a template will happily make weak footage look '
             'deliberate for about four seconds, and then the source tells the '
             'truth anyway.</p>'
             '<p>The practical habit is to judge the import before you judge the '
             'edit. Watch one clip end to end at full size, with the sound on, '
             'before you build anything around it. Ten seconds of checking here '
             'saves an hour of trimming later.</p>'),
            ('A trim-first editing order',
              '<p>Adding too many effects at once is the classic mistake here, and '
              'it happens for a structural reason: effects are fun and trimming is '
             'not. Work in this order instead.</p>'
             '<ol class="list-panel"><li><strong>Trim before anything '
             'else.</strong> Trim clips before adding effects. Decide the length '
             'of every shot while nothing is layered over it.</li>'
              '<li><strong>Add auto captions next.</strong> They are there for '
              'accessibility, and they have a second benefit — '
              'they force you to listen to the entire clip, which is when audio '
             'problems surface.</li>'
             '<li><strong>Choose a matching template for style</strong>, and '
             'only once the structure is fixed, so the template follows your '
             'edit instead of dictating it.</li>'
             '<li><strong>Add effects last, and sparingly.</strong> One effect '
             'per clip, added after you know the clip earns its place.</li>'
             '<li><strong>Save project versions often.</strong> Versions are '
             'cheap. Rebuilding a structure under a template that no longer '
             'fits is not.</li></ol>'),
            ('Free, fast, and the exact point where it stops',
             '<table class="compare-table"><thead><tr><th>Dimension</th>'
             '<th>Where CapCut is strong</th><th>Where it stops</th></tr></thead>'
             '<tbody>'
             '<tr><td>Cost</td><td>Free editor with most tools available; no '
             'watermark on desktop exports</td><td>Advanced storage and premium '
             'assets are optional paid extras</td></tr>'
             '<tr><td>Platform</td><td>Mobile and desktop access</td>'
             '<td>Some desktop features need an app install; mobile versions can '
             'be limited</td></tr>'
             '<tr><td>Editing depth</td><td>AI video effects, auto captions, '
             'strong social templates</td><td>No advanced studio controls, and '
             'advanced effects require learning</td></tr>'
             '<tr><td>Output</td><td>Export-ready for social formats, fresh '
             'template collections</td><td>Not built for large batch work</td></tr>'
             '<tr><td>Reliability</td><td>Faster project rendering on current '
             'desktop builds</td><td>Restart or clear the cache if an export '
             'hangs; keep desktop app updated</td></tr>'
             '</tbody></table>'),
            ('When to close CapCut and open something else',
              '<p>What it cannot do is unambiguous: professional film editing, '
              'complex multi-camera shoots, offline studio workflows and '
             'feature-length films. Multi-camera deserves specific mention — '
             'synchronising several angles with correct audio is a specialist '
             'operation, and a creator tool is not the place to learn it.</p>'
             '<p>Two practical hand-offs. If you need generated footage, '
             'generate it in a text-to-video tool first and bring the clip here '
             'for assembly. CapCut is a reasonable landing point for that, and '
             'pretending it generates its own video only adds friction. If the '
             'deliverable is a talking-head explainer, a script-driven avatar '
             'tool will produce the presenter footage directly, and you can '
             'still finish and caption it in CapCut.</p>'
             '<p>CapCut is the right answer when the footage exists and the '
             'question is how to present it. It is the wrong answer when the '
             'question is how to create it. And the most common misjudgement '
             'is reaching for a creator editor to solve a sourcing problem that '
             'a generator or a camera would have solved properly.</p>'
             '<p>One last practical note on reliability. If an export hangs, '
             'restarting the app and clearing the cache is the documented fix, '
             'and keeping the desktop app updated resolves most recurring '
             'rendering complaints. Use smaller project sizes when a project '
             'starts to crawl, because a long timeline is the usual cause.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> creators turning existing footage '
            'into captioned, social-ready clips without paying for the editor '
            'or watermarking their output.</p>'
            '<p><strong>Who it does not suit:</strong> anyone needing '
            'studio-grade control, multi-camera sync, or a long-form edit with '
            'a dependable offline pipeline.</p>'
        ),
        'faqs': [
            ('Why does CapCut feel limited on mobile compared to desktop?',
             'That is expected rather than a fault. Mobile versions can be '
             'limited, and some desktop features need an app install, so the '
             'desktop build is the full path and the phone version is a subset. '
             'Treat mobile as a capture and quick-cut environment rather than the '
             'main workstation, and decide which one you are using before you import.'),
            ('My CapCut export is hanging \u2014 what should I try?',
             'Restart the app, and clear the cache if the editor is frozen rather '
             'than merely slow. Updating the desktop app resolves most recurring '
             'rendering complaints. If a project is crawling instead of hanging, '
             'work with a smaller project size until it clears.'),
            ('Should I pick a template before or after trimming my clips?',
              'After. Trim your clips before adding effects, because applying a '
              'template too early is how you end up building a '
             'structure around a style it does not need. Choose the template once '
             'the edit is fixed, then add effects one at a time rather than all at once.'),
            ('Can CapCut handle a multi-camera interview?',
              'No. Complex multi-camera shoots and professional film editing are '
              'both beyond it, and there are no advanced studio controls '
             'underneath to fall back on. Synchronising several angles with '
             'correct audio is specialist work, and a creator editor is not the '
             'place to learn it.'),
        ],
    },

    'leonardo-ai-guide': {
        'intro': (
            '<p>Leonardo AI is the most capable free image studio in this '
            'category, and the capability is the problem. 150 daily tokens '
            'sounds generous until you notice that switching to a premium model '
            'and iterating on a single concept can each consume a large slice of '
            'it. The tool is not stingy. It is simply more powerful than the '
            'allowance was sized for.</p>'
            '<p>There is a second limit that costs nothing to state and changes '
            'who can use the free tier at all: on the free plan every image is '
            'public and there is no private mode. Client work and anything '
            'unreleased have to wait for a paid plan.</p>'
            '<p>The second real cost is cognitive. Multiple image models, AI '
            'Canvas, upscaling and variation tools, style presets and reference '
            'images all sit in one interface with no default path through it. A '
            'user who has not decided what they are doing will spend the day\'s '
            'tokens exploring the interface instead of exploring the idea.</p>'
            '<p>This guide covers how to spend the daily allowance well, why the '
            'model choice matters more than the prompt, what the Canvas is '
            'actually for, and the single mistake that wastes the most tokens.</p>'
        ),
        'sections': [
            ('150 tokens is a budget, not a free lunch',
             '<p>You get 150 tokens a day for standard generation, and paid plans '
             'add more of them. The balance refreshes daily, so unused '
             'tokens do not accumulate — which turns "I will use them later" into '
             'a guaranteed waste.</p>'
             '<p>But the limit people miss is not the token count. On the free '
             'plan every image you generate is public, and there is no private '
             'mode at all. If you are working on a client brief, an unreleased '
             'product, or anything under an NDA, the free tier is the wrong '
             'tier — not because it runs out, but because anyone can see it. '
             'Private generations start on the paid plans.</p>'
             '<p>So set a daily target before you start. Two or three finished '
             'images with real iteration is a good day on the free allowance. '
             'Twenty near-identical attempts at the same concept is not, and the '
             'token count being limited is the signal to stop and re-plan rather '
             'than to keep rolling.</p>'
             '<p>Two habits that follow directly from the same fact. Check the '
             'token balance before you create, which prevents the specific '
             'frustration of watching a render die at the last moment. And treat '
             'premium models as a decision, not a default. They may cost more, '
             'so the expensive model should be chosen deliberately for the one '
             'image that needs it, not left switched on for the whole '
             'session.</p>'),
            ('Choose the model before you write a single word',
             '<p>The most useful rule here is also the least intuitive: if the '
             'style is wrong, change the model — do not add more adjectives. '
             'Adding "cinematic, dramatic, epic, beautiful" to a prompt aimed at '
             'the wrong model produces a generic result every single time, and '
             'the troubleshooting guidance points straight at this. Try a different '
             'model if the style feels wrong.</p>'
             '<p>The reason is that the model is doing most of the stylistic '
             'work. Composition, medium and era are properties of the model '
             'before they are properties of your words.</p>'
              '<p>Concretely, and this is the workflow: compare models '
              'deliberately and early, on one simple '
              'concept, at standard settings where it is cheap. Pick one model. '
             'Then write the real prompt for that model only. Comparing models '
             'is nearly free; refining a prompt for the wrong one is the '
             'expensive mistake, and it is the one most people make twice.</p>'),
            ('Reference images beat adjectives',
              '<p>Using reference images for better results is the single '
              'highest-leverage move available, and it works for a '
              'simple reason: a reference constrains the model in ways text does '
             'not. Composition, palette, medium and era are all far easier to '
             'show than to describe.</p>'
             '<p>So start with a concise prompt and let the image carry the '
             'detail. The mistake of giving too much text in one prompt is a '
             'direct consequence of trying to describe through language what an '
             'image could have specified outright. A long prompt reads as a set '
             'of partially contradictory instructions rather than as a richer '
             'description.</p>'
             '<p>And do not skip negative prompts. They are not optional polish '
             'at the end — they are the difference between a clean result and '
             'one carrying artefacts you can see but never asked for. Build the '
             'negative list at the same time as the positive one, not as an '
             'afterthought once something looks slightly off.</p>'),
            ('AI Canvas is where the tool earns its keep',
             '<p>Generation gets you a candidate. The Canvas, the upscaling and '
              'the variation tools get you an asset. Concept art, '
              'product visuals, social media graphics and marketing '
              'images all need a deliverable at a usable size and aspect ratio, '
             'not a raw generation you liked.</p>'
             '<ul class="list-panel"><li>Use the Canvas editor for final tweaks, '
             'as the guidance suggests, rather than regenerating from scratch '
             'and spending tokens to reproduce a result you nearly had.</li>'
             '<li>Upscale the image you chose instead of trying to win '
             'everything in a single expensive render. It is the cheaper route '
             'to a usable file, and it protects the daily balance.</li>'
             '<li>Use variations to explore the neighbourhood of a result you '
             'nearly like, rather than writing a new prompt from nothing and '
             'losing the thing that was already working.</li></ul>'
              '<p>One thing to settle early: the commercial license is a real '
              'advantage for marketing work. Confirm '
             'it against your specific intended use before a campaign ships, '
             'particularly if anyone is tempted to treat these as a replacement '
             'for raw photography.</p>'),
            ('Leonardo or a different image tool',
             '<table class="compare-table"><thead><tr><th>Situation</th>'
              '<th>Leonardo AI</th><th>Reason</th></tr></thead><tbody>'
              '<tr><td>Concept art</td><td>Good fit</td><td>A core use; '
              'multiple models suit exploration</td></tr>'
              '<tr><td>Product and marketing visuals</td><td>Good fit</td>'
              '<td>A core use, with a strong commercial license</td></tr>'
              '<tr><td>Social media graphics</td><td>Good fit</td><td>A core '
              'use; Canvas handles final sizing and tweaks</td></tr>'
              '<tr><td>Large batch rendering</td><td>Weak fit</td><td>A poor fit '
              'without a paid plan</td></tr>'
              '<tr><td>Raw photography replacement</td><td>Weak fit</td><td>A '
              'poor fit</td></tr>'
              '<tr><td>Niche illustration styles without tuning</td><td>Weak fit'
              '</td><td>A poor fit</td></tr>'
              '<tr><td>Offline work</td><td>Weak fit</td><td>A poor '
              'fit</td></tr>'
             '<tr><td>Unlimited experimentation</td><td>Wrong tool</td><td>Token '
             'count is limited; an open-model web app has no ceiling</td></tr>'
             '<tr><td>One fast image, no interface to learn</td><td>Wrong tool'
             '</td><td>The interface has many options; a single-screen web '
             'creator is faster for one image</td></tr>'
             '</tbody></table>'),
            ('The mistake that costs the most tokens',
              '<p>Newcomers lose most of their daily allowance in one predictable '
              'way: they write one enormous prompt in a hurry, skip the negative '
              'prompt, render repeatedly, and never question the model.</p>'
             '<p>The fix is three moves in order. Concise prompt. Negative '
             'prompt. And if two attempts on the same model still feel wrong, '
             'stop generating and switch models — because at that point the model '
             'is the problem, and more words will not fix it. That last step is '
             'the one that saves the day, and the one almost nobody takes.</p>'
             '<p>One more worth naming: expecting photo realism from a fantasy '
             'scene. That mismatch reads as a broken tool when it is actually a '
             'prompt asking for two incompatible things in one sentence. Pick '
             'the target — illustration or photograph — and write for it.</p>'
             '<p>Advanced effects do require learning, and assets can be slow to '
             'render. Neither is a reason to leave — but if a render is taking a '
             'while, reduce prompt complexity rather than re-rolling, so the '
             'tokens you already spent are not simply discarded.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> designers and illustrators '
            'producing a handful of considered images a day, who want model '
            'choice, a Canvas for finishing, and a clear commercial license.</p>'
            '<p><strong>Who it does not suit:</strong> anyone needing hundreds '
            'of images, unlimited iteration, or a single quick picture with no '
            'interface to learn first.</p>'
        ),
        'faqs': [
            ('How do I stop my daily tokens vanishing on re-rolls?',
             'Check the token balance before you create, and treat a repeated '
             'render as a reason to change approach rather than roll again. The '
             'troubleshooting guidance points at reducing prompt complexity or '
             'trying a different model once a result keeps feeling wrong. Set a '
             'small daily target for finished images before you start, since the '
             'balance does not recover as the day goes on.'),
            ('Why does a long, detailed prompt still give me a generic image?',
              'Because length is not the same as control. Cramming too much text '
              'into one prompt backfires, because a long prompt reads as a set of '
              'partly contradictory instructions rather than a richer description. '
             'Start concise, let a reference image carry the detail, and if the '
             'style still feels wrong, change the model instead of adding more adjectives.'),
            ('Should I finish a chosen image in the Canvas or generate it again?',
             'Use the Canvas. The Canvas editor, upscaling and variation tools '
             'are there to turn a promising generation into a deliverable, and '
             'the guidance is to make final tweaks there rather than regenerating '
             'from scratch. Upscaling the image you already chose is also the '
             'cheaper route to a usable file, and it protects the daily balance.'),
            ('Can Leonardo AI stand in for real product photography?',
              'Not as a raw replacement, which it is not built for. It is a '
              'strong fit for product visuals and marketing images, and its '
              'commercial license is a genuine advantage for that work. Confirm '
             'the license against your specific intended use before a campaign ships.'),
        ],
    },

    'bing-image-creator-guide': {
        'intro': (
            '<p>Bing Image Creator is the least powerful tool in this set in '
            'the sense that matters least, and the most useful in the sense '
            'that matters most. It sits on Microsoft infrastructure, it runs on '
            'OpenAI\'s DALL-E 3, it needs no install and no learning curve. And '
            'fifteen free image generations a day is enough to solve a real '
            'problem for most people who open it.</p>'
            '<p>What it lacks is depth rather than quality. There is no advanced '
            'canvas editor, no model choice, no negative prompt, and no '
            'reliable consistency across a set of related images. Those are not '
            'faults — they are the shape of a tool built to hand you a good '
            'image quickly instead of handing you control.</p>'
            '<p>This guide covers how the daily boost limit actually behaves, '
            'why the built-in prompt assistant matters more than it looks, and '
            'the point at which you should stop using it.</p>'
        ),
        'sections': [
            ('Fifteen boosts, and what happens after them',
             '<p>Standard-speed generations are unlimited, and the fast lane runs on '
             'boosts — which are weekly, not daily. You get 15 of them per week. '
             'After those run out, generation is slower but still free — which is '
             'the detail most people miss, and the reason this tool gets dismissed '
             'as a throwaway when it is not.</p>'
             '<p>The practical reading: boosts are a speed allowance, not a '
             'wall. If your work is one image a day you will never notice the '
             'limit. If your work is twenty images you are not blocked, but you '
             'are no longer iterating at speed. And at that volume it is the wrong '
             'tool regardless, because the list of jobs this one is not '
             'for includes large batch production.</p>'
              '<p>Microsoft account perks may expand limits, and you need a Microsoft '
              'sign-in either way, so there is no anonymous path in. '
             'If you hit the ceiling and genuinely need more today, the honest '
             'options are a different Microsoft account or accepting the slower '
             'queue — not expecting the tool to open up.</p>'),
            ('The prompt assistant is the feature',
              '<p>Prompt help is built in as a chat assistant, and skipping it is '
              'the wrong call. That is unusual. Most image '
             'tools treat prompt help as an afterthought, but DALL-E 3 is '
             'unusually obedient to a well-structured instruction. So a short '
             'conversation that produces a better prompt pays for itself '
             'immediately.</p>'
             '<p>Use it as a briefing step, not a crutch. Describe the image in '
             'plain language, let the assistant produce a structured version, '
             'then edit that version with the things only you know. The actual '
             'product, the brand constraint, the specific number of items in '
             'frame, the thing that must not appear.</p>'
             '<p>Be specific about style and mood, and once you have a '
             'direction, use variations to refine the concept rather than '
              'rewriting the prompt from scratch. Both matter more here than on a '
              'tool with deeper controls — because '
             'here your only real levers are words and a refresh button.</p>'),
            ('Where DALL-E 3 reliably falls short',
             '<p>Three weaknesses show up consistently enough to plan around.</p>'
             '<ul class="list-panel"><li><strong>Exact brand-specific icons and '
              'logos.</strong> Do not expect exact brand-specific icons from it. '
              'A general-purpose model will produce something '
             'logo-adjacent and wrong, and it will do so confidently.</li>'
             '<li><strong>Consistency across a set.</strong> Style can be '
             'inconsistent between generations, so five images for one campaign '
             'will not read as a family. There is no seed, no reference image '
             'and no character lock to hold them together.</li>'
              '<li><strong>Multi-image composites.</strong> Complex multi-image '
              'composites are a poor fit.</li></ul>'
              '<p>Aspect ratio is the quieter version of the same problem. '
              'Leaving the aspect ratio settings alone is an easy mistake to make, '
              'because a '
             'social post generated in the wrong shape has to be cropped '
             'afterwards — and cropping throws away the composition the model '
             'chose for you.</p>'),
            ('A workflow that fits the tool instead of fighting it',
             '<ol class="list-panel"><li><strong>Sign in and stop looking for '
             'settings.</strong> There is nothing to install and nothing to '
             'configure; do not spend the first ten minutes hunting for '
             'controls this tool does not have.</li>'
             '<li><strong>Set the aspect ratio first,</strong> before you type '
             'anything, because it shapes the composition rather than trimming '
             'it afterwards.</li>'
             '<li><strong>Brief the assistant, then correct it.</strong> Use the '
             'chat help to structure the request, then add the specifics only '
             'you know.</li>'
             '<li><strong>Generate a few, keep one.</strong> Try variations to '
             'refine the concept rather than rewriting the prompt from nothing '
             'each time.</li>'
             '<li><strong>Download at the highest available resolution and '
             'stop.</strong> With no canvas to refine in, do not plan an '
             'iteration loop this tool cannot support.</li></ol>'),
            ('The three free image routes, compared',
             '<table class="compare-table"><thead><tr><th>Dimension</th>'
             '<th>Bing Image Creator</th><th>Consequence for you</th></tr></thead>'
             '<tbody>'
             '<tr><td>Setup</td><td>Browser only, Microsoft sign-in</td>'
             '<td>Fastest path from idea to image; nothing to install</td></tr>'
             '<tr><td>Free allowance</td><td>15 weekly boosts, then slower but '
             'still free</td><td>Fine for one image a day, poor for batches</td></tr>'
             '<tr><td>Model control</td><td>None — DALL-E 3 does what it '
             'does</td><td>A style problem cannot be fixed by changing '
             'settings</td></tr>'
             '<tr><td>Editing after generation</td><td>No advanced canvas '
             'editor</td><td>Any retouching happens in a different tool</td></tr>'
             '<tr><td>Prompt help</td><td>Chat-backed assistance built in</td>'
             '<td>The cheapest route to a well-structured prompt of any tool in '
             'this category</td></tr>'
             '<tr><td>Output</td><td>Download at the highest available '
             'resolution</td><td>Good for blog and social; not a design source '
             'file</td></tr>'
             '<tr><td>Reliability of style</td><td>Can be inconsistent between '
             'generations</td><td>Do not plan a multi-image campaign here</td></tr>'
             '</tbody></table>'),
            ('When to stop using it',
              '<p>Four jobs sit outside its range, and they make the decision rule '
              'easy to state: professional design '
              'pipelines, complex multi-image composites, offline creation and '
             'large batch production. All four share a single cause — you need '
             'control or volume, and this tool trades both away for '
             'simplicity.</p>'
             '<p>Two specific hand-offs. If you need a campaign of ten related '
             'images, move to a tool with a Canvas and reference images, because '
             'consistency across a set is the actual requirement and this one '
             'cannot deliver it. If you need a brand asset where the logo must '
             'be exact, do not generate it at all — generate the background and '
             'place the real logo on top in a design tool.</p>'
             '<p>For everything else — a blog header, an ad mockup, a mood '
             'board, a marketing idea you need to see before you can brief '
             'anyone — this remains the best value of any tool in the category. '
             'Because the cost of using it is fifteen minutes and the cost of '
             'not having the image is a week.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> anyone who needs a decent, '
            'original image today with nothing more than a Microsoft account and '
            'a browser tab.</p>'
            '<p><strong>Who it does not suit:</strong> anyone who needs a '
            'consistent set of images, an exact brand asset, or batch '
            'production.</p>'
        ),
        'faqs': [
            ('What happens after I have used my daily boosts?',
             'Generation gets slower, but it stays free. Boosts are a speed '
             'allowance rather than a wall, so you are not blocked — you are just '
             'no longer iterating quickly. Microsoft account perks may expand the '
             'allowance, so check the official page for the current terms rather '
             'than assuming the tool will open up.'),
            ('Why can\'t Bing Image Creator get my brand logo right?',
              'Because a general-purpose model will produce something '
              'logo-adjacent and confidently wrong, and expecting an exact '
              'brand-specific icon is the wrong assumption to make. Generate the '
              'background you need and place '
             'the real logo on top in a design tool instead.'),
            ('How much should I rely on the built-in prompt assistant?',
              'More than feels necessary \u2014 skipping it is the wrong call. '
             'Describe the image in plain language, let the assistant structure '
             'it, then edit in the specifics only you know, such as the actual '
             'product or what must not appear. Be explicit about style and mood, '
             'because your only real levers here are words and a refresh button.'),
            ('Can I generate a consistent set of images for one campaign?',
             'Not reliably. Style can be inconsistent between generations, and '
             'there is no seed or reference image to hold a set together. '
              'Professional design pipelines and large batch production are both '
              'beyond what it can do. So move to a tool with a canvas and reference '
             'images when consistency across a family of shots is the '
             'requirement.'),
        ],
    },

    'stable-diffusion-guide': {
        'intro': (
            '<p>Stable Diffusion has no free tier because it has no company. It '
            'is an open image model, and what you are actually using is one of '
            'many community web apps running it on somebody else\'s hardware. '
            'That is why generation is unlimited and free — and also why the '
            'same prompt gives different results in different places.</p>'
            '<p>So the real trade is not free against paid. It is control and '
            'volume, bought with setup effort and inconsistency. You get '
            'negative prompts, seed values, quality and CFG settings and no '
            'ceiling on how many attempts you may make. You give up a '
            'guaranteed interface, a guaranteed model, and any assumption that '
            'yesterday\'s image reproduces today.</p>'
            '<p>This guide covers what unlimited actually means, why the host '
            'matters as much as the model, a working order for the controls, '
            'and the licensing reason this is not a drop-in for brand work.</p>'
        ),
        'sections': [
            ('Unlimited is real, and it is not the same as free quality',
             '<p>Unlimited generation on free community web apps is the '
             'headline, and it is accurate. There is also no mandatory account '
             'sign-in, which removes the first thirty seconds of friction '
             'entirely — you can be generating before a signup form would have loaded.</p>'
             '<p>But the ceiling moved rather than disappeared. Because quality '
             'depends on the interface, the number that actually matters is not '
             '"how many images" but "how many images before I find a host and '
             'settings that hold still". That is a real, if modest, cost in '
             'time, and it is why experienced users pick a host early and stay '
             'rather than switching weekly.</p>'
             '<p>One more thing to weigh: advanced models and faster queues may '
             'require paid access. So a busy free host is not automatically a '
             'capable one. Judge the host before you judge the model, and check '
             'whether the server is busy before you blame your prompt for a slow result.</p>'),
            ('There is no official app, so the host is part of the prompt',
              '<p>There being no official standard web app is a real con, '
              'and it is the one with the longest practical shadow. Different '
             'hosts run different models at different default settings, which '
             'is why results are not always consistent across hosts. And why a '
             'prompt that produced something beautiful on one site will not '
             'reproduce it on another.</p>'
             '<ul class="list-panel"><li><strong>Pin your host.</strong> Finish '
             'a project on one interface. Cross-host comparison is useful for '
             'learning and useless for delivery.</li>'
             '<li><strong>Record your settings, not just your prompt.</strong> '
             'Model, seed, size, steps, CFG. The prompt is the smallest part of '
             'the recipe.</li>'
              '<li><strong>Do not build a deadline around a free host.</strong> '
              'A high-speed production pipeline is a poor fit here, and that is '
              'about queue reliability far more than image '
             'quality.</li>'
             '<li><strong>Expect the interface to change.</strong> New UI '
             'enhancements, faster model load times and improved quality presets '
              'are all live, so you may need to re-enter a recipe written last '
              'month. '
             'Note your numbers while they are on screen.</li></ul>'),
            ('Seed first, prompt second',
             '<p>The most common mistake is trying too many changes at once. '
             'Rewrite the prompt, change the seed and raise the steps in a '
             'single pass, and if the result is worse you have learned nothing '
             'about which change caused it.</p>'
             '<ol class="list-panel"><li><strong>Start with a simple '
              'concept.</strong> One subject, one style. Vague prompts are the '
              'other common mistake, and complexity introduced early is exactly '
             'what makes a result impossible to attribute.</li>'
             '<li><strong>Fix the seed, then change one thing.</strong> '
             'Experiment with seed values to explore composition while holding '
             'the prompt constant, so you can see the seed\'s effect on its own.</li>'
             '<li><strong>Add one prompt element per attempt.</strong> Lighting, '
             'then medium, then palette. Three attempts, three known '
             'variables.</li>'
             '<li><strong>Only then widen.</strong> Once you know which variable '
             'did the work, add the next one and repeat.</li></ol>'
             '<p>This is slower for about ten minutes and dramatically faster '
             'for the rest of the project.</p>'),
            ('Negative prompts and CFG: the two controls worth learning',
             '<p>Negative prompt support is a real differentiator against tools '
             'that give you only a text box. And community presets for style are the '
             'fastest route to a good result without understanding the '
             'settings underneath.</p>'
             '<p>Two controls carry most of the weight. The <strong>negative '
             'prompt</strong> tells the model what to avoid. Which is how you remove '
             'recurring artefacts — stray fingers, unwanted lettering in '
             'frame, watermarks — that you would otherwise burn attempts trying '
             'to prompt away.</p>'
             '<p>The <strong>CFG scale</strong> controls how '
             'literally the model follows the prompt, and leaving the quality and CFG '
             'settings on default is a common mistake. The failure is recognisable '
             'in both directions: too low and the image drifts away from what you '
             'asked for, too high and it turns stiff, over-saturated and '
             'lifeless.</p>'
             '<p>Use community presets to get a good baseline, then adjust one '
             'setting at a time from that known-good starting point rather than '
             'from scratch.</p>'),
            ('The licensing reason this is not a drop-in for brand work',
             '<table class="compare-table"><thead><tr><th>Situation</th>'
              '<th>Stable Diffusion</th><th>Reason</th></tr></thead>'
              '<tbody>'
              '<tr><td>Concept art</td><td>Good fit</td><td>A core use; '
              'unlimited attempts suit exploration</td></tr>'
              '<tr><td>Idea sketches</td><td>Good fit</td><td>A core use; '
              'seeds make alternatives cheap</td></tr>'
              '<tr><td>Image exploration and experiments</td><td>Good fit</td>'
              '<td>Core uses; full prompt and settings control</td></tr>'
              '<tr><td>Official brand assets without a license</td><td>Poor fit'
              '</td><td>A poor fit</td></tr>'
              '<tr><td>Non-commercial art without verification</td><td>Poor fit'
              '</td><td>A poor fit; verify your host\'s '
              'terms</td></tr>'
              '<tr><td>High-speed production pipelines</td><td>Poor fit</td>'
              '<td>A poor fit</td></tr>'
              '<tr><td>Offline use without setup</td><td>Poor fit</td><td>A poor '
              'fit; local running needs a GPU</td></tr>'
              '<tr><td>Production-ready first draft</td><td>Poor fit</td>'
              '<td>Expecting production-ready results immediately is a common '
              'mistake</td></tr>'
             '</tbody></table>'),
            ('The mistake nobody warns you about',
             '<p>The first instinct on seeing a beautiful result is to treat it '
             'as a finished one. It is not, and the gap between those two states '
             'is exactly where people abandon this tool.</p>'
              '<p>Expecting production-ready results immediately is the classic '
              'mistake, and it is a planning error more than a quality error. '
             'Budget for iteration on a scale hosted tools do not demand. If a '
             'hosted studio gives you one usable image from five attempts, '
             'assume this route gives you one usable image from twenty, and '
             'schedule on that basis. Trying smaller dimensions when the server '
             'is slow also protects the pace of the work.</p>'
             '<p>And know when to graduate. If the model is a clear mismatch for '
             'the job — one quick image, or a project where a stated commercial '
             'license matters more than control. A hosted studio with an explicit '
             'license is simply the better instrument. Use this for '
             'exploration, iteration and the cheap tenth idea, and move to a '
             'licensed tool for the image that actually ships.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> artists and experimenters who '
            'want unlimited attempts, negative prompt control and full settings, '
            'and who are willing to pin a host and learn CFG.</p>'
            '<p><strong>Who it does not suit:</strong> anyone who needs a stated '
            'commercial license for brand work, guaranteed consistency between '
            'sessions, or a deadline-safe production pipeline.</p>'
        ),
        'faqs': [
            ('Why did the same prompt produce a different image on another site?',
             'Because there is no official standard web app, and community hosts '
             'run different models at different default settings. Results are not '
             'always consistent across hosts, so pin one interface for a project '
             'and record the settings, not just the prompt. Cross-host comparison '
             'is useful for learning and useless for delivery.'),
            ('How do I change settings without losing track of what worked?',
              'Change one thing at a time from a known-good starting point, and '
              'use the community presets for style to get that baseline. Trying '
              'too many changes at once is the classic mistake — rewrite the prompt, '
              'change the seed and raise the steps together and you learn nothing '
              'about which one helped. The other common mistake is leaving the '
              'quality and CFG options on default instead of setting them '
              'deliberately.'),
            ('Can I sell artwork made on a free Stable Diffusion site?',
              'Check the host\'s terms before assuming yes. Official brand assets '
              'without a license and non-commercial art without verification are '
              'both outside what this is meant for. And because every community app '
              'sets its own '
             'terms, verify them on the specific site you used before the '
             'work is published.'),
            ('Is a free community site reliable enough for a client deadline?',
              'Risky, and a high-speed production pipeline is a poor fit. '
              'Advanced models and faster queues may require '
             'paid access, so a free host is not automatically a capable one. If '
             'a render is slow, try smaller dimensions and check whether the '
             'server is busy before blaming your prompt.'),
        ],
    },
}
