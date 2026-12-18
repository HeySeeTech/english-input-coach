# English Input Coach

**美式英语输入辅助助手 · V1.4.0 · [MIT License](LICENSE)**

English Input Coach 是一项通用的 Agent Skill，将中文、英文及中英文混合输入重构为自然、准确的美式英语，并在条件允许时提供 AI 平台自带的发音体验。

It helps you express your real questions in natural American English, practice pronunciation where the host supports it, and then get the answer or task execution you originally requested.

**核心原则：只辅助用户输入，不干预 AI 的回答方式、回答语言、专业性、深度及任务执行。**

[下载通用技能包（V1.4.0）](dist/english-input-coach-v1.4.0.zip) · [查看核心指令](SKILL.md) · [查看版本记录](CHANGELOG.md)

## 1. 快速安装

### 支持 Agent Skills 的 AI 工具

1. 下载上方通用 ZIP 技能包。
2. 在你的 AI 工具中打开 Skills 或技能管理页面。
3. 选择上传、导入或安装本地技能包，按界面提示完成安装。
4. 在新对话中调用 `@English Input Coach`，或通过明确的自然语言指令启用它。

若平台要求目录而非 ZIP，解压后导入 `english-input-coach/`。如果某账号或客户端尚未提供 Skills 功能，可使用以下替代方式。

### 不支持 Skills 的 AI 工具

将 [SKILL.md](SKILL.md) 的 Markdown 正文粘贴到自定义指令或当前对话，要求 AI 按其规则辅助英语输入，并照常回答问题。这只是提示词使用方式，不等同于安装原生 Skill；在新对话中可能需要重新启用。

## 2. 实际使用

你可以直接输入：

> I want to use AI to write a 搞笑 book. How can I do?

Skill 会将其整理为：

**Natural American English**

> I want to use AI to write a funny book. How can I do that?

**Expression Notes（按需）**

- a funny book：一本搞笑、逗人发笑的书。
- How can I do that?：比 How can I do? 更自然、完整。

随后 AI 按原任务要求正常回答有关写书的问题。你也可以明确要求用中文或其他语言回答；英文重构并不意味着强制 AI 使用英语回答。

### 发音卡片与快捷朗读请求

V1.4.0 的语音功能专注于使用 AI 工具自身的原生发音体验：

1. **优先原生发音卡片。** 如果当前模型和客户端支持在这一轮为优化后的英文提供原生发音卡片，就展示真正的句子与播放控件。
2. **单独朗读快捷操作。** 若综合问答中未能显示发音卡片，且平台支持真正的快捷消息动作，则在英文句子下提供「朗读此句」操作。点击后发起一条新的、仅要求朗读原句的消息，而不是模拟音频播放，也不会再次回答原来的问题。
3. **文字后备。** 无法提供真实快捷操作时，可直接发送下面的明确请求（替换为实际已优化的英文）：

   > 请只使用原生发音功能，以美式英语朗读：I want to use AI to write a funny book. How can I do that?

单独的发音请求更符合原生发音功能的用途，但是否实际显示播放器仍取决于平台、客户端、模型和任务。**本项目不保证任意模型或每一轮综合回答都能生成原生发音卡片，也不保证所有客户端都支持快捷操作。**

本项目不包含本地语音合成脚本，不生成 WAV/MP3，不自动安装依赖，不调用外部 TTS 服务。原生功能不可用时，仍保留英文文字和正常回答。

## 3. 自然语言控制指令

| 指令 | 预期效果 |
| --- | --- |
| 启用 English Input Coach | 启用输入辅助 |
| 暂停英语输入辅助 | 当前对话暂时停止重构 |
| 恢复英语输入辅助 | 重新启用 |
| 退出英语输入辅助 | 结束当前对话中的训练模式 |
| 关闭／开启英文朗读 | 只切换朗读偏好，不影响英文重构 |
| 只朗读上面优化后的英文 | 独立请求原生播放 |
| Play the rewritten English again | 请求重复朗读此前确切的英文 |
| Read it more slowly | 请求慢速朗读（平台支持时） |
| 这次跳过英语辅助 | 直接处理本轮原始任务 |

输入依然可以是中文、英文或中英文混合。技能在当前对话内持续生效，直至暂停或退出；新对话建议重新调用。不同平台的会话状态管理可能有所不同。

## 4. 项目结构

```text
english-input-coach/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── LICENSE
├── tools/
│   └── package_skill.py
└── dist/
    └── english-input-coach-v1.4.0.zip
```

- `SKILL.md`：核心指令与运行规则，使用通用 Agent Skills 元数据。
- `README.md`：安装、使用及兼容性说明。
- `CHANGELOG.md`：版本演进。
- `tools/package_skill.py`：维护者使用的确定性 ZIP 打包工具（纯 Python 标准库，不属于 Skill 运行时）。
- `dist/`：当前通用版下载包。

项目只维护通用 Skill，不发布平台市场专用包、头像或本地 TTS 组件。

## 5. 维护与测试

Clone the repository, update `SKILL.md`, and keep the readme and changelog in sync. To create a distributable archive:

```bash
python3 tools/package_skill.py --version 1.4.0
```

脚本校验核心文件的必要元数据、ZIP 目录结构及文件完整性。Python 仅用于维护者打包，不是 Skill 的运行依赖。

核心 Skill 已通过配置校验；原生发音卡片和快捷消息动作是否显示，需要在实际聊天环境中测试。本项目没有引入外部语音依赖，对 AI 客户端的新增功能也没有控制权。

## 6. License

本项目采用 [MIT License](LICENSE)。欢迎提出 Issue 或提交 Pull Request，共同改进自然英语表达与原生发音体验。

Maintain the user's intent, keep the normal answer intact, and use only the capabilities actually available in the host.
