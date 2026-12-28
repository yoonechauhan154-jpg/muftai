"""Attach claim text and HTTP verification status to every Hindi source record."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / 'site' / 'content'

# These are the results of GET requests made on 2026-10-08. Redirects ending
# at an HTTP 200 are treated as resolved. Blocked or timed-out URLs stay in
# the record, but their associated claim is rendered as unverified.
URL_STATUS = {
    'https://chatgpt.com/': ('blocked', 403, 'HTTP 403 blocked this check; access and account claims are unverified.'),
    'https://openai.com/chatgpt/pricing/': ('blocked', 403, 'HTTP 403 blocked this check; plan and feature claims are unverified.'),
    'https://hyperagent.ai/': ('timeout', 0, 'The request timed out; HyperAgent pricing and credit claims are unverified.'),
    'https://www.capcut.com/resource/capcut-no-watermark': ('blocked', 451, 'HTTP 451 blocked this check; CapCut export and watermark claims are unverified.'),
}
ORIGINAL_SUPPORTS = {
    'https://www.capcut.com/resource/capcut-no-watermark': 'Conditional desktop/web watermark-free exports; mobile Hidden option requires Pro; platform-specific differences.',
    'https://openai.com/chatgpt/pricing/': 'Current plan and feature comparison; recheck region and billing details.',
    'https://chatgpt.com/': 'Current product entry point; access and account prompts must be checked in the user\'s session.',
}

CLAIMS = {
    'ai-glossary-agentic-ai-reasoning-hindi': [
        'OpenAI defines reasoning-model behavior and API guidance; this does not establish consumer ChatGPT access.',
        'Anthropic documents extended thinking as a model capability; this does not prove free access or a particular model tier.',
        'Google documents Gemini thinking controls and models; product availability depends on the account and product used.',
    ],
    'ai-model-names-meaning-hindi': [
        'OpenAI’s model catalog is the reference for current model names and API identifiers, not a promise that every model is in the free ChatGPT plan.',
        'Anthropic’s model overview is the reference for Claude family names and availability descriptions.',
        'Google’s Gemini model page is the reference for Gemini API model names; it does not prove consumer-plan access.',
    ],
    'ashna-ai-astra-agent-chat-hindi': [
        'AshnaAI’s current landing page is the provider reference for the product identity; Astra features, pricing and free access were not independently verified.',
    ],
    'claude-code-free-trial-kaise-le': [
        'Anthropic describes Claude Code and its documented workflow; this page does not establish a free trial.',
        'Anthropic’s pricing page is the place to check current plan and trial terms; no fixed trial duration is claimed here.',
    ],
    'claude-fable-5-1-free-access-hindi': [
        'Anthropic’s model overview only supports model names actually listed there; it does not independently establish Fable 5.1 free access.',
        'Anthropic’s pricing page is the reference for paid plan terms; a free Fable 5.1 allowance is not established by this link alone.',
    ],
    'claude-fable-5-1-kya-hai-hindi': [
        'Anthropic’s model overview supports only models listed in the provider catalog; any Fable 5.1 release detail remains unverified unless listed there.',
        'Anthropic’s newsroom is the official announcement archive; absence of a matching announcement leaves release claims unverified.',
    ],
    'claude-fable-5-2-leak-hindi': [
        'Anthropic’s newsroom is the official place to check a release announcement; it does not validate a leak or rumored date by itself.',
        'Anthropic’s model overview is the official catalog reference; an absent Fable 5.2 entry leaves model ID, pricing and release claims unverified.',
    ],
    'claude-fable-5-free-hindi': [
        'Anthropic’s pricing page is the reference for current paid plans; it does not prove a free Fable plan or fixed allowance.',
        'Anthropic’s model overview is the reference for models the provider currently lists; access and limits still depend on the account and plan.',
    ],
    'cline-free-models-glm-sonar-hindi': [
        'Cline documents the product and setup; it does not establish that a particular GLM or Sonar route is permanently free.',
        'Z.ai pricing is the reference for current GLM/Sonar plan and credit terms; account eligibility and free quotas still require a live check.',
    ],
    'designarena-ai-free-design-tools-hindi': [
        'Design Arena’s landing page supports the provider/product identity; its free-tool list, limits and output quality were not independently tested.',
    ],
    'free-ai-tools-jaisa-chatgpt-2026': [
        'ChatGPT’s product entry point is the place to check current login and feature prompts; this check was blocked, so access claims are unverified.',
        'HuggingChat’s public page is the entry point; guest chat, account prompts and model availability must be checked in the current session.',
        'You.com’s public page is the entry point; guest access and current limits were not established by a landing page.',
        'Gemini’s public page is the entry point; account, region and rate-limit conditions must be checked in the current session.',
    ],
    'freebuff-free-coding-agent-hindi': [
        'Freebuff’s official site is the provider reference for product identity; zero-cost, no-card access and current model limits were not independently verified.',
    ],
    'glm-5-2-free-api-key-hindi': [
        'Z.ai’s quick-start documentation supports API setup terminology; it does not prove a permanent free key or quota.',
        'Z.ai pricing is the reference for current GLM plan and credit terms; free access remains account- and region-dependent.',
    ],
    'google-antigravity-kya-hai-free-hindi': [
        'Google Antigravity’s official site supports the product identity; plan price, model list and free access were not independently verified.',
    ],
    'gpt-6-astra-coding-agents-hindi': [
        'OpenAI’s model catalog is the reference for model identifiers and provider descriptions; it does not prove coding-agent availability.',
        'OpenAI API pricing documents API billing; it does not establish free ChatGPT access or coding-agent limits.',
    ],
    'gpt-6-astra-free-access-hindi': [
        'OpenAI’s plan comparison is the reference for current ChatGPT features, but this check was blocked; free-access claims are unverified.',
        'OpenAI’s model catalog does not prove that a named model is available on the free ChatGPT plan.',
        'OpenAI API pricing concerns API usage and does not prove consumer ChatGPT access or a free quota.',
    ],
    'gpt-6-astra-kya-hai-hindi': [
        'OpenAI’s model catalog is the reference for whether a model name is provider-documented; unsupported names remain unverified.',
        'OpenAI API pricing is relevant only to API cost, not to consumer access or model quality.',
    ],
    'gpt-6-astra-vs-gpt-5-6-sol-hindi': [
        'OpenAI’s model catalog can identify provider-documented models; it does not provide a head-to-head benchmark for this comparison.',
        'OpenAI API pricing can inform cost differences; it does not establish quality, speed or free access.',
    ],
    'higgsfield-ai-24-hour-free-trial-hindi': [
        'Higgsfield’s pricing page is the reference for current plans and trial wording; it does not confirm a universal 24-hour or unlimited trial.',
        'Higgsfield’s official site supports the product identity; trial duration, regional access and output limits were not independently tested.',
    ],
    'hyperagent-500-free-credit-sach-hindi': [
        'HyperAgent’s official site timed out in this check; the $500 free-credit, plan-price and credit-expiry claims are unverified.',
    ],
    'jev-ai-free-hai-kya-pricing': [
        'TypeSafe’s official site is the product/pricing reference; free access and current prices were not independently verified.',
        'TypeSafe’s model documentation is the reference for listed models and access terms; it does not prove a universal free tier.',
    ],
    'jev-ai-kya-hai-hindi': [
        'TypeSafe’s documentation introduces the provider’s terminology; it does not by itself prove Jev performance or free access.',
        'The TypeSafe announcement is the source for the stated Jev launch context; output-quality and account-level claims remain untested.',
    ],
    'jev-use-cases-hindi': [
        'TypeSafe’s use-case documentation supports the documented use-case categories; it does not prove that every workflow works as described.',
        'TypeSafe’s model documentation supports model availability terminology; limits and output quality require a live test.',
    ],
    'jev-vs-chatgpt-hindi': [
        'TypeSafe’s official site is the provider reference for Jev; it does not supply a neutral Jev-versus-ChatGPT benchmark.',
        'OpenAI’s model catalog identifies provider models; it does not establish a head-to-head quality, speed or cost result.',
    ],
    'lm-arena-side-by-side-compare-hindi': [
        'Arena’s official site is the reference for the current comparison interface and model list; rankings change and were not independently reproduced.',
        'Arena’s privacy notice is the reference for data-handling language; it does not validate model quality or ranking claims.',
    ],
    'monkeycode-free-tokens-sach-hindi': [
        'MonkeyCode’s official site is the provider reference for product identity and offers; free-token amounts were not independently verified.',
        'The MonkeyCode repository is the source-code and license reference; it does not prove hosted token quotas or free account access.',
    ],
    'nvidia-free-ai-model-kaise-use-kare': [
        'NVIDIA Build is the provider platform reference for listed models and hosted access; a universal 1,000-credit allowance is not established.',
        'NVIDIA NIM API documentation supports endpoint and API terminology; free-token quotas and account eligibility require a live billing check.',
    ],
    'ollama-local-ai-models-free-hindi': [
        'Ollama’s official site supports download/product identity; local cost, model availability and hardware suitability depend on the user’s machine.',
        'Ollama documentation supports local command and setup guidance; it does not prove that every named model runs on every laptop.',
    ],
    'opencode-setup-vs-claude-code-cursor-hindi': [
        'OpenCode’s official site supports product identity and installation entry points; provider/model billing still depends on the selected route.',
        'OpenCode documentation supports current setup/provider terminology; no successful install or model run was performed for this guide.',
        'Anthropic’s Claude Code overview supports the comparison product identity; it does not prove a fixed price or account requirement in every region.',
    ],
    'pick-right-free-ai-tool-hindi': [
        'OpenAI’s plan comparison is the reference for ChatGPT features, but this check was blocked; current free-tier comparison claims are unverified.',
        'Anthropic’s pricing page is the reference for Claude plan terms; account, region and current limits still need checking.',
        'Gemini’s product page is the entry point for current account and feature prompts; guest access and limits were not established here.',
        'Ollama’s official site supports local installation/product identity; hardware, model and electricity costs depend on the user’s setup.',
    ],
    'puterjs-free-ai-bina-api-key': [
        'Puter.js documentation supports the documented API/product setup; a no-key workflow still depends on the current service behavior.',
        'Puter.js rate-limit documentation is the reference for quotas; the page does not promise an unlimited allowance.',
        'Puter.js User-Pays documentation explains who bears usage cost; it does not establish that every model call is free.',
    ],
}

def apply_status(source):
    status, code, detail = URL_STATUS.get(source['url'], ('resolved', 200, 'HTTP 200 after redirects.'))
    source['status'] = status
    source['http_status'] = code
    source['status_detail'] = detail

records_path = CONTENT / 'hindi-source-records.json'
data = json.loads(records_path.read_text(encoding='utf8'))
if set(CLAIMS) != set(data['records']):
    missing = sorted(set(data['records']) - set(CLAIMS))
    extra = sorted(set(CLAIMS) - set(data['records']))
    raise SystemExit(f'Claim mapping mismatch; missing={missing}, extra={extra}')
for slug, record in data['records'].items():
    claims = CLAIMS[slug]
    if len(claims) != len(record['sources']):
        raise SystemExit(f'{slug}: expected {len(record["sources"])} claims, got {len(claims)}')
    for source, claim in zip(record['sources'], claims):
        source['claim'] = claim
        apply_status(source)
records_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf8')

tool_path = CONTENT / 'tool-evidence.json'
tools = json.loads(tool_path.read_text(encoding='utf8'))
for record in tools.values():
    for source in record.get('sources', []):
        if source['url'] in ORIGINAL_SUPPORTS:
            source['supports'] = ORIGINAL_SUPPORTS[source['url']]
        apply_status(source)

# These pages make claims directly from the failed/blocked source, so the
# primary copy also carries the unverified state rather than only the link.
tools['capcut']['status'] = 'Official export guide returned HTTP 451; watermark and export conditions are unverified in this check.'
tools['capcut']['description'] = 'CapCut export conditions are unverified in this check. Check the export screen on the target platform before relying on a free workflow.'
tools['capcut']['free'] = 'UNVERIFIED: the official watermark/export guide returned HTTP 451. Do not rely on a universal watermark-free desktop, web or mobile claim from this check.'
tools['capcut']['paid'] = 'UNVERIFIED: Pro and watermark-control conditions could not be checked from the blocked official guide.'
tools['capcut']['limitations'] = ['UNVERIFIED: HTTP 451 prevented checking platform, template, location and Pro-feature differences.', 'Test a short project on the target platform before editing a full video.']

tools['chatgpt']['status'] = 'OpenAI plan and product URLs returned HTTP 403 in this check; current plan, model and feature claims are unverified here.'
tools['chatgpt']['description'] = 'ChatGPT plan, model and feature access are unverified in this check because the relevant OpenAI pages were blocked. Check the current account and plan notices directly.'
tools['chatgpt']['free'] = 'UNVERIFIED: OpenAI’s plan page returned HTTP 403 in this check. Do not rely on a fixed free model, message, upload or image allowance from this page.'
tools['chatgpt']['paid'] = 'UNVERIFIED: current paid plan prices and included features could not be checked from the blocked OpenAI pricing page.'
tools['chatgpt']['limitations'] = ['UNVERIFIED: HTTP 403 prevented verifying current plan and feature comparison.', 'No account-level model, limit, upload, image-generation or long-document test was performed.']

tool_path.write_text(json.dumps(tools, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
print(f'Annotated {len(data["records"])} Hindi posts and {len(tools)} reviewed tool records.')
