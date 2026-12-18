# English Input Coach｜美式英语输入辅助助手

**WorkBuddy 上架版：1.3.0**（新增真实离线语音合成后备方案）

本压缩包专用于 WorkBuddy 开放平台上架。仅建议作为 WorkBuddy 上架包使用。核心技能指令与已升级的 GPT 版一致，WorkBuddy 使用平台要求的发布元数据；GitHub 提供同步更新的通用 V1.3.0 与 WorkBuddy 上架版。

## 1. 这个 Skill 是做什么的？

English Input Coach 将你发给 AI 的中文、英文或中英文混合表达，整理为自然、准确、地道的美式英语。

你不需要提前把英文写对，也不需要改变平时使用 AI 的方式。它会先理解你的意图、优化你的英文表达，必要时简短指出值得学习的表达，再让 AI 正常处理你的问题或任务。支持的平台还可独立朗读优化后的英文，方便反复听和跟读。

**它只辅助你的输入，不干预 AI 的回答。** 不降低回答质量，不改变回答语言、深度或格式，不默认翻译 AI 的回答。

## 2. 安装方法

### A. ChatGPT

1. 将本 ZIP 文件保存到电脑。
2. 在 ChatGPT 侧边栏进入「Plugins / 插件」或技能入口，打开 Skills 页面。
3. 选择 Add（添加），再选择 Upload from your computer（从电脑上传）。
4. 选择本 ZIP 文件，按界面提示确认安装。
5. 在新对话中选择或输入 `@English Input Coach` 调用；也可以说「请启用 English Input Coach」。

不同账号、版本及工作空间的 Skills 功能和入口可能不同。如果没有上传入口，可使用下文的「不支持 Skills 的工具」方案。

官方帮助：[Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### B. WorkBuddy（电脑端）

1. 打开 WorkBuddy。
2. 在左侧进入「专家·技能·连接器」，切换到「技能」页签。
3. 点击「添加技能」→「上传技能」。
4. 选择本 ZIP 文件，按界面提示完成导入。
5. 在对话中选中已安装的 English Input Coach，或明确提出启用该技能。

官方帮助：[WorkBuddy 技能](https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

### C. 其他支持 Agent Skills 的工具

按该工具的技能导入方式上传 ZIP 或导入解压后的 `english-input-coach` 文件夹。文件夹中的 `SKILL.md` 是核心技能文件。

若导入器不接受附带说明文档的压缩包，可先解压，再根据平台要求导入核心 `SKILL.md` 文件或只包含该文件的技能目录。

### D. 不支持 Skills 的普通 AI 工具

解压 ZIP，打开 `SKILL.md`，复制其正文至该平台的自定义指令或新对话中，并发送：

> 请按照以上规则启用 English Input Coach，在本次对话中辅助我的英语输入，但不要改变你的正常回答方式。

这是一种提示词替代方案，不代表该平台已经安装了原生 Skill；在新对话中可能需要重新发送。

## 3. 怎样开始使用？

启用后，你可以直接像往常一样向 AI 提问，无论使用中文、英文还是中英文混合。

### 示例一：中英文混合提问

你的输入：

> I want to know 为什么很多 AI 创业公司营收很高，但是不赚钱？

优化后的表达（Natural American English）：

> I'd like to understand why many AI startups generate so much revenue but still aren't profitable.

可能的表达提示（Expression Notes）：

- generate revenue：创造营收。
- be profitable：实现盈利。

之后 AI 会继续正常分析你的商业问题，而不是仅仅翻译你的输入。

### 示例二：英文提问，要求中文回答

你的输入：

> how to use ai to write a high quality book? is there any 受欢迎 open source in github? introduce to me in Chinese.

优化后的表达：

> How can I use AI to write a high-quality book? Are there any popular open-source projects on GitHub that could help? Please introduce them in Chinese.

随后 AI 应按你的原始要求用中文回答；英文重构不等于要求 AI 用英文回答。

### 示例三：工作或开发任务

你的输入：

> 帮我修改 README.md，保留原来的格式，don't change npm run build.

优化后的表达：

> Please revise README.md while keeping its original formatting. Don't change the command `npm run build`.

之后 AI 正常执行修改任务，不应把英语学习提示写入目标文件。

## 4. 英文语音如何使用？

### 独立朗读（V1.3.0 增强）

启用 Skill 后，默认尝试在 Natural American English 部分提供单独的美式英语播放功能。语音只包含优化后的英文原句，不包含解释、翻译或 AI 的实际回答。

- 有原生独立播放功能且该句子符合平台要求时，可播放并重复听取。
- 你可以说「只朗读上面优化后的英文」「慢一点读」或「再读一遍」；速度调节取决于客户端支持情况。
- 如果没有自动出现播放器，可以尝试在同一对话中明确请求朗读刚才优化好的英文句子。
- 如果没有原生播放器，默认尝试调用随包附带的本地脚本 `scripts/speak.py`，生成真实的 WAV 音频文件。成功后在优化后的英文下提供文件或真实链接，由客户端决定播放或下载方式。
- Mac 优先尝试已安装的 en-US `say` 语音；Windows 优先尝试已启用的 en-US System.Speech 语音；Linux 或其他已有 FFmpeg Flite 的环境则尝试 SLT 美式英语合成音色。该后备音色可能比较机械。
- 脚本需要 Python 3（建议 3.10 或以上）以及可执行的本机语音引擎。若 WorkBuddy 在云端而非你的电脑上运行任务，它只能使用该环境实际提供的引擎。没有可用引擎或脚本执行权限时，保留文字版本，提示失败并继续正常回答。
- 生成音频只读取提供的英文文本文件，写入显式指定的 WAV 文件路径；默认不安装软件、访问网络、使用外部服务或自动外放声音。
- 不会默认调用收费或第三方语音服务；不包含发音评分功能。

### 语音输入与实时对话

ChatGPT：先在文字聊天里启用 Skill，再点击输入框旁的听写麦克风，说出中文、英文或中英混合内容，确认转录结果后发送。你也可以尝试 Live：让 AI 先读出优化后的英文，再按正常方式回答；这与独立可重播语音不是同一功能。

WorkBuddy：启用 Skill，然后使用输入框的语音输入功能，录音转写为文本后发送。Mac 端可参考界面显示的左 Option（⌥）快捷键。

不同客户端支持情况存在差异；语音转文字不会自动变成发音评估，必要时请自己校对识别结果。

参考：[ChatGPT 听写说明](https://help.openai.com/en/articles/12168547-voice-dictation-faq) · [ChatGPT Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice) · [WorkBuddy 语音输入](https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Task-Bar)

## 5. 如何控制这个 Skill？

以下是普通自然语言指令，不是依赖特定客户端的快捷键。

| 你可以这样说 | 预期效果 |
| --- | --- |
| 启用 English Input Coach | 开始输入辅助 |
| 暂停英语输入辅助 | 当前对话暂时停止重构 |
| 恢复英语输入辅助 | 重新开始输入辅助 |
| 退出英语输入辅助 | 结束当前对话中的训练模式 |
| 这次只给我地道表达，不用讲解 | 省略本轮 Expression Notes |
| 这次跳过英语辅助，直接处理任务 | 优先处理当前任务 |
| 请翻译你刚才的回答 | 由 AI 正常执行翻译请求 |
| 开启／关闭英文朗读 | 仅切换语音辅助，不影响文字重构 |
| Play the rewritten English again | 重复播放优化后的句子（平台支持时） |
| Read it more slowly | 慢速朗读（平台支持时） |

Skill 在明确启用后，设计为在当前对话中持续生效，直至暂停或退出。开启新对话时建议重新调用；各平台对会话状态与技能自动调用的支持可能不同。

## 6. 常见问题

**问：我需要每次都尝试用英文吗？**

不需要。你可以全部使用中文、英文或中英文混合，重点是表达自己的真实意思。

**问：为什么有时没有纠错提示？**

当你的表达本身自然，或没有值得讲解的问题时，Skill 会省略不必要的反馈。紧急事项或要求严格输出格式的任务也应优先完成原始任务。

**问：启用后 AI 一定会用英语回答吗？**

不会。回答语言仍由你的原始要求、当前对话和平台规则决定。如希望中文回答，直接提出即可。

**问：我看不懂 AI 的英文回答怎么办？**

直接让 AI 翻译或解释具体句子、段落。Skill 不会默认翻译 AI 的全部回答，也不应降低专业内容的深度。

**问：为什么没有单独的语音播放按钮？**

此功能依赖当前客户端和模型的语音能力及音频使用规则，并非所有平台都能在每轮自动生成独立播放项。可先请求只朗读优化后的英文；如果仍不支持，继续使用文字与平台的语音功能。

**问：它会处理我的代码、原文引用或文件吗？**

它只辅助指令表达。代码、文件名、网址、引用的原文、必须保留的文字等应保持不变；实际任务仍由 AI 正常完成。

**问：安装之后没有生效怎么办？**

确认技能已启用，尝试在新对话中显式调用 English Input Coach。如果平台不支持原生 Skill，可采用上面的提示词替代方案。具体效果会受 AI 工具、模型与指令遵循能力影响。离线脚本的实际生成还依赖执行环境的系统语音引擎。

## 7. 技能包组成

- `SKILL.md`：核心技能指令，负责告知 AI 如何运行。
- `README.md`：本使用说明，供用户阅读，不参与正常任务。
- `CHANGELOG.md`：版本演进与重要设计决策，供用户查阅。
- `scripts/speak.py`：在原生播放器不可用时尝试本地合成 WAV 的维护脚本。

本版本包含一个纯 Python 本地语音合成辅助脚本，无需 API Key、网络 TTS、插件依赖或数据库。使用脚本需要 Python 和已经安装的系统语音能力；不具备时不会自动安装或升级。

兼容性说明：核心技能已在 ChatGPT 中完成安装和语音增强版更新，并通过配置校验。Linux FFmpeg/Flite 正常速度、慢速 WAV 合成及不覆盖现有文件的保护规则已实际通过测试。Mac、Windows、WorkBuddy 实际平台审核、自动调用、实时语音和音频显示尚未逐一验证。


## 8. 源码与维护

GitHub：[HeySeeTech/english-input-coach](https://github.com/HeySeeTech/english-input-coach)

本包包含 V1.3.0 的完整核心指令、使用说明、版本记录和共享语音脚本。GitHub 仓库提供同步更新的打包工具和对应源文件，可使用 `python3 tools/package_workbuddy_skill.py` 重新制作上架包。

解压后可以直接测试本地脚本（在 Python 3 和支持语音引擎的环境中）：

```bash
python3 scripts/speak.py --text-file sentence.txt --output english-practice.wav
```

其中 `sentence.txt` 应是 UTF-8 编码，且只包含优化后的英文。音频生成失败时不应阻止原始任务。
