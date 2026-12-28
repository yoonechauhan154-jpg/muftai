
# ─── Expanded guides ─────────────────────────────────────────────────────────
# Four guides carry real demand, so they get genuinely original long-form
# content instead of the shared skeleton. The body here is written specifically
# for each tool and is deliberately informational in intent, so it does not
# compete with the transactional /tools/<slug> page for the same query.
_EXPANDED_BODIES = {
    'kling-ai-guide': {
        'intro': (
            '<p>Kling AI is the free video generator most people meet first, and '
            'also the one most often mis-sold. Marketing calls 66 credits a '
            '"daily free allowance" as if that buys 66 videos. It does not. A '
            'single high-quality scene can consume 20 to 30 of those credits, '
            'which means the realistic free output is two or three short clips '
            'a day, not a content pipeline.</p>'
            '<p>This guide covers what a credit actually buys, how to plan a '
            'scene before you spend any, and the four settings that decide '
            'whether a render looks amateur or usable. It also covers the '
            'limits: Kling will not give you character consistency across '
            'scenes, it has no real timeline editor, and anything longer than '
            'about five seconds needs the paid tier.</p>'
        ),
        'sections': [
            ('What 66 credits really buys',
             '<p>Credit cost depends on the settings you pick. It scales with '
             'duration, resolution and which of the two quality modes you '
             'choose. A five '
             'second clip at standard quality is the cheapest thing you can '
             'render; a ten second clip at high quality can eat half your '
             'daily balance in a single generation.</p>'
             '<p>The practical consequence: before you start a project, decide '
             'how many finished clips you need, then work backwards. If you '
             'need three finished clips, you can afford roughly 90 credits of '
             'wasted attempts on top of the 66 daily ones. That budget is '
             'gone in about four or five rejected renders.</p>'
             '<p>So the single most useful habit is a pre-render checklist. '
             'Write the prompt, read it back for camera movement and subject '
             'action, and confirm the duration and quality settings before '
             'you press generate. Every wasted render is a wasted one in five '
             'of your daily attempts.</p>'),
            ('Prompt structure that survives the model',
             '<p>Kling responds to a specific four-part structure far better '
             'than to a single descriptive sentence. Use: subject, then '
             'action, then camera, then style.</p>'
             '<ul class="list-panel"><li><strong>Subject</strong> — who or '
             'what is on screen, described concretely.</li>'
             '<li><strong>Action</strong> — one clear verb. Two actions at '
             'once reliably produces a muddled result.</li>'
             '<li><strong>Camera</strong> — a single movement such as slow '
             'push in, static, or handheld follow.</li>'
             '<li><strong>Style</strong> — lighting and medium, for example '
             'soft natural light, shot on 35mm, or cinematic teal and orange.</li></ul>'
             '<p>Adjectives without action are the most common failure. '
             '"Beautiful stunning amazing video" gives Kling nothing to render. '
             '"A woman walks toward the window as morning light falls across '
             'the floor" gives it a scene.</p>'
             '<p>Keep it under about 40 words. Long prompts dilute the model '
             'rather than adding detail.</p>'),
            ('Settings that decide the result',
             '<p>Most disappointing Kling output is a settings problem, not a '
             'prompt problem. Three things matter more than anything else:</p>'
             '<ul class="list-panel"><li><strong>Duration.</strong> Shorter '
             'renders cost fewer credits and are also more coherent. If a '
             'clip looks broken, try cutting the duration in half before you '
             'change the prompt.</li>'
             '<li><strong>Mode.</strong> The higher-quality mode roughly '
             'doubles credit cost per second. Use it for your final render '
             'only — iterate in the cheaper mode.</li>'
             '<li><strong>Aspect ratio.</strong> Match it to where the video '
             'will actually live. Generating 16:9 and cropping to a vertical '
             'reel wastes frame area and often crops the subject badly.</li></ul>'),
            ('Where Kling genuinely falls short',
             '<p>Three honest limits worth knowing before you commit:</p>'
             '<ul class="list-panel"><li><strong>No character consistency '
             'across scenes.</strong> A face described the same way in two '
             'separate prompts will not reliably be the same face. This rules '
             'out multi-shot narrative work on the free tier.</li>'
             '<li><strong>No timeline editor.</strong> Kling generates a clip; '
             'it does not assemble clips. Joining scenes and adding audio '
             'happens in CapCut or similar, which is an extra step the '
             'product page does not mention.</li>'
             '<li><strong>Audio is generic.</strong> Built-in audio is '
             'placeholder-quality. If audio matters, mute it and add your own '
             'track.</li></ul>'),
             ('What one clip actually costs in credits',
              '<p>This is the number most people estimate wrong. A "video" is not '
              'a fixed unit of work — both duration and resolution push the '
              'credit cost up.</p>'
              '<table class="compare-table"><thead><tr><th>Clip</th><th>Duration</th><th>Approx credits</th></tr></thead><tbody>'
              '<tr><td>Standard quality</td><td>5 second</td><td>lowest bucket</td></tr>'
              '<tr><td>Standard quality</td><td>10 second</td><td>double the 5-second cost</td></tr>'
              '<tr><td>High quality mode</td><td>5 second</td><td>roughly double the standard-mode cost</td></tr>'
              '</tbody></table>'
              '<p>So 66 credits means two or three finished clips, not 66. That '
              'is why the budget planning above is worth doing — write two or '
              'three prompts first, then commit to a single best render.</p>'),
            ('A realistic free workflow',
             '<p>Day one: write three prompts, not ten. Render each at low '
             'quality and short duration. Pick the one that works. Day two: '
             're-render that one at final quality. Day three: assemble in an '
             'editor, add your own audio, export.</p>'
             '<p>That is roughly 40 credits for three finished clips, which '
             'fits inside one daily balance with room to spare. Trying to '
             'produce eight finished clips per day on the free tier is where '
             'people get frustrated and conclude the tool is bad.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> a creator making two or three '
            'short social clips a day who is comfortable writing structured '
            'prompts.</p>'
            '<p><strong>Who it does not suit:</strong> anyone needing character '
            'consistency across scenes, multi-shot narrative, or a long-form '
            'video. Those needs need Runway, Veo, or a paid Kling plan.</p>'
        ),
        'faqs': [
            ('Do 66 credits get you 66 videos?',
             'No. A single high-quality scene can consume 20 to 30 of those '
             'credits, so the realistic output is two or three clips. Plan the '
             'budget before you generate rather than after — otherwise the '
              'credits run out and you end up with no finished clip.'),
            ('How do you keep the same character across multiple scenes?',
             'You cannot, on the free tier. Two separate prompts that describe '
             'the same thing in the same way do not reliably produce the same '
             'face. Do not plan multi-shot narrative work on the free tier.'),
            ('What happens to the audio?',
             'Built-in audio is placeholder quality. If audio matters to you, '
             'mute it and add your own track. Kling generates clips; it does '
             'not assemble them, so editing is a separate step.'),
            ('What should I check before using the free tier?',
             'Decide the aspect ratio before you generate — the one the clip '
             'will actually live at — otherwise you end up cropping afterwards '
             'and the subject gets cut out. Then test on a single short scene.'),
        ],
    },

    'veo-3-guide': {
        'intro': (
            '<p>Veo 3 is the highest-quality free video model most people can '
            'access without a subscription, and that is exactly why it is '
            'worth understanding properly. The catch is that free access runs '
            'through Google AI Studio with a credit allowance that is not '
            'advertised clearly, so most people burn their allocation on test '
            'renders and run out before producing anything usable.</p>'
            '<p>This guide covers how the free credit system actually behaves, '
            'how to structure prompts for a model this good, and the cases '
            'where a free Veo render is genuinely the right choice versus when '
            'you should spend money elsewhere.</p>'
        ),
        'sections': [
            ('How free Veo access actually works',
             '<p>Veo 3 runs inside Google AI Studio. You sign in with a Google '
             'account, and your free tier comes with a limited generation '
             'allowance. The allowance is small enough that wasting two or '
             'three attempts on a bad prompt ends your productive session.</p>'
             '<p>The important behavioural detail: the allowance is per day, it '
             'does not accumulate, and unused credits do not roll over. If you '
             'do not use them, they are gone. There is no point in saving '
             'them up.</p>'
             '<p>Because there is no published per-render cost, the only '
             'reliable strategy is to treat every render as if it were your '
             'last. That sounds extreme, and for a small allowance it is '
             'correct.</p>'),
            ('Prompting a frontier model',
             '<p>Veo 3 is a different class of model from the free-tier '
             'generators. It follows a rich scene description, including '
             'camera language, lighting and atmosphere, far more literally. '
             'That means vagueness is punished more than usual.</p>'
             '<p>A structure that works reliably: establish the shot, place '
             'the subject, describe motion, then state the mood and lighting. '
             'Keep each part to a sentence.</p>'
             '<p><em>Weak:</em> "a car in the city".</p>'
             '<p><em>Strong:</em> "A slow tracking shot follows a red sports '
             'car through rain-slick downtown streets at night. Neon signage '
             'reflects in the wet asphalt. Shallow depth of field, '
             'cinematic, moody blue and amber palette."</p>'
             '<p>The second version is not longer for its own sake. Each '
             'clause maps to something the model can actually render.</p>'),
             ('What the free allowance actually gives you',
              '<table class="compare-table"><thead><tr><th>What it means</th><th>What the free tier does</th></tr></thead><tbody>'
              '<tr><td>Unmetered generation</td><td>No — there is an allowance, and it is small</td></tr>'
              '<tr><td>Rolling over</td><td>No. Unused allowance does not carry to the next day</td></tr>'
              '<tr><td>Queue and availability</td><td>No guarantee; it varies by region and load</td></tr>'
              '<tr><td>Fine control</td><td>None — no timeline, layering or keyframe control</td></tr>'
              '</tbody></table>'
              '<p>Two things matter more than all of that. First, the allowance '
              'does not accumulate day to day, so there is nothing to gain by '
              'saving credits back. Second, the allowance you are given can '
              'change, so do not plan a large project around it.</p>'),
            ('Audio, and why it changes the verdict',
             '<p>Veo 3 generates synchronized audio alongside video. This is '
             'the single biggest practical difference from Kling and Runway, '
             'and it is under-discussed.</p>'
             '<p>For a short scene needing a footstep, a door, or one line of '
             'ambient sound, free Veo gives you something usable. That removes '
             'a whole editing step. For anything longer, the generated audio '
             'tends to drift, and you will still replace it.</p>'
             '<p>Decide early whether you are using Veo for its picture or its '
             'sound. The prompting approach differs.</p>'),
            ('Where Veo 3 is not worth it',
             '<p>Being honest about the free tier:</p>'
             '<ul class="list-panel"><li><strong>It is a small allowance.</strong> '
             'Not a daily production budget. Plan around it.</li>'
             '<li><strong>Queue and availability vary.</strong> Free access to '
             'capability models is not guaranteed and can be restricted by '
             'region.</li>'
             '<li><strong>No fine control.</strong> There is no timeline, no '
             'layering, and no keyframe control. If you need precise timing, '
             'this is the wrong tool.</li></ul>'
             '<p>If your project is one hero clip of five seconds, Veo 3 on the '
             'free tier is the best quality-per-rupee option available. If it '
             'is a series of twelve clips, it is not — you will exhaust the '
             'allowance and have nothing to show.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> someone who needs one or two '
            'high-quality hero clips with usable audio, and is willing to '
            'research the prompt before spending an attempt.</p>'
            '<p><strong>Who it does not suit:</strong> high-volume creators, '
            'and anyone who needs a timeline or predictable render duration.</p>'
        ),
        'faqs': [
            ('Is free Veo 3 access really unlimited?',
             'No. There is an allowance, and it is small. Unused credits do '
             'not accumulate to the next day, so there is no benefit in leaving '
             'them unspent.'),
            ('How many videos does the free plan actually produce?',
             'The allowance can change, and it is not guaranteed. Check the '
             'provider\'s official pricing page before you sign up.'),
            ('Is the audio actually usable?',
             'In a short scene, yes — one footstep, one door, one line of '
             'ambient sound is usable work, and it saves an editing step. In a '
             'longer video the audio drifts and you will replace it anyway. '
             'Decide early whether you are using Veo for the picture or for the '
             'sound, because the prompting is different.'),
            ('Is there any fine control?',
             'No. No timeline, no layering, no keyframe control. If you need '
             'exact timing, this is the wrong tool.'),
        ],
    },

    'chatgpt-guide': {
        'intro': (
            '<p>The useful question about ChatGPT\'s free tier is no longer '
            '"is it free" — it is what the free version can actually do, and '
            'where a free alternative does the same job better. The answer '
            'changes every few months, which is why the numbers below carry a '
            'verification date rather than a claim to be permanent '
            'fact.</p>'
            '<p>This guide covers what you get without paying, the tasks where '
            'the free tier hits a wall, and the free alternatives worth using '
            'for each of those tasks.</p>'
        ),
        'sections': [
            ('What the free tier is genuinely good for',
             '<p>Free ChatGPT handles the majority of everyday work well: '
             'drafting and rewriting text, summarising long documents, '
             'explaining a concept, brainstorming, simple data cleanup, and '
             'short code snippets in common languages.</p>'
             '<p>For these, the free tier is not a compromise worth optimising '
             'around. Sign in and start working.</p>'
             '<p>It is also the best free option for image generation at time '
             'of writing, and it handles file uploads, which most free '
             'alternatives still do not.</p>'),
            ('Where the free tier hits a wall',
             '<p>Three limits come up repeatedly:</p>'
             '<ul class="list-panel"><li><strong>Message caps.</strong> OpenAI '
             'caps free usage per rolling window. The cap varies by model and '
             'is not always published, so treat any figure you read as '
             'approximate and check in-product.</li>'
             '<li><strong>Peak-time fallback.</strong> When demand is high, '
             'OpenAI routes free users to a smaller model. You will notice a '
             'quality drop exactly when you are busiest.</li>'
             '<li><strong>Advanced modes are paid.</strong> Deeper reasoning, '
             'larger context and the strongest models sit behind a '
             'subscription.</li></ul>'
             '<p>The practical response is not to fight the cap. It is to know '
             'which alternative covers the task you keep hitting it on.</p>'),
            ('Free alternatives, matched to the task',
             '<p>Rather than a generic list, here is what to switch to for '
             'specific gaps:</p>'
             '<table class="compare-table"><thead><tr><th>If you need</th>'
             '<th>Try first</th><th>Why</th></tr></thead><tbody>'
             '<tr><td>Long document reasoning</td><td>Gemini</td>'
             '<td>Very large context window on the free tier</td></tr>'
             '<tr><td>Answer with sources</td><td>Perplexity</td>'
             '<td>Built for retrieval rather than recall, so it cites</td></tr>'
             '<tr><td>Open models, no account</td><td>HuggingChat</td>'
             '<td>No signup, wide model choice, good for experimentation</td></tr>'
             '<tr><td>Coding help</td><td>Codeium or Copilot</td>'
             '<td>Purpose-built for code context, free monthly quotas</td></tr>'
             '<tr><td>Long-form drafting</td><td>Claude free tier</td>'
             '<td>Longer coherent output on prose-heavy work</td></tr>'
             '</tbody></table>'
             '<p>Switching tools on a specific task is far more effective than '
             'trying to do everything in one place.</p>'),
            ('A note on privacy',
             '<p>Free tiers across this category generally train on your '
             'conversations by default, and the setting to opt out is usually '
             'buried in account settings rather than surfaced at signup.</p>'
             '<p>Before pasting anything sensitive, check the data controls in '
             'the account settings of whichever tool you are using, and prefer '
             'a local model such as Llama or Mistral through Ollama for '
             'anything you would not paste into a search box.</p>'
             '<p>For the local option, see our <a href="/pages/blog/ollama-local-ai-models-free-hindi">'
             'Hindi guide on running Llama, Mistral and other open models offline with Ollama</a>, '
             'and the <a href="/pages/models-tools">open models category</a> for the full list.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> almost everyone, as a default '
            'starting point for text work, image generation and file handling.</p>'
            '<p><strong>Who it does not suit:</strong> anyone whose work '
            'regularly hits the message cap, or who cannot use a hosted tool '
            'for confidential material.</p>'
        ),
        'faqs': [
            ('Is free ChatGPT as good as the paid plan?',
             'No. The free tier is enough for everyday work — drafting, '
             'summarising, explaining, short code snippets. What improves on '
             'the paid tier is deeper reasoning and a larger context, and '
             'neither is needed for most daily work.'),
            ('What should I do when I hit the limit?',
             'Pick a free alternative for the same task rather than depending '
             'on one tool. For long documents try Gemini, for answers with '
             'sources try Perplexity, and for coding pick a free coding '
             'assistant.'),
            ('Can I put confidential material into it?',
             'Not on a hosted tool. Account settings do carry data controls, '
             'but the cleanest route is to run a local model on your own '
             'machine. Our <a href="/pages/models-tools">open models page</a> '
             'covers the offline options.'),
            ('Can you generate images on the free plan?',
             'Yes, and file uploads work too — both features most free '
             'alternatives still do not offer. If you need images alongside '
             'text plus uploads, free ChatGPT is the easy starting point.'),
        ],
    },

    'claude-guide': {
        'intro': (
            '<p>Claude\'s free tier is genuinely competitive, but it competes '
            'on a different axis to ChatGPT. It is less capable of casual '
            'breadth and considerably better on long, structured prose. Knowing '
            'which side of that line your work falls on is the whole decision, '
            'so this guide compares them by task rather than by benchmark '
            'score.</p>'
            '<p>It also covers the free limits that actually bind, the coding '
            'use case where Claude has a real edge, and how the paid tiers '
            'compare if you do end up paying.</p>'
        ),
        'sections': [
            ('The one-sentence difference',
             '<p>ChatGPT is the broader tool; Claude is the more careful one. '
             'For short, varied, everyday requests across many topics, '
             'ChatGPT wins on range. For a single long document where the '
             'structure and the reasoning have to hold from the first paragraph '
             'to the last, Claude is usually the better tool.</p>'
             '<p>If your work is "write me a 1,500 word analysis of this '
             'quarterly report and keep every claim traceable", that is Claude '
             'territory. If it is "help me with twelve unrelated small '
             'questions today", that is ChatGPT territory.</p>'),
            ('Where Claude is measurably better',
             '<p><strong>Long coherent documents.</strong> Claude holds a '
             'through-line across a long piece of writing in a way that shows '
             'up most clearly in the final third, where weaker models tend to '
             'restart or contradict themselves.</p>'
             '<p><strong>Editing and rewriting.</strong> Given an existing '
             'draft and an instruction, Claude tends to make the requested '
             'change without rewriting unrelated parts.</p>'
             '<p><strong>Coding.</strong> For multi-file reasoning, refactoring '
             'and explaining unfamiliar code, Claude is consistently ahead of '
             'the free ChatGPT tier. See our <a href="/pages/blog/claude-code-free-trial-kaise-le">'
             'Claude Code free access guide</a> for the CLI and API side.</p>'),
            ('Free limits, honestly',
             '<p>Free Claude gives you a meaningful amount of usage, and it '
             'resets on a rolling window. Exact figures change, so verify '
             'in-product before planning around them.</p>'
             '<p>The limit that catches people is not the message count — it '
             'is that the strongest reasoning modes sit behind a paid plan. On '
             'free you get good writing, not the deepest analysis.</p>'
             '<p>Our <a href="/pages/blog/claude-fable-5-free-hindi">Hindi '
             'guide on Claude free access</a> covers the access options in '
             'more detail.</p>'),
             ('One job, one right tool',
              '<table class="compare-table"><thead><tr><th>Your task</th><th>What to choose</th><th>Why</th></tr></thead><tbody>'
              '<tr><td>A long document where structure and reasoning both have to hold</td><td>Claude</td><td>Long coherent output</td></tr>'
              '<tr><td>Editing or rewriting without disturbing the rest</td><td>Claude</td><td>Targeted changes</td></tr>'
              '<tr><td>Multi-file coding, refactoring, unfamiliar code</td><td>Claude</td><td>Clear edge on coding</td></tr>'
              '<tr><td>Mixed day-to-day work, file uploads, image generation</td><td>ChatGPT</td><td>The widest range</td></tr>'
              '<tr><td>A very large context in a single pass</td><td>Gemini</td><td>Context window size</td></tr>'
              '<tr><td>Material that must not leave your machine</td><td>Local model</td><td>Data stays on your own machine</td></tr>'
              '</tbody></table>'),
            ('Which to actually pick',
             '<p>A practical split:</p>'
             '<ul class="list-panel"><li><strong>Choose Claude</strong> for '
             'long documents, careful editing, code explanation, and anything '
             'where an unearned claim would be expensive.</li>'
             '<li><strong>Choose ChatGPT</strong> for breadth, file uploads, '
             'image generation, and general day-to-day help.</li>'
             '<li><strong>Choose Gemini</strong> when your context is bigger '
             'than the other two will take in one go.</li>'
             '<li><strong>Choose a local model</strong> when the material '
             'cannot leave your machine.</li></ul>'
             '<p>There is no single best free AI assistant. There is a best '
             'one for the task in front of you, and it is usually not the same '
             'tool every day.</p>'),
        ],
        'verdict': (
            '<p><strong>Who it suits:</strong> writers, researchers and '
            'developers whose work is long-form and precision-sensitive.</p>'
            '<p><strong>Who it does not suit:</strong> anyone wanting the '
            'widest possible capability set in one free tool, or deep '
            'reasoning on the strongest modes without paying.</p>'
        ),
        'faqs': [
            ('Free Claude or free ChatGPT — which one?',
             'Look at the type of work. ChatGPT has the wider range — file '
             'uploads, image generation, small everyday questions. Claude holds '
             'up better on long structured documents and on editing. Neither '
             'is the best choice for everything.'),
            ('What should I choose for the cheapest possible work?',
             'It depends on what you are doing. Both handle small routine '
             'tasks well. The real decision arrives when your work is '
             'not all one type, and then keeping both is better than committing '
             'to one.'),
            ('Can I put a confidential document into Claude?',
             'Not on a hosted tool if you need a guarantee. Run it on a local '
             'model instead and the data stays on your own machine. A cloud '
             'model is the right call when you specifically want the output to '
             'live there.'),
            ('Does the Claude free plan include everything?',
             'No. Writing quality is good on free, but the deepest reasoning '
             'sits in the paid modes. Do not plan around the free plan as if it '
             'were complete.'),
        ],
    },
}

EXPANDED_GUIDES = {k: v for k, v in _EXPANDED_BODIES.items()}


# ─── Per-tool guide bodies, written in four independent files ────────────────
# The four original expanded guides live above. The remaining 23 were written
# as separate modules so they could be drafted and reviewed in parallel without
# anyone editing this file at the same time. Every one of them replaced the
# shared ~190-word skeleton, which is the shape Google's "scaled content abuse"
# policy targets.
def _load_guide_groups():
    import importlib
    import importlib.util
    import sys
    guide_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             'guide_content')
    merged = {}
    for name in ('group_a', 'group_b', 'group_c', 'group_d'):
        path = os.path.join(guide_dir, f'{name}.py')
        if not os.path.exists(path):
            continue
        spec = importlib.util.spec_from_file_location(f'_muftai_{name}', path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[spec.name] = module
        spec.loader.exec_module(module)
        merged.update(getattr(module, 'GUIDES', {}))
    return merged


EXPANDED_GUIDES.update(_load_guide_groups())

# Derived, not hand-maintained: anything without real long-form copy is noindex.
# With all 27 guides now carrying original bodies, nothing should be excluded —
# INDEXED_GUIDES is kept as the override list for future tools.
NOINDEX_GUIDES = {f"{t['slug']}-guide" for t in TOOLS
                  if f"{t['slug']}-guide" not in INDEXED_GUIDES
                  and f"{t['slug']}-guide" not in EXPANDED_GUIDES}
