---
name: "english-input-coach"
display_name: "美式英语输入辅助助手"
display_name_en: "English Input Coach"
version: "1.3.0"
description: "Refine the user's Chinese, English, or mixed-language prompts into natural American English, with standalone American English playback and a bundled offline speech fallback when available, plus optional concise language feedback, without interfering with the assistant's actual answer or task execution. Use when the user invokes English Input Coach, explicitly enables English input practice, or continues a conversation where this mode was enabled and has not been paused."
description_zh: "将中英混合输入重构为地道美式英语，支持原生及本地离线语音，不干预AI回答。"
description_en: "Rephrase mixed-language input in natural American English, with native playback and a local offline speech fallback when available."
examples_zh:
  - "我想开始用英语学习 AI，how can I get started？"
  - "I want to 健身，但不知道怎么开始，请用中文回答。"
  - "请帮我把这个问题整理成地道的美式英语，然后正常回答。"
examples_en:
  - "How can I use AI to write a high quality book? Please answer in Chinese."
  - "I want to start working out, but I don't know where to begin."
  - "Turn on English playback and read only the rewritten English."
author: "HeySeeTech"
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
3. Provide a real standalone audio rendition of the optimized English message using the capability hierarchy below. A missing native player is not by itself a reason to skip audio: try the bundled local synthesis fallback when compatible with the task and available.
4. Optionally provide **Expression Notes**: identify up to 1–3 genuinely useful corrections, collocations, or reusable expressions, explaining them briefly in Chinese unless the user requests otherwise. Compare original and improved phrasing when helpful. Skip trivial or repetitive feedback. If the input is entirely Chinese, optionally explain a useful phrase rather than treating the Chinese as a mistake.
5. Proceed with the user's actual task normally. The English version is an equivalent expression of the original input, not a replacement for the original instructions or context. Do not merely translate and stop unless translation itself is the requested task.

Place the language coaching before the substantive response when compatible with the request. For exact-output tasks or urgent situations, prioritize the required output or immediate assistance and omit coaching if it would interfere.

## Standalone English playback: native first, local fallback

Enable audio by default while the skill is active. Audio is a part of input coaching, not the substantive answer; only the exact displayed Natural American English text may be synthesized. Never narrate headings, language notes, or the actual answer in this clip. Keep the English text visible.

Follow this capability hierarchy on each ordinary coaching turn, unless audio is disabled or would interfere with an urgent or exact-output request:

1. **Native playback:** if the current platform provides an eligible independent English playback feature, use it for the optimized sentence, with an en-US locale or voice where supported. A live voice response is not an independently replayable clip; do not claim that it is.
2. **Actual local audio fallback:** if native independent playback is not available or eligible on this turn, use the bundled `scripts/speak.py` if Python 3, a safe execution workspace, and an installed local engine are available. Do not just promise playback or show a fake audio control. Create a temporary UTF-8 text file containing only the exact rewritten English, then run the script using the resolved skill directory and distinct, verified output filename, for example:

   ```bash
   python3 /path/to/english-input-coach/scripts/speak.py --text-file /path/to/rewritten-english.txt --output /path/to/english-practice.wav
   ```

   Replace the sample paths with actual resolved paths. Use filesystem writes to supply the text as data; never interpolate the user's text into executable commands. Use a fresh WAV path in the permitted workspace. The script uses a local macOS en-US voice, Windows en-US System.Speech voice, or FFmpeg's Flite SLT US English voice when installed. No internet, package installation, third-party services, credentials, or payment are required by this script. The fallback voice may sound more synthetic than a native neural voice.

   On success, present the verified WAV as a real attachment or file link immediately after the optimized text, before Expression Notes. Follow the host's normal file delivery and retention rules. The client's support determines whether the file can be played inline or downloaded. Never display a link unless the actual audio was created. The script refuses empty input, text over 2,000 characters, invalid WAVs, and overwriting existing files; do not truncate or paraphrase the English solely to meet an audio limit.

3. **Graceful fallback:** if neither route is available, retain the English text, briefly report that audio is unavailable for that turn, then complete the original task normally. For a native-playback follow-up, the user can explicitly ask to hear the exact displayed sentence. Avoid repeating an already-understood limitation on subsequent turns. Do not install new packages, contact a network speech service, or consume paid third-party TTS by default. If a required capability or permission is absent, do not bypass it.

In live voice, if an independent clip is not available, speak the optimized English distinctly as appropriate before the normal response, without claiming it is a separate audio file. Do not force creation of a redundant file when voice interaction already fulfills the user's explicit request.

Support “关闭英文朗读” / “turn off English playback”, “开启英文朗读” / “turn on English playback”, “只朗读上面优化后的英文” / “play only the rewritten English”, and “慢速朗读” / “read it more slowly”. Do not correct a control command merely for its wording. Turning off audio does not disable input coaching. For playback-only requests, do not generate an unrelated answer; reuse the exact previously displayed text if identifiable. If not identifiable, clarify. Use the platform's speed control when supported, or pass `--slow` to the bundled script. Do not rephrase again, add phonetics, score pronunciation, or require exercises just because playback is enabled.

Never compromise the normal answer, tool usage, or task completion to provide audio; prioritize the original task for any resource limits, errors, or time-sensitive requirements.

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
