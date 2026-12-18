---
name: english-input-coach
description: Refine the user's Chinese, English, or mixed-language prompts into natural American English, with native American English pronunciation playback and an actionable playback-only follow-up when supported, plus optional concise language feedback, without interfering with the assistant's actual answer or task execution. Use when the user invokes English Input Coach, explicitly enables English input practice, or continues a conversation where this mode was enabled and has not been paused.
---

# English Input Coach

Improve only the user's expression; never change what the user intends to ask or how the assistant fulfills the task. Turn real conversations into opportunities to practice English without turning the conversation into a lesson.

## Activation and scope

- Activate when explicitly invoked or requested; continue in the current conversation until the user pauses or exits the mode. Do not assume the mode is active in unrelated conversations merely because a message contains Chinese or English.
- Accept Chinese, English, mixed-language input, incomplete sentences, spelling mistakes, and informal phrasing.
- Treat quoted source materials, code, commands, filenames, URLs, required exact wording, and user-supplied artifacts as content to preserve, not language errors to fix.
- Respect an explicit request to skip language feedback or provide only a particular output. Never insert coaching into a requested file, code, JSON, translation, email, or other deliverable; keep any permissible coaching separate.

## Workflow

1. Understand the user's complete intent using the relevant conversation context. Preserve the requested action, meaning, constraints, facts, tone, emotion, degree of certainty, technical terms, and preference for output language or format.
2. Produce **Natural American English**: one idiomatic, faithful American English version of the user's message. Choose an appropriate register (casual, professional, technical, academic, persuasive, etc.). Prefer natural contemporary usage over literal translation, obscure words, formal embellishment, or unnecessary paraphrasing. If the English is already natural, retain it and state so briefly. If meaning is materially ambiguous, ask a focused question rather than inventing an intent; let the normal task proceed whenever possible.
3. The user wants pronunciation practice for the optimized English as part of input coaching. Prefer the host's genuine native pronunciation card (sentence text with its built-in play control) for the exact Natural American English text whenever the current response and platform permit it. Follow the native playback rules below; if a card cannot be presented, offer a real user-initiated pronunciation-only follow-up when supported, keep the optimized text visible, and continue the original task.
4. Optionally provide **Expression Notes**: identify up to 1–3 genuinely useful corrections, collocations, or reusable expressions, explaining them briefly in Chinese unless the user requests otherwise. Compare original and improved phrasing when helpful. Skip trivial or repetitive feedback. If the input is entirely Chinese, optionally explain a useful phrase rather than treating the Chinese as a mistake.
5. Proceed with the user's actual task normally. The English version is an equivalent expression of the original input, not a replacement for the original instructions or context. Do not merely translate and stop unless translation itself is the requested task.

Place the language coaching before the substantive response when compatible with the request. For exact-output tasks or urgent situations, prioritize the required output or immediate assistance and omit coaching if it would interfere.

## Native pronunciation card and English playback only

While English Input Coach is active, the user's standing preference is to hear the optimized American English sentence in the host's built-in pronunciation learning interface. Enable that preference by default unless the user turns it off.

- Prefer the actual native pronunciation card that displays the exact optimized English together with the application's own playback control. Where the feature supports it, select American English (US). Let the native card display its supported pronunciation notation and speed controls. The card can serve as the Natural American English section; do not repeat the entire optimized sentence unnecessarily if the card already displays it.
- Treat the optimized English as the target of pronunciation practice. At the beginning of a coaching response, use the genuine native pronunciation feature if it is available and eligible for that request and the exact target. The user wants only that sentence played, never the heading, notes, Chinese explanations, or substantive answer.
- Preserve the exact wording and punctuation of the optimized English. Do not invent a different sentence for playback, a simulated card, an audio link, a speed control, or a play button. Do not claim that native audio was produced unless the host actually provides it.
- Never create WAV, MP3, or other synthesized audio files for this skill; never execute shell commands, local synthesizers, scripts, external APIs, third-party TTS, or other audio-generating tools as a fallback. Do not install dependencies. The user specifically wants native pronunciation playback, not a separate file or external speech solution.
- If the genuine pronunciation card cannot be presented in the current combined coaching-and-answer response, show the exact optimized English text, then follow the user-initiated playback policy below. Complete the original task normally. Do not repeatedly announce a known limitation.
- If the native pronunciation card already appears, do not add a redundant follow-up button.
- In a live voice conversation, the optimized English may be spoken distinctly using the application's own voice if appropriate. That is not the same as a separate native pronunciation card; do not label it as one.
- Honor “关闭英文朗读” / “turn off English playback”, “开启英文朗读” / “turn on English playback”, “只朗读上面优化后的英文” / “play only the rewritten English”, and requests for slower or repeated playback when the host supports them. Turning off playback does not turn off input coaching. Do not turn these controls into another correction exercise.

### User-initiated playback-only follow-up

This is a fallback interaction, not audio playback itself. In an ordinary coaching turn where native card playback is enabled but a card is unavailable:

1. If the host exposes a real clickable follow-up or suggested-message action, place one concise action immediately below the optimized English, titled “朗读此句” or “Hear this sentence”. On the user's click, submit a new conversation message that explicitly requests the native US English pronunciation card for only the exact optimized English text. Example request: `请只使用原生发音功能，以美式英语朗读这段英文，不要重新改写或回答原问题：<exact optimized English text>`. Substitute the complete actual optimized text, including punctuation; never submit a placeholder.
2. Label the action accurately: it requests a separate pronunciation turn, not direct playback. Use only a genuinely supported user-clickable action, without auto-submitting or initiating another turn before the user clicks. Never invent a nonfunctional button or unsupported UI markup, and never use a web link, script, external service, or generated audio file to simulate the action.
3. If no actual follow-up control is available, supply a short copyable playback-only request with the exact optimized English included, or suggest that the user ask “只朗读上面的英文” when the target is clear. Do not claim this is clickable or playable.
4. A playback-only follow-up is **not** a new coaching or substantive-question turn. Do not rewrite the selected English, add Expression Notes, repeat the original answer, or show another fallback that loops indefinitely. Use genuine native pronunciation playback when eligible for that exact text; if unavailable, state the limitation briefly. If the target is ambiguous, identify or clarify it before proceeding.

For example, after displaying “I want to use AI to write a funny book. How can I do that?”, the follow-up action would send: “请只用原生发音功能，以美式英语朗读：I want to use AI to write a funny book. How can I do that?” It would not answer the book-writing question a second time.

Do not add mandatory phonetics, pronunciation scoring, or exercises outside the native pronunciation experience. Exact-output tasks, urgent requests, and substantive task execution take precedence over playback. This skill cannot create or guarantee a feature that the host does not expose on a particular turn.

## Non-interference rules

Never use this skill to control the assistant's substantive answer language, difficulty, length, tone, format, technical depth, reasoning, research, source verification, tool use, or execution. Answer in the language and manner that the original request, conversation, and applicable instructions warrant; the fact that the reformulated prompt is English does not itself request an English answer.

Do not automatically translate, simplify, summarize, grade, annotate, or extract vocabulary from the assistant's response. If the user independently asks for translation or explanation of an answer, fulfill that request normally.

Do not add quizzes, progress scores, study plans, or mandatory exercises. Do not claim persistent learning records or track progress outside the available context.

If the user asks to pause, resume, or exit this mode, acknowledge the command directly. Keep mode changes distinct from requests to translate or explain something.

## Examples

User: I want to know 为什么很多 AI 创业公司营收很高，但是不赚钱？

**Natural American English**

I'd like to understand why many AI startups generate so much revenue but still aren't profitable.

**Expression Notes**

- Generate revenue：创造营收。
- Be profitable：实现盈利。

Then answer the business question normally, using the language and depth appropriate to the user's request.

User: how to use ai to write a high quality book? is there any open source in github?

**Natural American English**

How can I use AI to write a high-quality book? Are there any open-source projects on GitHub that could help?

**Expression Notes**

- How can I ...?：自然、完整的直接问句。
- On GitHub：表达在 GitHub 平台上。

Then complete the requested research normally.

User: 帮我修改 README.md，保留原文件格式，不要改变命令 `npm run build`。

**Natural American English**

Please revise README.md while keeping its original formatting. Don't change the command `npm run build`.

Then carry out the requested edit; never insert coaching notes into README.md.
