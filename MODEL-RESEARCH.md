# Life Admin — Model Research Database

**Purpose:** Comprehensive matrix of all available AI models × all agent task types. Used to inform and update LLM-MATRIX.md.  
**Update cadence:** Weekly provider and pricing pass, every Monday 9:00 AM AEST, via Task Scheduler task `Model Lineup Monitor` (`scripts/check_model_lineups.py`). That run posts an issue to the Researcher, and at 10:00 AM Task Scheduler `Paperclip Weekly Guidelines Refresh` (Monday 10:00 AM, `scripts/weekly_guidelines_refresh.py`) runs Claude Code to do the refresh and closes that issue. Local weights on this PC are reviewed quarterly, on the first Monday of January, April, July, and October (next: January 2027).  
**Last updated:** 2026-12-07 (weekly pass from official provider pages; previous passes 2026-11-30, 2026-11-23, 2026-11-16 and 2026-11-10 (full); gemma4:12b/26b local entries added 2026-06-07; schedule corrected 2026-10-06)

### Changes in the 7 December 2026 pass

Every figure added below was read from the provider's own pages on 7 December 2026.

- **MiniMax:** MiniMax-M4 (`MiniMax-M4`) added at $0.80/$3.10 (cache read $0.05). New flagship, 1M context, thinking always on. Its weights are promised "within the next few weeks" but not yet released.
- **GLM:** GLM-5.4 (`glm-5.4`) added at $1.40/$4.40, the same price as GLM-5.3. Z.ai now calls it its flagship. It takes video, image, text and file input (GLM-5.3 is text only). Mistral resells it at the same price.
- **Google:** Gemini 4 Argon was deprecated on 1 December. From 15 December 2026 it can no longer be picked in AI Studio, and API calls to `gemini-4-argon` go to `gemini-4-carbon` at Carbon prices (Google names Neon as the faster alternative). Carbon and Argon are now $4/$20, as announced. The 1 December routing of Gemini 2.5 Pro and 2.5 Flash took effect. Gemini 4 Live and Live Translate (2 December) are voice models and are not listed here.
- **Mistral:** Codestral was deprecated on 30 November and retires on 31 December 2026, with no replacement named. It is off the price list. Magistral Small and Medium are back on the price list without version numbers ($0.50/$1.50 and $2/$5), but their 1.2 versions are retired and no release note explains the listing, so their status is unclear.
- **Alibaba Qwen:** `qwen4-35b-a3b` has been on the Model Studio API since 4 December, at $0.06/$0.36 in Singapore. This is the same open model that was tested locally and not kept.
- **Anthropic:** Claude Sonnet 4.5 was retired on 30 November 2026 as planned, and requests to it now fail. Prices unchanged.
- **OpenAI:** no new text models and no price changes. `o3`, `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro` and `o3-pro` shut down this Friday, 11 December 2026. The 1 December deprecations (`gpt-realtime-2`, `gpt-live-1`) are voice models.
- **xAI:** no model or price change. xAI's docs moved from docs.x.ai to docs.grok.com (old links redirect).
- **No change found:** DeepSeek (latest news 13 November), Moonshot Kimi (its price tables still did not load for automated reading, so prices were not re-verified for a second week).
- **Agents affected (for Greg's review in LLM-MATRIX.md, not changed here):** the QA Bot's first fallback is Codestral, which stops working on 31 December 2026. The earlier lists below still stand.

### Changes in the 30 November 2026 pass

Every figure added below was read from the provider's own pages on 30 November 2026.

- **Takes effect tomorrow, 1 December 2026 (Google):** Gemini 2.5 Pro requests start routing to `gemini-3.8-flash` (at its prices) and 2.5 Flash requests to `gemini-3.5-flash-lite`, and Carbon and Argon double to $4/$20. No date has moved. No new Gemini text models since 18 November.
- **Anthropic:** Claude Opus 4.5 deprecated on 23 November; it retires on 22 January 2027 (replacement `claude-opus-5-5`). Claude Sonnet 4.5 reaches its retirement date today; the page still showed it as Deprecated when read. Prices unchanged.
- **OpenAI:** GPT-6.2 Astra and Sol are confirmed in Codex, and Codex's CLI example now uses `gpt-6.2-sol`. Healthcare configurations of four models released 24 November (same token prices as the base models). GPT-6 Cyber long-context price added. No new general text models. `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro` and `o3-pro` shut down on 11 December 2026 with o3 (announced 11 June, not listed here before).
- **Alibaba Qwen:** `decision-model` (25 November) added at $0.042 per 1M input tokens: yes/no, choice and score decisions, similar to Gemini Decision 1. Qwen4-Max-Preview retired; its ID now routes to `qwen4-max` at the standard price.
- **xAI:** the models page no longer lists Grok Build 0.1, so it now agrees with the release notes that the model is gone.
- **DeepSeek:** prices of the standalone search, fetch, file parsing and speech APIs added. Model prices unchanged.
- **Google Gemma (local):** corrected. Gemma 4 has a thinking mode, on by default in Ollama, and a native system role; this file and the prompting guide said it had neither.
- **No change found:** Mistral, MiniMax, GLM (prices re-read), Moonshot Kimi (changelog and retirement notice re-read, but its price tables did not load, so its prices were not re-verified).
- **Agents affected (for Greg's review in LLM-MATRIX.md, not changed here):** eight LINEUP.md files name `gemini-2.5-flash` as a fallback (CEO, COO, Designer, Yoda, Accountant, Content Lead, Spielberg, Travel Agent) and quote about $0.15/M, which is out of date. From tomorrow those calls run Gemini 3.5 Flash-Lite. The earlier lists below still stand.

### Changes in the 23 November 2026 pass

Every figure added below was read from the provider's own pages on 23 November 2026.

- **OpenAI:** GPT-6.2 Astra (`gpt-6.2-astra`) and GPT-6.2 Sol (`gpt-6.2-sol`) added (17 November). OpenAI now names GPT-6.2 Astra as its flagship and the place to start; it is cheaper than GPT-6 Astra ($8/$40 against $10/$50). A Responses API background mode with 2-hour and 8-hour completion windows (30% and 40% off Standard) is in public beta for GPT-6.2 Astra, GPT-6.2 Sol, GPT-6.1 Terra and GPT-6 Luna. No new deprecations of text models.
- **Google:** Gemini 4 Neon (`gemini-4-neon`, 18 November) added: $3/$15, paid tier only, between Hydrogen and Carbon. Genie 4 (19 November, an interactive video world model) is not a text model and is not listed. Word, PowerPoint and Excel files can now be sent directly, and tool retrieval (`defer_loading`) is in preview for Gemini 3.6 and later. Other Gemini prices unchanged, including the 1 December rises for Carbon and Argon.
- **xAI:** Grok Build 0.1 (`grok-build-0.1`) reached end of life on 19 November 2026 and is no longer served. xAI's release notes name no replacement. Its models page still lists it, so the two pages disagree.
- **Alibaba Qwen:** Qwen4-Max (`qwen4-max`, 16 November) added at $1.50/$4.50 (International). Qwen4-Max-Preview is still listed as a preview that ends on 25 November 2026.
- **DeepSeek:** from 18 November 2026 (12:00 Beijing time) server-side web search and web fetch calls are no longer billed separately; their results count as input tokens. Model prices unchanged.
- **Anthropic:** no new models, prices or deprecations. Claude Opus 4.5 now shows "retirement not sooner than 24 November 2026", and Claude Mythos 5.2 (limited access, $8/$40) is listed. Since 16 November text from Opus 4.6, Opus 4.5, Sonnet 4.5 and Haiku 4.5 carries Anthropic's text watermark.
- **No change found:** Mistral, Moonshot Kimi, MiniMax, GLM (prices re-read 23 November 2026).
- **Agents affected (for Greg's review in LLM-MATRIX.md, not changed here):** the CTO, Senior Engineer and Engineer fallback chains name Grok-Code-Fast-1, whose redirect target (Grok Build 0.1) has now ended too. This adds to the 10 November list below.

### Changes in the 16 November 2026 pass

Every figure added below was read from the provider's own pages on 16 November 2026.

- **Google:** Gemini 4 Carbon (10 November) and Gemini 4 Hydrogen (12 November) added. Carbon is now Google's strongest reasoning model; Argon is repositioned as the faster, cheaper-per-turn Gemini 4. Hydrogen is on the free tier and adds an `xhigh` thinking level. Gemini Decision 1 (11 November) added: a zero-output-token model for yes/no, choice and score decisions through a new Decisions API.
- **OpenAI:** GPT-6 Cyber (`gpt-6-cyber`, 5 November, missed last pass) added. o3's named replacement corrected to `gpt-6.1-sol`. No new general text models.
- **Alibaba Qwen:** Qwen4-Max-Preview (11 November) added; Token Plan only, retires after 25 November 2026. Qwen-Plus International prices now read from the price list.
- **Anthropic:** Fable 5.2 fast mode price added. No new models or deprecations since 10 November.
- **DeepSeek:** web search, file input, URL reading and model safety checks now available through the existing APIs (13 November). Prices unchanged.
- **GLM:** GLM-5.3-Flash vision confirmed from Z.ai's release notes. Prices unchanged.
- **No change found:** xAI, Mistral, Moonshot Kimi, MiniMax (its 10 November release was an image model).

### Changes in the 10 November 2026 pass

Every price below was read from the provider's own pricing or models page on 10 November 2026, unless a row says otherwise. The previous full pass was 6 April 2026, so most lineups had moved on.

- **Anthropic:** Claude 5 family added (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5). Haiku 4.5 price corrected to $1/$5 (was $0.80/$4). Sonnet 4.6 context corrected to 1M. The Messages API removed `temperature`, `top_p` and `top_k` in API version `2026-10-21`.
- **OpenAI:** GPT-6 family added. `gpt-5.3-codex` is deprecated (API shutdown 1 April 2027; already deprecated in Codex when signed in with ChatGPT). `o4-mini` retired 23 October 2026. `o3` shuts down 11 December 2026. `gpt-4o` and `gpt-4o-mini` snapshots shut down 14 January 2027.
- **Google:** Gemini 4 Argon, 3.8 Flash, 3.6 Flash and 3.5 Flash-Lite added. Gemini 2.5 Pro and 2.5 Flash are deprecated and route to newer models on 1 December 2026. 2.5 Flash and Flash-Lite prices corrected. Gemini 2.0 Flash shut down 1 June 2026.
- **xAI:** Grok 4.7, 4.6, 4.5, 4.3, 4.20 and Build 0.1 added. Grok-4 (`grok-4-0709`), Grok-4.1 Fast, Grok-3 and Grok-Code-Fast-1 retired 15 May 2026 (their slugs still answer, redirected and billed at Grok 4.3 prices).
- **Mistral:** Large 4 and Ministral 3 added; prices now published. Large 3 deprecated; Medium 3, Magistral 1.2 and Nemo retired.
- **DeepSeek:** API now offers `deepseek-flash` (V4.1 Flash) and `deepseek-v4-pro` only, with peak and off-peak prices.
- **Moonshot:** Kimi K3.1 Pro and K3 added. The whole K2 series retires by the end of December 2026; K2.5 is no longer on the price list.
- **MiniMax:** M3 and M3.1-Flash added. M2.7 is no longer on the price list.
- **Qwen:** Qwen3.8-Max, Qwen3.7-Plus and Qwen3.8-Flash added (International region, USD).
- **GLM:** GLM-5.3, 5.3-Flash, 5.3-FlashX, 5.2, 5.1 and 5 prices added; GLM-4.x prices corrected. Z.ai's API is OpenAI-compatible.
- **Agents affected (for Greg's review in LLM-MATRIX.md, not changed here):** the Engineer chain (`gpt-5.3-codex`, Grok-Code-Fast-1, MiniMax-M2.7), the Researcher (Grok-4.1), the Council Contrarian (Grok-3) and Council CH (Kimi K2.5) all point at models that are retired, deprecated or off the price list.

**Companion files:**
- [LLM-MATRIX.md](./LLM-MATRIX.md) — position assignments and fallback chains
- [MODEL-PROMPTING-GUIDELINES.md](./MODEL-PROMPTING-GUIDELINES.md) — per-model prompt-engineering rules (URL, JSON mechanism, delimiters, temperature, worked example, anti-patterns). **Refreshed in the same weekly pass as this file.**

---

## All Available Models (API access, last 6 months)

### Anthropic — Claude

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| Claude Fable 5.2 (`claude-fable-5-2`) | 1M | $8.00 | $40.00 | Yes | Yes (adaptive, always on) | Via claude_local | **New.** For demanding reasoning and long-horizon agentic work. Default effort `high`. Max output 128K. Retirement not sooner than 9 November 2027. Fast mode (`speed: "fast"`, up to 2.5 times the output speed) costs $16/$80 on the Claude API. |
| Claude Opus 5.5 (`claude-opus-5-5`) | 1M | $4.00 | $20.00 | Yes | Yes (adaptive, always on) | Via claude_local | **New.** Anthropic's recommended starting model. Default effort `medium`. Max output 128K. |
| Claude Sonnet 5.5 (`claude-sonnet-5-5`) | 1M | $2.00 | $10.00 | Yes | Yes (adaptive) | Via claude_local | **New.** Speed and intelligence balance. Default effort `high`. Max output 128K. |
| Claude Haiku 5.5 (`claude-haiku-5-5`) | 1M | $0.10 (prompts up to 100K) / $0.50 (over 100K) | $0.50 / $2.50 | Yes | Yes (adaptive, can be disabled at low to high effort) | Via claude_local | **New.** For classification, extraction and routing. Default effort `medium`. Price depends on prompt length. |
| Claude Opus 4.6 | 1M | $5.00 | $25.00 | Yes | Yes | Via claude_local | Legacy (still active). Retirement not sooner than 5 February 2027. |
| Claude Sonnet 4.6 | 1M | $3.00 | $15.00 | Yes | Yes | Via claude_local | Legacy (still active). Context corrected from 200K to 1M. Retirement not sooner than 17 February 2027. |
| Claude Haiku 4.5 | 200K | $1.00 | $5.00 | Yes | No | Via claude_local | Legacy (still active). **Price corrected** (was $0.80/$4.00). Deprecations page still shows it Active with "retirement not sooner than 15 October 2026" (date passed, no deprecation notice, checked 7 December 2026). |
| Claude Opus 4.5 (`claude-opus-4-5-20251101`, `claude-opus-4-5`) | 200K | $5.00 | $25.00 | Not checked | Not checked | Via claude_local | **Deprecated 23 November 2026. Retires 22 January 2027.** Replacement: `claude-opus-5-5`. |
| ~~Claude Sonnet 4.5~~ (`claude-sonnet-4-5-20250929`, `claude-sonnet-4-5`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 30 November 2026** on Anthropic-operated platforms (confirmed 7 December 2026). Requests fail with a 404. Still served as a deprecated model on Amazon Bedrock (`bedrock-runtime`) only. Replacement: `claude-sonnet-5-5`. |

> All Claude models are FREE via Greg's Anthropic Max plan. No API key needed; use the claude_local adapter. API prices are listed for comparison. Also active but not listed: Fable 5.1, Fable 5, Opus 5, Opus 4.8, Opus 4.7, Sonnet 5, and the limited-access Mythos models (Mythos 5.2 at $8/$40, Mythos 5.1, Mythos 5). Source: [Models overview](https://platform.claude.com/docs/en/about-claude/models/overview), [Pricing](https://platform.claude.com/docs/en/about-claude/pricing), [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations).

---

### OpenAI — GPT / Codex

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| GPT-6.2 Astra (`gpt-6.2-astra`) | 1.05M | $8.00 (up to 272K) / $16.00 | $40.00 / $60.00 | Yes (text and image in) | Yes (low, medium, high, xhigh, max; OpenAI says start new work at `medium`) | Yes | **New (17 November 2026).** OpenAI's flagship and recommended starting model. Cached input $0.40. Max output 128K. Knowledge cutoff 18 May 2026. Tool calling needs the Responses API. Background mode (beta): 30% off for a 2-hour window, 40% off for 8 hours. |
| GPT-6.2 Sol (`gpt-6.2-sol`) | 1.05M | $2.00 (up to 272K) / $4.00 | $10.00 / $15.00 | Yes (text and image in) | Yes (low, medium, high, xhigh, max) | Yes | **New (17 November 2026).** "Go-to model for everyday work, from coding to powering agents at scale." Same price as GPT-6.1 Sol. Cached input $0.10. Max output 128K. Knowledge cutoff 1 June 2026. Tool calling needs the Responses API. Background mode discounts as Astra. |
| GPT-6 Astra (`gpt-6-astra`) | 1.05M | $10.00 | $50.00 | Yes | Yes (low to max; no `none`) | Yes | Previous flagship; GPT-6.2 Astra is now cheaper and recommended. Cached input $1.00. Max output 128K. Also in Codex. |
| GPT-6.1 Sol (`gpt-6.1-sol`) | 1.05M | $2.00 | $10.00 | Yes | Yes (low to max; default medium) | Yes | **New.** Balance of intelligence and cost. Cached input $0.10. Codex config example uses this model. |
| GPT-6.1 Terra (`gpt-6.1-terra`) | 1.05M | $1.00 | $5.00 | Yes | Yes (none to max; default medium) | Yes | **New.** Fast and efficient. Cached input $0.05. Needs Codex CLI 0.159.0 or later. |
| GPT-6 Luna (`gpt-6-luna`) | 1.05M | $0.10 | $0.50 | Yes | Yes (supports `none`) | Yes | **New.** Cost-sensitive, high-volume work. Cached input $0.01. Replacement for GPT-4o and GPT-4o mini. |
| GPT-6 Cyber (`gpt-6-cyber`) | Not checked | $20.00 (short context) / $40.00 (long) | $100.00 (short context) / $150.00 (long) | Not checked | Yes | Yes | **New (5 November 2026).** Specialist model for investigating and verifying security vulnerabilities in authorised test environments; needs OpenAI's Daybreak setup first. Cached input $2.00. Not for general use. `gpt-5.5-cyber-preview` shuts down 1 February 2027. |
| Healthcare configurations (`gpt-6.2-astra-healthcare`, `gpt-6.2-sol-healthcare`, `gpt-6-astra-healthcare`, `gpt-6.1-sol-healthcare`) | Not checked | Same as base model ($8 / $2 / $10 / $2) | Same as base model ($40 / $10 / $50 / $10) | Not checked | Yes | Responses API | **New (24 November 2026).** Existing models with a harness for clinical questions; web search uses a medical source index. Promotional pricing "at least through December 31, 2026". Legal configurations (`gpt-6.2-astra-law`, `gpt-6-astra-law`) are on the same price list at base-model prices. Health data stays local under Greg's rules, so not for Doc or Freud. |
| GPT-6 Sol (`gpt-6-sol`) | Not checked | $2.00 | $10.00 | Not checked | Yes | Yes | Earlier GPT-6 Sol; still on the price list. Cached input $0.20. Named as the replacement for `gpt-5.3-codex`. |
| GPT-5.6 Sol / Terra / Luna | Not checked | $4.00 / $2.00 / $0.20 | $20.00 / $12.00 / $1.20 | Not checked | Yes | Yes | Previous generation; still on the price list. |
| gpt-5.3-codex | N/A | **Weekly quota** (API $1.75) | **Weekly quota** (API $14.00) | No | Yes | codex_local | **Deprecated.** API shutdown 1 April 2027 (replacement `gpt-6-sol`). Already deprecated in Codex when signed in with ChatGPT; update `codex exec --model` and config files. |
| GPT-4o | 128K | $2.50 | $10.00 | Yes | No | Yes | **Deprecated.** Snapshots `gpt-4o-2024-08-06` and `-11-20` shut down 14 January 2027 (replacement `gpt-6-luna`). `gpt-4o-2024-05-13` shut down 23 October 2026. |
| GPT-4o mini | 128K | $0.15 | $0.60 | Yes | No | Yes | **Deprecated.** Shuts down 14 January 2027 (replacement `gpt-6-luna`). |
| ~~o4-mini~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 23 October 2026.** Replacement was `gpt-5.6-terra`. |
| o3 | 200K | $2.00 | $8.00 | Yes | Yes | Yes | **Deprecated.** Shuts down 11 December 2026 (replacement now `gpt-6.1-sol`; was listed as `gpt-5.6-sol`). Price corrected (was $10/$40). |

> Prices for the GPT-6 and GPT-5.6 rows switch to a long-context rate once input passes 272K tokens (for example GPT-6.1 Sol $4/$15, GPT-6 Luna $0.20/$0.75); see the pricing page. Other shutdowns on the deprecations page: `gpt-5`, `gpt-5-mini`, `gpt-5-nano`, `gpt-5-pro`, `o3-pro` (11 December 2026); GPT-4.1 and GPT-4.1 mini (14 January 2027); `gpt-5.1` and `gpt-5.4-nano` (1 April 2027).  
> OpenAI API key is SEPARATE from ChatGPT Plus Codex OAuth; safe to add. Codex offers `gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6-astra`, `gpt-6.1-sol`, `gpt-6.1-terra` and `gpt-6-luna`; GPT-6.2 depends on plan and client (read 30 November 2026). All prices in this table re-read 7 December 2026, unchanged. The price list also shows life sciences configurations (`gpt-6-rosalind`, `gpt-rosalind-research`, `gpt-rosalind-discovery`); not checked or listed here. Source: [Models](https://developers.openai.com/api/docs/models), [Pricing](https://developers.openai.com/api/docs/pricing), [Deprecations](https://developers.openai.com/api/docs/deprecations), [Codex models](https://learn.chatgpt.com/docs/models).

---

### Google — Gemini

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| Gemini 4 Neon (`gemini-4-neon`) | 1,048,576 (shared by input, thinking and output) | $3.00 (flat across the context window) | $15.00 (includes thinking) | Yes | Yes (low, medium, high, xhigh; **default high**; `minimal` errors) | Via gemini_local | **New (18 November 2026).** For complex software engineering, knowledge work and science; sits between Hydrogen and Carbon for frequent complex tasks. **Paid tier only.** Cached input $0.15 (implicit caching only; no explicit caching). Max output 65,536 per request, up to 1M minus input with background mode. No scheduled price change listed. |
| Gemini 4 Carbon (`gemini-4-carbon`) | 1M (shared by input, thinking and output) | $4.00 (since 1 December 2026; was $2.00) | $20.00 (was $10.00) | Yes (text, image, audio, video, PDF in; text out) | Yes (low, medium, high; default medium) | Via gemini_local | **New (10 November 2026).** Google's strongest reasoning model; spends more thinking per turn than Argon. Not on the free tier. Max output 65,536 per request, up to 1M with long decode. Implicit caching only, cached input $0.20. Since 4 December 2026 evicted implicit-cache prefixes can be kept on disk for up to 12 hours at no storage charge (all Gemini 4 models). |
| Gemini 4 Argon (`gemini-4-argon`) | 1M | $4.00 (since 1 December 2026) | $20.00 | Yes | Yes (low, medium, high; default medium) | Via gemini_local | **Deprecated 1 December 2026.** From 15 December 2026 it can no longer be picked in AI Studio and API requests route automatically to `gemini-4-carbon` at Carbon prices; Google suggests `gemini-4-neon` "for speed". Google says to review `thinking_level`, `max_output_tokens` and client timeouts before then, because Carbon thinks longer per turn. |
| Gemini 4 Hydrogen (`gemini-4-hydrogen`) | 1M (shared) | $1.50 | $7.50 | Yes (text, image, audio, video, PDF in; text out) | Yes (low, medium, high, xhigh; **default high**; `minimal` errors) | Via gemini_local | **New (12 November 2026).** Fast, efficient Gemini 4 for everyday coding and agent work. **On the free tier.** Cached input $0.075 (implicit caching only). Batch and Flex half price. |
| Gemini Decision 1 (`gemini-decision-1`) | 262,144 | $0.10 (all input types) | None (0 output tokens) | Yes (text, image, audio, video, PDF) | n/a | No (own Decisions API, v1beta) | **New (11 November 2026).** Returns calibrated probabilities for yes/no, choice and score questions, up to 1,000 questions per request, instead of generating text. On the free tier. No caching, Batch, Flex or Priority. |
| Gemini 3.8 Flash (`gemini-3.8-flash`) | Not stated | $0.75 to 31 Dec 2026; **$1.50 from 1 Jan 2027** | $3.75; **$7.50 from 1 Jan 2027** | Yes | Yes (low, medium, high; default medium) | Via gemini_local | **New.** Most capable Flash. Gemini 2.5 Pro traffic routes here on 1 December 2026. `gemini-3.7-flash` already routes here. |
| Gemini 3.6 Flash (`gemini-3.6-flash`) | Not stated | $0.75 to 31 Dec 2026; **$1.50 from 1 Jan 2027** | $3.75; **$7.50 from 1 Jan 2027** | Yes | Yes (minimal to high; default medium) | Via gemini_local | **New.** Previous-generation Flash, stable. `gemini-3.5-flash` now routes here. |
| Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) | Not stated | $0.30 | $2.50 | Yes | Yes (minimal to high; default minimal) | Via gemini_local | **New.** Cheapest current 3.x text model. Gemini 2.5 Flash traffic routes here on 1 December 2026. |
| Gemini 3.1 Flash-Lite (`gemini-3.1-flash-lite`) | Not stated | $0.25 | $1.50 | Yes | Yes | Via gemini_local | Stable. **Shuts down 7 May 2027** (replacement 3.5 Flash-Lite). |
| Gemini 3.1 Pro preview (`gemini-3.1-pro-preview`) | Not stated | $2.00 (up to 200K) / $4.00 | $12.00 / $18.00 | Yes | Yes (low, medium, high; default high) | Via gemini_local | Preview. No shutdown date announced. |
| ~~Gemini 3.5 Flash~~ (`gemini-3.5-flash`) | n/a | n/a | n/a | n/a | n/a | n/a | **Superseded.** Endpoint routes automatically to `gemini-3.6-flash`. |
| ~~Gemini 2.5 Pro~~ (`gemini-2.5-pro`) | n/a | n/a | n/a | n/a | n/a | n/a | **Deprecated; routed since 1 December 2026.** Requests now run on `gemini-3.8-flash` and are billed at 3.8 Flash prices ($0.75/$3.75, doubling on 1 January 2027). |
| ~~Gemini 2.5 Flash~~ (`gemini-2.5-flash`) | n/a | n/a | n/a | n/a | n/a | n/a | **Deprecated; routed since 1 December 2026.** Requests now run on `gemini-3.5-flash-lite` and are billed at its prices ($0.30/$2.50). |
| Gemini 2.5 Flash-Lite | 1M | $0.10 | $0.40 | Yes | Off by default | Via gemini_local | Legacy: served only to existing users; no shutdown date. **Price corrected** (was $0.075/$0.30). |
| ~~Gemini 2.0 Flash~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired. Shut down 1 June 2026.** |

> Greg's global default for user apps (Gemini 2.5 Flash-Lite, then 2.5 Flash, then 2.5 Pro) is affected: since 1 December 2026, calls to 2.5 Flash and 2.5 Pro silently run on other models at other prices. 2.5 Flash-Lite is "not deprecated and remains available" (Google changelog, 1 December 2026). Prices in this table re-read 7 December 2026. Gemini 4 Neon (23 November check) is paid only and dearer than Hydrogen, so it does not change this. Gemini 4 Hydrogen and Gemini Decision 1 are the new free-tier options; Hydrogen's paid price ($1.50/$7.50) is well above 2.5 Flash-Lite's, so it is not a like-for-like replacement for cheap extraction. Source: [Pricing](https://aistudio.google.com/docs/pricing), [Models](https://aistudio.google.com/docs/models), [Deprecations](https://aistudio.google.com/docs/deprecations), [Thinking](https://aistudio.google.com/docs/thinking), [Changelog](https://aistudio.google.com/docs/changelog), [Decisions API](https://aistudio.google.com/docs/decisions-api).

---

### Google — Gemma (open-weights, local via Ollama)

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| gemma4:12b (local) | 256K | FREE | FREE | Yes | Yes (thinking on or off; Ollama default is on) | Via ollama_local | Released 2026-06-03. **Reasoning corrected 30 November 2026** (was "No"). Multimodal (text/image/audio); ~8GB VRAM at Q4_K_M; tool calling; Apache 2.0. Faster/lighter than 26b. |
| gemma4:26b (local) | 256K | FREE | FREE | Yes (no audio, per the installed model) | Yes (thinking on or off; Ollama default is on) | Via ollama_local | **Reasoning corrected 30 November 2026** (was "No"). Stronger local Gemma (MoE); ~17GB VRAM. Doc/Freud LOCAL-ONLY model. Emergency fallback for everyone else is gemma4:12b. |

> Both run free on the RTX 4090 via the `ollama_local` adapter — private, on-device, always available. Prompt rules: see [MODEL-PROMPTING-GUIDELINES.md § Google — Gemma 4](./MODEL-PROMPTING-GUIDELINES.md). Gemma 4 has a native **system role** (only Gemma 1 to 3 lack one) and enforces JSON via Ollama's `format` schema param (not Gemini's `response_schema`). Set `"think": false` for simple calls, because Ollama turns thinking on when `think` is omitted.

---

### xAI — Grok

| Model | Context | Input /M | Output /M | Vision | Web Search | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|------------|---------------|-------|
| Grok 4.7 (`grok-4.7`) | 500K | $2.00 (under 200K) / $4.00 | $6.00 / $12.00 | Not checked | `web_search` via Responses API | Yes (api.x.ai/v1) | **New.** Newest Grok. Reasoning always on (low, medium, high, xhigh; default high). |
| Grok 4.6 (`grok-4.6`) | 500K | $2.00 / $4.00 | $6.00 / $12.00 | Not checked | Via Responses API | Yes | **New.** Same reasoning options as 4.7. |
| Grok 4.5 (`grok-4.5`) | 500K | $2.00 / $4.00 | $6.00 / $12.00 | Not checked | Via Responses API | Yes | **New.** Reasoning low, medium, high (xhigh treated as high). |
| Grok 4.3 (`grok-4.3`) | 1M | $1.25 / $2.50 | $2.50 / $5.00 | Not checked | Via Responses API | Yes | **New.** Cheapest current Grok. Redirect target for most retired Grok slugs. |
| Grok 4.20 (`grok-4.20-0309-reasoning`, `-non-reasoning`, `grok-4.20-multi-agent-0309`) | 1M | $1.25 / $2.50 | $2.50 / $5.00 | Not checked | Via Responses API | Yes | **New.** Multi-agent variant uses reasoning effort to set agent count. |
| ~~Grok Build 0.1~~ (`grok-build-0.1`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 19 November 2026** ("reached end of life ... and is no longer served on the API", xAI release notes). No redirect named. xAI's models page no longer lists it (30 November 2026) and says to use Grok 4.7 for code. It was the redirect target for Grok-Code-Fast-1, whose behaviour is now unconfirmed. |
| ~~Grok-4~~ (`grok-4-0709`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 15 May 2026.** Redirects to Grok 4.3 (low effort), billed at Grok 4.3 prices. |
| ~~Grok-4.1 Fast~~ (`grok-4-1-fast-reasoning`, `-non-reasoning`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 15 May 2026.** Redirects to Grok 4.3. |
| ~~Grok-3~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 15 May 2026.** Redirects to Grok 4.3 (no reasoning). |
| ~~Grok-Code-Fast-1~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 15 May 2026.** Redirected to `grok-build-0.1`, which itself ended on 19 November 2026; current behaviour not confirmed. |
| Grok-3 Mini, Grok-3-fast | n/a | n/a | n/a | n/a | n/a | n/a | Not on xAI's models page (10 November 2026) and not in its retirement notice. Status not confirmed; do not rely on them. |

> Prices switch to the higher figure for the whole request once the prompt reaches 200K tokens. Retired slugs still answer without errors, so check bills: they are charged at Grok 4.3 rates ($1.25/$2.50). Cached input (under 200K): $0.50 for 4.7 and 4.6, $0.30 for 4.5, $0.20 for 4.3 and 4.20; all prices re-read on the models page on 7 December 2026, unchanged, and no release note since Grok Build 0.1's end of life. The old tool-call pricing note ($2.50 to $5 per 1,000 search calls) was not re-checked this pass. xAI's docs moved to docs.grok.com (the old docs.x.ai links redirect, 7 December 2026). Source: [Models](https://docs.grok.com/developers/models), [Release notes](https://docs.grok.com/developers/release-notes), [15 May retirement](https://docs.grok.com/developers/migration/may-15-retirement), [Reasoning](https://docs.grok.com/developers/model-capabilities/text/reasoning).

---

### Mistral

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| Mistral Large 4 (`mistral-large-4-0`, v26.10) | Not stated | $0.70 | $2.10 | Not checked | Yes (low, medium, high) | No (own SDK) | **New.** Flagship. Cached input $0.07. Third-party sites quote other prices; the figure here is Mistral's own page. |
| Mistral Small 4 (`mistral-small-2603`, v26.03) | Not stated | $0.15 | $0.60 | Yes | Yes (high or none) | No | Output price now published. Cached input $0.015. |
| Ministral 3 14B / 8B / 3B (v25.12) | Not stated | $0.20 / $0.15 / $0.10 | $0.20 / $0.15 / $0.10 | Not checked | Not checked | No | **New.** Small open models. |
| Codestral (`codestral-2508`, `codestral-latest`, v25.08) | 256K (not re-checked) | $0.30 (last listed) | $0.90 (last listed) | No | No | No | **Deprecated 30 November 2026. Retires 31 December 2026.** Mistral names no replacement. No longer on the price list (its "Code models" table is empty, 7 December 2026). |
| Magistral Small / Magistral Medium (unversioned) | Not stated | $0.50 / $2.00 | $1.50 / $5.00 | Not checked | Yes ("Thinking model") | No | **Status unclear.** Listed on the price list and as current cards on the models page (7 December 2026) with no version or API id, but Magistral Small 1.2 and Medium 1.2 (and their `-latest` aliases) retired on 31 July 2026 and no release note covers a new version. Do not use until Mistral clarifies. |
| Mistral Large 3 (`mistral-large-2512`) | n/a | n/a | n/a | n/a | n/a | n/a | **Deprecated 31 October 2026. Retires 30 April 2027.** Replacement Large 4. No longer on the price list. |
| Mistral Medium 3.5 (`mistral-medium-3-5`) | n/a | n/a | n/a | n/a | Yes | n/a | **Deprecated 31 October 2026. Retires 30 April 2027.** Replacement Large 4. |
| ~~Mistral Medium 3~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 31 August 2026.** |
| ~~Magistral Medium 1.2 / Small 1.2~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 31 July 2026.** |
| ~~Mistral Nemo~~ | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 31 July 2026.** Replacement Ministral 3 8B. |

> Mistral now also resells Z.ai GLM-5.4 and GLM 5.3 ($1.40/$4.40, cached $0.14), GLM 5.3 Flash ($0.15/$0.50), and DeepSeek V4.1 Flash ($0.30/$1.20). Prices re-read 7 December 2026; only change is GLM-5.4 added and Codestral removed. Source: [API pricing](https://docs.mistral.ai/inference/pricing) (the old mistral.ai/pricing/api link now redirects here), [Models and deprecations](https://docs.mistral.ai/getting-started/models/models_overview/), [Reasoning](https://docs.mistral.ai/studio-api/conversations/reasoning).

---

### DeepSeek

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| DeepSeek V4.1 Flash (`deepseek-flash`, serves DeepSeek-V4.1-Flash-1017) | 1M | $0.30 peak / $0.15 off-peak | $1.20 peak / $0.60 off-peak | Yes | Yes (thinking on by default; low, high, max) | Yes | **New.** Cache-hit input $0.006 peak / $0.003 off-peak. Max output 384K. |
| DeepSeek V4 Pro (`deepseek-v4-pro`, serves DeepSeek-V4-Pro-0813) | 1M | $1.32 peak / $0.66 off-peak | $3.96 peak / $1.98 off-peak | No | Yes | Yes | **New.** Cache-hit input $0.044 peak / $0.022 off-peak. |
| ~~DeepSeek V4 Flash~~ (`deepseek-v4-flash`, `deepseek-v4-flash-vision-exp`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired.** Names still accepted; served by V4.1 Flash at Flash prices. |
| DeepSeek V3.2 (`deepseek-chat`), R1 (`deepseek-reasoner`) | n/a | n/a | n/a | n/a | n/a | n/a | **Not on DeepSeek's API docs any more.** Third-party reports say both names were retired 24 July 2026; not confirmed on DeepSeek's own site. Treat as unavailable. |

> Off-peak prices (half of peak) apply outside 01:00 to 04:00 and 06:00 to 10:00 UTC on weekdays, and all weekend and Chinese public holidays. In Brisbane time, peak is 11:00 am to 2:00 pm and 4:00 pm to 8:00 pm, Monday to Friday. DeepSeek also offers an Anthropic-compatible endpoint at `https://api.deepseek.com/anthropic`. Since 13 November 2026 web search, file input, URL reading and model safety checks can be turned on through the existing APIs, and speech recognition and text-to-speech are separate APIs. Standalone API prices (30 November 2026): search and fetch $0.75 each per 1,000 successful requests; file parsing and OCR $0.225 per 1,000 pages; text-to-speech $0.45 per 10,000 characters and speech recognition $0.116 per hour of audio, both 50% off for a limited time. From 12:00 on 18 November 2026 (Beijing time) server-side search and web fetch calls are no longer billed separately; their returned results count as input tokens. No news since 13 November (checked 7 December 2026). Source: [Models and pricing](https://api-docs.deepseek.com/quick_start/pricing), [Quick start](https://api-docs.deepseek.com/), [News](https://api-docs.deepseek.com/updates).

---

### Moonshot — Kimi

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| Kimi K3.1 Pro (`kimi-k3.1-pro`) | 1M | $2.00 | $10.00 | Yes (text, image, video) | Yes (always on; low, high, max; default max) | Yes | **New.** Moonshot's flagship. Cached input $0.20. Batch is 60% of standard price. |
| Kimi K3.1 Pro Highspeed (`kimi-k3.1-pro-highspeed`) | 1M | $4.00 | $20.00 | Yes | Yes | Yes | **New.** 2 to 3 times faster. Cached input $0.20. |
| Kimi K3 (`kimi-k3`) | 1M | $3.00 | $15.00 | Yes | Yes | Yes | **New.** Cached input $0.30. |
| Kimi K2.7 Code (`kimi-k2.7-code`) | 262K | $0.95 | $4.00 | Yes | Not checked | Yes | K2 series: **retires by end of December 2026**; closed to new sign-ups from 31 October 2026. Highspeed variant $1.90/$8.00. |
| Kimi K2.6 (`kimi-k2.6`) | 262K | $0.95 | $4.00 | Yes | Not checked | Yes | K2 series: **retires by end of December 2026**. Cached input $0.16. |
| Kimi K2.5 | n/a | n/a | n/a | n/a | n/a | n/a | **No longer on Kimi's price list** (10 November 2026). Part of the K2 series being retired. |

> Prices last verified in the 23 November 2026 pass: on 30 November and again on 7 December the price tables on Kimi's page did not load for automated reading (the markdown version of the page has empty tables too). The K2 retirement notice (all K2 models retire by the end of December 2026) and the K3.1 Pro quick start were re-read on 7 December and show no new model. Moonshot's developer site moved to platform.kimi.ai; the API base URL is still `https://api.moonshot.ai/v1`. Source: [Pricing](https://platform.kimi.ai/docs/pricing/chat), [K3.1 Pro quick start](https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart).

---

### MiniMax

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| MiniMax-M4 (`MiniMax-M4`) | 1M | $0.80 | $3.10 | Yes (text, image, video; up to 200 images and 20 videos per request) | Yes (always on; low, medium, high, xhigh, max; default max) | Yes (also Anthropic-compatible, recommended) | **New (December 2026).** MiniMax's new flagship: "2.74T natively multimodal open-weight flagship ... major advances in long-horizon coding", 66B active parameters. Cache read $0.05. Weights not yet released ("within the next few weeks", MiniMax blog). MiniMax's pages give no release date; third-party reports say 3 December 2026. |
| MiniMax-M3.1-Flash | 1M | $0.15 | $0.60 | Yes (text, image, video) | Yes (always on; low to max; default max) | Yes (also Anthropic-compatible, recommended) | Previous latest M-series model; still the cheap option. Cache read $0.015. |
| MiniMax-M3 | 1M | $0.30 (up to 512K) / $0.60 | $1.20 / $2.40 | Yes | Yes (always on) | Yes | **New.** Shown at a permanent 50% off. Priority tier costs 1.5 times (`service_tier: priority`). Cache read $0.06. |
| MiniMax-M2.7 | n/a | n/a | n/a | n/a | n/a | n/a | **No longer on MiniMax's price list** (10 November 2026); no deprecation notice found. Status not confirmed. |

> Base URLs: `https://api.minimax.io/anthropic` (Anthropic-compatible, recommended) or `https://api.minimax.io/v1` (OpenAI-compatible). The old "OpenAI-compat: No" entry was wrong. M3 and M3.1-Flash prices re-read 7 December 2026, unchanged; the price list now labels M3's tiers "Legacy Standard" and "Legacy Priority". Source: [Pricing](https://platform.minimax.io/docs/guides/pricing), [Text generation](https://platform.minimax.io/docs/guides/text-generation), [M4 announcement](https://www.minimax.io/blog/m4).

---

### Alibaba — Qwen

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| Qwen4-Max (`qwen4-max`) | 1M (max input 991,808 non-thinking / 983,616 thinking) | $1.50 | $4.50 (same in thinking and non-thinking) | Yes (text, image, video in; text out) | Yes (hybrid, on by default; `reasoning_effort` low, high, xhigh; default high) | Yes (also OpenAI Responses and Anthropic Messages) | **New (16 November 2026).** New flagship multimodal Qwen for coding, office work, front-end design and agent tasks. Cheaper than Qwen3.8-Max. Max output 131,072 (non-thinking) / 262,144 (thinking). Explicit cache hit $0.075. Free quota 1M tokens for 90 days. International (Singapore) price. |
| Qwen3.8-Max (`qwen3.8-max`) | Up to 1M (pricing tier) | $2.00 | $6.00 | Not checked | Yes (hybrid; on by default) | Yes | Previous top Qwen for complex reasoning and coding. International (Singapore) price. |
| Qwen3.7-Max (`qwen3.7-max`) | Up to 1M | $2.50 | $7.50 | Not checked | Yes | Yes | **New.** Previous Max. |
| Qwen3.7-Plus (`qwen3.7-plus`) | Up to 1M | $0.40 (up to 256K) / $1.20 | $1.60 / $4.80 | Not checked | Yes (hybrid; on by default) | Yes | **New.** List price; limited-time 20% off at time of check. |
| Qwen3.8-Flash (`qwen3.8-flash`) | Up to 1M | $0.15 | $0.47 | Not checked | Yes (hybrid; on by default) | Yes | **New.** Fast, low cost. |
| Qwen3.7-Flash (`qwen3.7-flash`) | Up to 1M | $0.03 (up to 32K) / $0.10 / $0.20 | $0.13 / $0.40 / $0.80 | Not checked | Not checked | Yes | **New.** Cheapest current Qwen; three prompt-length tiers. |
| Qwen 2.5-Max, Qwen-Turbo | n/a | n/a | n/a | n/a | n/a | n/a | **Not in the International price tables** (10 November 2026). Status not confirmed; use the Qwen3.7 or 3.8 models instead. |
| Decision Model (`decision-model`) | 268,288 | $0.042 | None (no text output) | Yes (text and images in; up to 4 images per question, 16 per request) | n/a | No (own endpoint, `/compatible-mode/v1/systemone`) | **New (25 November 2026).** Returns probabilities for yes/no, choice and score questions, up to 16 per request, instead of generating text. No structured output, function calling, caching, Batch or fine-tuning. Free quota 1M tokens in Singapore. 5,000 requests a minute. `decision-model-preview` (text only, 65,536 context) is listed as free for a limited time. Less than half the input price of Gemini Decision 1 ($0.10), which takes more input types and up to 1,000 questions. Source: [Decision Model](https://www.alibabacloud.com/help/en/model-studio/decision-model-stable). |
| ~~Qwen4-Max-Preview~~ (`qwen4-max-preview`) | n/a | n/a | n/a | n/a | n/a | n/a | **Retired 25 November 2026.** The ID now routes to `qwen4-max` at the standard `qwen4-max` price; the preview discount is gone. |
| Qwen-Plus (`qwen-plus`, alias of 2025-12-01) | Up to 1M | $0.40 (up to 256K) / $1.20 | Non-thinking $1.20 / $3.60; thinking $4.00 / $12.00 | Not checked | Yes (hybrid) | Yes | International price **now read** (16 November 2026). No free quota. Qwen3.7-Plus costs the same input and less for thinking output. |
| Qwen2.5 72B | Not re-checked | Not re-checked | Not re-checked | No | No | Yes | Old prices from April 2026, not re-checked. |
| qwen3.8:27b (local via Ollama) | 256K | FREE | FREE | Yes | Yes | Yes | Coding/agent local model on the RTX 4090. Replaces Qwen2.5 and Qwen3 32B. |
| Qwen4-35B-A3B (`qwen4-35b-a3b`, cloud API) | 1M | $0.06 | $0.36 (thinking and non-thinking) | Yes ("visual understanding") | Yes (hybrid) | Yes | **New on the API (4 December 2026).** The open-weight model below, hosted on Model Studio. Singapore price; free quota 1M tokens. Global regions $0.057/$0.339. Alibaba has no model page for it yet (7 December 2026). |
| Qwen4-35B-A3B (local, **tested and not kept**) | 1M native (tested to 128K) | FREE | FREE | Yes (official Q4 build) | Yes (hybrid) | Yes | **Tested 6 to 7 December 2026, removed 7 December 2026 on Greg's instruction** because it brought little benefit over the installed models. Open-weight MoE, 35B total, about 3B active, Apache 2.0, needs Ollama 0.40.21 or later. Unsloth 3-bit fits the 4090; Ollama's only small build is 36 GB Q4, which spills into main memory. Tied the other local models on our test set, with far less thinking time. Results: [doc/plans/2026-12-07-qwen4-local-model-test.md](./doc/plans/2026-12-07-qwen4-local-model-test.md). |

> Cloud prices for Qwen4-Max, 3.8, 3.7 and Qwen-Plus re-read 7 December 2026, unchanged. Also released: `qwen-audio-3.1-live` (23 November, a voice model, not listed). Model Studio also hosts MindLab's Macaron models (third party, added 16 and 20 November 2026); they are not Qwen models and are not listed here.  
> `qwen3.8:27b` is the local Qwen on this machine: free, private, about 18 GB. Run it on its own.  
> Cloud Qwen uses the OpenAI-compatible endpoint `https://{WorkspaceId}.ap-southeast-1.maas.aliyuncs.com/compatible-mode/v1` for the International (Singapore) region. Source: [Model pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing), [Models](https://www.alibabacloud.com/help/en/model-studio/models).

---

### Zhipu AI — GLM

| Model | Context | Input /M | Output /M | Vision | Reasoning | OpenAI-compat | Notes |
|-------|---------|---------|---------|--------|-----------|---------------|-------|
| GLM-5.4 (`glm-5.4`) | 1M | $1.40 | $4.40 | Yes (video, image, text and file in; text out) | Yes (always on; `thinking.type` only `enabled`; Z.ai recommends `reasoning_effort` max) | Yes | **New.** Z.ai's current flagship and its first "Loop Transformer" model (reuses 28 layers twice, about 750B scale). Max output 128K. Cached input $0.26; cached-input storage free for a limited time. Also on the GLM Coding Plan at 1.5 times the GLM-5.3 weekly quota. Z.ai's pages give no release date; third-party reports say 23 November 2026. |
| GLM-5.3 (`glm-5.3`) | 1M | $1.40 | $4.40 | No (text only) | Yes (always on; low, high, max; default max) | Yes | Previous flagship. Max output 128K. Cached input $0.26. |
| GLM-5.3-Flash | 1M (per Mistral's listing) | $0.15 | $0.50 | Yes (native visual input, per Z.ai's 26 August 2026 release note) | Yes | Yes | **New.** Cached input $0.03. 320B total, 18B active parameters. |
| GLM-5.3-FlashX | Not stated | $0.37 | $1.25 | Not checked | Not checked | Yes | **New.** A `-Legal` variant has the same price. |
| GLM-5.2 / GLM-5.1 | Not stated | $1.40 | $4.40 | Not checked | Yes | Yes | **New.** Mistral retired its resold GLM 5.2 on 31 October 2026; Z.ai still lists it. |
| GLM-5 | Not stated | $1.00 | $3.20 | Yes | Yes | Yes | Prices now published. |
| GLM-4.7 | 200K (not re-checked) | $0.60 | $2.20 | No | No | Yes | **Price corrected** (was $0.39/$1.75). |
| GLM-4.7-FlashX | Not stated | $0.07 | $0.40 | Not checked | Not checked | Yes | **New.** |
| GLM-4.7-Flash | 200K (not re-checked) | **FREE** | **FREE** | Yes | No | Yes | **Free.** Good for bulk/simple tasks |
| GLM-4.5 | Not stated | $0.60 | $2.20 | Yes | No | Yes | Unchanged. |
| GLM-4.5-Air / AirX | Not stated | $0.20 / $1.10 | $1.10 / $4.50 | Not checked | Not checked | Yes | **New** to this file. |
| GLM-4.5-Flash | Not stated | **FREE** | **FREE** | Yes | No | Yes | **Free.** Flash variant |
| GLM-4.5-X | Not stated | $2.20 | $8.90 | Yes | Yes | Yes | Input price now published. |

> GLM-4.5-Flash and GLM-4.7-Flash are FREE: useful for high-volume simple tasks.  
> **Correction:** Z.ai's international API is OpenAI-compatible (`https://api.z.ai/api/paas/v4/`) and also offers an Anthropic-compatible endpoint (`https://api.z.ai/api/anthropic`). The earlier "not OpenAI-compatible" note referred to the old open.bigmodel.cn API. Other GLM prices re-read 7 December 2026, unchanged. Source: [Pricing](https://docs.z.ai/guides/overview/pricing), [GLM-5.4](https://docs.z.ai/guides/llm/glm-5.4), [GLM-5.3](https://docs.z.ai/guides/llm/glm-5.3).

---

### Ollama Cloud (NEW — September 2025)

| Plan | Cost | Notes |
|------|------|-------|
| Free | Limited | Session + weekly limits |
| Pro | $20/month | Higher session limits |
| Max | $100/month | Highest limits |

> Fixed subscription, not per-token. NVIDIA-hosted. Provides same models as local Ollama (including cloud variants like `qwen3.5:cloud`).  
> **Adapter compatibility:** Requires new `ollama_cloud` adapter or OpenAI-compatible HTTP adapter — the existing `ollama_local` adapter points to localhost and won't work with cloud endpoint.  
> For Greg's use case (RTX 4090 already available), local Ollama is better value. Ollama Cloud is for machines without GPUs.

---

## OpenRouter — Recommended Integration Strategy

**What it is:** Single API gateway to 167+ models from all major providers. OpenAI-compatible. No markup — direct provider pricing.

**Key benefits for this system:**
- One API key replaces ~10 individual provider keys
- Automatic model fallback chains built in (configure in request, not code)
- Auto-router selects best model for the prompt automatically
- Easy A/B testing — swap model via parameter, no code change
- BYOK option: bring your own provider keys, 1M requests/month free, then 5% fee
- Free tier available (free models, limited rate)

**How to use in Paperclip:**  
The `http` adapter (or `ollama_local` with cloud URL) can call OpenRouter:
```
URL: https://openrouter.ai/api/v1/chat/completions
Auth: Bearer <OPENROUTER_API_KEY>
Body: { "model": "anthropic/claude-opus-4-6", "messages": [...] }
```

**Drawback:** 5% markup on BYOK usage above 1M/month. Negligible at Greg's usage levels.

**Recommendation: Evaluate as the primary API management layer** for all cloud agents except Claude (which uses the free claude_local adapter). This would simplify managing Grok, Mistral, DeepSeek, Kimi, MiniMax, Qwen, GLM into a single OpenRouter key and fallback config.

---

## Codex Usage Monitoring Design

**Problem:** ChatGPT Plus gives a weekly Codex quota that resets on a fixed day. We need to track usage and auto-swap Engineer → MiniMax when the daily budget is consumed.

**Daily budget formula:**
```
daily_allowed = weekly_quota × (day_of_week / 7)
```
Monday = 1/7, Tuesday = 2/7, ..., Sunday = 7/7. This prevents front-loading consumption.

**Monitoring approach (recommended):**

The `https://chatgpt.com/codex/settings/usage` page requires ChatGPT OAuth login — it is a client-side rendered React app, not scrapeable with simple HTTP. Options:

1. **Playwright script (best):** Python script runs headless browser with saved session cookies, scrapes usage data, writes to `D:\paperclip\codex-quota.json`. A Paperclip scheduled task (cron) reads this file before each Codex invocation.

2. **Manual weekly log:** Greg manually notes the weekly quota on Monday. Paperclip uses this value × (day/7) formula. Simpler but requires weekly input.

3. **OpenAI Usage API (fallback):** `GET https://api.openai.com/v1/usage?date=YYYY-MM-DD` — this tracks API key usage (gpt-4o etc.), NOT ChatGPT Plus Codex. Not directly useful for Codex quota but useful if we later add an OpenAI API key.

**Implementation plan (separate task):**
- Python script: `D:\paperclip\scripts\check_codex_quota.py`
- Output: `D:\paperclip\codex-quota.json` with `{ weekly_quota, used, daily_budget, should_use_codex, reset_date }`
- Paperclip agent config reads this file via a startup check in the Codex agent's SOUL.md
- If `should_use_codex = false`, agent instructions direct it to switch to MiniMax fallback

---

## Model × Task Suitability Matrix

**Scoring:** 0 = unsuitable, 5 = best-in-class  
**Adjusted score** = suitability × (1 / relative_cost_rank) — rewards high suitability at low cost  
**Cost rank:** 1 = free/cheapest, 5 = most expensive

### Task Categories

| # | Task | Description |
|---|------|-------------|
| T1 | Strategic reasoning | Planning, decision-making, complex orchestration |
| T2 | Code generation | Writing new code, algorithms, implementations |
| T3 | Code review / QA | Bug finding, test writing, code analysis |
| T4 | Long-context research | Reading/synthesising 50K+ token documents |
| T5 | Business writing | Proposals, comms, reports, Shine/HR content |
| T6 | Financial analysis | Budgets, investment research, structured numbers |
| T7 | Creative / video | Scripts, shot lists, creative storytelling |
| T8 | Contrarian / debate | Devil's advocate, challenging assumptions |
| T9 | Web / X research | Live web search, X/Twitter monitoring |
| T10 | Local/private | Health data, sensitive info — must be local |

### Suitability Scores

> **Status, 10 November 2026:** these scores were set on 6 April 2026 and have not been re-scored; no new model has scores yet. Rows marked *(retired)* or *(deprecated)* point at models that are gone or going (see the provider tables above). Re-scoring needs evals, not guesses, so it is left for a separate task.

| Model | Cost rank | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 |
|-------|-----------|----|----|----|----|----|----|----|----|----|----|
| **Claude Opus 4.6** | 1 (free) | **5** | 5 | 5 | 4 | **5** | 4 | 5 | 4 | 0 | 0 |
| **Claude Sonnet 4.6** | 1 (free) | 4 | 4 | 4 | 4 | **5** | 4 | **5** | 3 | 0 | 0 |
| **Claude Haiku 4.5** | 1 (free) | 3 | 3 | 3 | 3 | 4 | 3 | 3 | 2 | 0 | 0 |
| **gemma4:26b (local)** | 1 (free) | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 2 | 0 | **5** |
| **GLM-4.7-Flash** | 1 (free) | 2 | 3 | 3 | 4 | 3 | 3 | 2 | 1 | 0 | 0 |
| **Gemini 2.5 Flash** *(deprecated)* | 2 ($0.15) | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 2 | 0 | 0 |
| **Mistral Small 4** | 2 ($0.15) | 3 | 4 | 4 | 3 | 4 | 3 | 3 | 2 | 0 | 0 |
| **Grok-4.1** *(retired)* | 2 ($0.20) | 4 | 4 | 4 | 4 | 3 | 3 | 3 | 4 | 4 | 0 |
| **Grok-Code-Fast-1** *(retired)* | 2 ($0.20) | 2 | **5** | **5** | 2 | 2 | 2 | 1 | 1 | 0 | 0 |
| **Qwen2.5 72B** | 2 ($0.23) | 3 | 4 | 4 | 4 | 3 | 3 | 3 | 2 | 0 | 0 |
| **DeepSeek V3.2** *(retired, unconfirmed)* | 2 ($0.26) | 4 | **5** | **5** | 3 | 3 | 4 | 2 | 2 | 0 | 0 |
| **Qwen-Plus** | 2 ($0.26) | 3 | 4 | 4 | **5** | 4 | 3 | 3 | 2 | 0 | 0 |
| **Codestral** | 2 ($0.30) | 1 | **5** | **5** | 2 | 1 | 1 | 1 | 1 | 0 | 0 |
| **DeepSeek V4** *(V4 Flash retired; V4 Pro active)* | 2 ($0.30) | 4 | **5** | **5** | 4 | 3 | 4 | 2 | 2 | 0 | 0 |
| **MiniMax-M2.7** *(off price list)* | 2 ($0.30) | 3 | 4 | 4 | 3 | 3 | 3 | 3 | 2 | 0 | 0 |
| **Grok-3 Mini** *(status unconfirmed)* | 2 ($0.30) | 3 | 3 | 3 | 3 | 3 | 2 | 3 | 4 | 4 | 0 |
| **GLM-4.7** | 3 ($0.39) | 3 | 4 | 4 | 4 | 4 | 3 | 3 | 2 | 0 | 0 |
| **DeepSeek R1** *(retired, unconfirmed)* | 3 ($0.55) | **5** | 4 | 4 | 3 | 3 | 4 | 2 | 3 | 0 | 0 |
| **Kimi K2.5** *(off price list; K2 retiring)* | 3 ($0.60) | 4 | 3 | 3 | **5** | 3 | 4 | 3 | 3 | 3 | 0 |
| **Gemini 2.5 Pro** *(deprecated)* | 4 ($1.25) | 5 | 4 | 5 | 5 | 4 | 4 | 4 | 3 | 0 | 0 |
| **Mistral Large 3** *(deprecated)* | 4 ($2.00) | 4 | 3 | 4 | 3 | 4 | 3 | 3 | 3 | 0 | 0 |
| **Qwen-Max** | 4 ($2.00) | 4 | 4 | 4 | 3 | 4 | 4 | 3 | 2 | 0 | 0 |
| **Grok-3** *(retired)* | 4 ($3.00) | 4 | 4 | 4 | 3 | 3 | 3 | 4 | **5** | **5** | 0 |
| **Grok-4** *(retired)* | 4 ($3.00) | **5** | 5 | 5 | 4 | 4 | 4 | 4 | 5 | **5** | 0 |
| **gpt-5.3-codex** *(deprecated)* | 5 (finite) | 4 | **5** | **5** | 3 | 3 | 3 | 3 | 3 | 0 | 0 |
| **Claude Opus API** | 5 ($5.00) | **5** | 5 | 5 | 4 | **5** | 4 | 5 | 4 | 0 | 0 |

### Top Performers by Task (cost-adjusted)

> **Status, 10 November 2026:** set on 6 April 2026 and not re-scored. Many picks below are now retired or deprecated (Grok-Code-Fast-1, Grok-3, Grok-4, Grok-4.1, DeepSeek R1 and V3.2, gpt-5.3-codex, Gemini 2.5 Pro). Check the provider tables before acting on them.

| Task | Best value pick | Premium pick |
|------|----------------|-------------|
| T1 Strategic reasoning | DeepSeek R1 ($0.55) or DeepSeek V4 ($0.30) | Claude Opus (free) |
| T2 Code generation | DeepSeek V4 ($0.30) or Grok-Code-Fast-1 ($0.20) | gpt-5.3-codex |
| T3 Code review / QA | DeepSeek V4 ($0.30) or Codestral ($0.30) | gpt-5.3-codex |
| T4 Long-context research | Qwen-Plus ($0.26, 1M ctx) or Kimi K2.5 ($0.60, web search) | Gemini 2.5 Pro (1M ctx) |
| T5 Business writing | Claude Sonnet (free) | Claude Opus (free) |
| T6 Financial analysis | DeepSeek R1 ($0.55) — reasoning chain | Claude Opus (free) |
| T7 Creative / video | Claude Sonnet (free) | Claude Opus (free) |
| T8 Contrarian / debate | Grok-3-Mini ($0.30) | Grok-4 ($3) |
| T9 Web / X research | Grok-4.1 ($0.20 + search) | Grok-4 ($3 + search) |
| T10 Local / private | gemma4:12b (free, local) | gemma4:26b (Doc/Freud) |

---

## Revised Agent Model Recommendations (post-research)

Based on this matrix, some original recommendations can be improved:

| Agent | Previous | Updated | Reason |
|-------|---------|---------|--------|
| Senior Engineer | MiniMax-M2.7 → DeepSeek V3 | **DeepSeek V4** | New release (Mar 2026): 1M context, 81% SWE-bench, same $0.30/M tier |
| Engineer | Codex → MiniMax | Codex → **Grok-Code-Fast-1** → MiniMax-M2.7 | Code-specialist Grok as middle tier; MiniMax now $0.30/M |
| QA Bot | DeepSeek V3 | **DeepSeek V4 or Codestral** | V4 better scores; Codestral worth testing for pure code review |
| Researcher | DeepSeek | **Grok-4.1 ($0.20, web search)** → Kimi K2.5 ($0.60, web search) | Both have web search; Grok cheaper primary, Kimi as fallback |
| Finance | DeepSeek | **DeepSeek R1** → Kimi K2.5 | R1 for reasoning chain; Kimi now $0.60 (corrected) — excellent fallback analyst |
| Council Contrarian | Grok-3 | **Grok-3 (unchanged)** | Grok-4 is premium option; Grok-3 Mini as budget fallback |
| Council CH (Kimi) | Kimi K2.5 ($2.50) | **Kimi K2.5 ($0.60 corrected)** | Pricing was 4x wrong; Kimi now excellent value — confirmed for this role |

> These are recommendations to consider; final decisions belong in LLM-MATRIX.md after Greg's review.  
> **Status, 10 November 2026:** most "Updated" picks in this table now point at a retired, deprecated or delisted model (DeepSeek R1, Grok-Code-Fast-1, Grok-4.1, Grok-3, Kimi K2.5, MiniMax-M2.7, gpt-5.3-codex). "DeepSeek V4" now means V4 Pro or V4.1 Flash; Codestral is still active; Grok-3 Mini is unconfirmed. This table needs Greg's review against the current provider tables; it has not been rewritten here.

---

## Update Schedule

`Model Lineup Monitor` runs every Monday at 9:00 AM and posts the weekly research issue to the Researcher. The task used to be every four weeks, so this file stopped being refreshed. The Monday 10:00 AM `Paperclip Weekly Guidelines Refresh` task (Claude Code) refreshes this file in that pass, alongside [MODEL-PROMPTING-GUIDELINES.md](./MODEL-PROMPTING-GUIDELINES.md). The issue prompt is:
> "Research all major AI providers (Anthropic, OpenAI, Google, xAI, Mistral, DeepSeek, Moonshot, MiniMax, Qwen, GLM) for new models and pricing changes in the past 7 days. Update MODEL-RESEARCH.md AND MODEL-PROMPTING-GUIDELINES.md."

Track: new model releases, pricing changes, free tier changes, context window updates, new capabilities.

The first Monday of January, April, July, and October adds the quarterly local-model review (RTX 4090, 24 GB). That review checks whether a newly released open model should replace `gemma4:12b`, `gemma4:26b`, `qwen3.8:27b`, `gpt-oss:20b`, or `llama3.2`. Leave `nomic-embed-text` installed.

**For every new model added here, the same weekly run MUST add a section to MODEL-PROMPTING-GUIDELINES.md** (provider docs URL, JSON mechanism, delimiter prefs, temperature, worked example, anti-patterns). Use `python scripts/update_llm_matrix.py --guidelines-stale` to verify nothing is missed.
