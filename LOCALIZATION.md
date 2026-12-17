# Editroom 简体中文本地化

本仓库基于 [Editroom](https://github.com/robbietilton/Editroom) v1.3.7，加入简体中文（`zh-Hans`）界面。Editroom 以 MIT 许可证发布。

## 使用

应用会跟随 macOS 的语言设置：系统或 App 语言为简体中文时显示中文，否则显示英文。应用内没有单独的语言切换菜单。

如果系统是英文、只想让 Editroom 使用中文，可在“系统设置 › 通用 › 语言与地区 › 应用程序”中为 Editroom 选择“简体中文”，或在终端执行：

```sh
defaults write com.wonderassembly.Editroom AppleLanguages -array zh-Hans
killall Editroom
open -a Editroom
```

## 覆盖范围

已汉化的内容：

- 菜单、按钮、标签、工具提示、设置页、检查器、时间线、媒体面板、导出面板
- 警告框、文件面板提示、更新提示
- 状态消息，例如 Magic 的“正在分析”“正在思考”、导出进度与错误
- 片段、轨道、字幕、调色、转场、效果等界面术语

有意保留英文的内容：

- Magic 的英文提示词示例与 AI 的自然语言回复（便于当前英文提示词与本地指令解析）
- 产品与模型名称：Claude、ChatGPT、Codex、Gemini、Antigravity 等
- 技术单位与格式名：fps、dB、LUFS、HEVC、H.264、FCPXML、LUT 等
- 代码、标识符、日志和开发者调试输出

## 翻译来源与维护

- 最终翻译表：`scripts/localization/zh-Hans.json`
- 生成脚本：`scripts/localization/build_strings.py`
- 生成的资源：`Editroom/zh-Hans.lproj/Localizable.strings`
- 英文回退资源：`Editroom/en.lproj/Localizable.strings`（由同一份键表生成）
- 术语与风格约定：`scripts/localization/glossary-zh.md`

修改 `zh-Hans.json` 后运行：

```sh
python3 scripts/localization/build_strings.py
```

脚本会同时写出 `zh-Hans.lproj` 和 `en.lproj` 的 `Localizable.strings`，并检查 `{0}` 这类占位符和换行符是否在翻译中保留下来。

代码中的英文原文就是翻译键；辅助函数 `L()` 定义在 `Editroom/App/Localization.swift`。普通字符串直接使用 `L("原文")`，带插值的字符串使用 `L("原文 {0}", 参数)`，由函数替换占位符。未找到译文时 `L()` 会返回英文原文。

## 构建说明

用 `Editroom.xcodeproj` 的 **Editroom** scheme 构建即可，和上游相同。

上游的体积较大的自测命令行工具（`SelfTest.swift`、`SelfTest+Captions.swift`、`FormatCheck.swift`、`EqualizerSelfTest.swift`）在本分支被移到了 `Tests/`，不参与 App 目标编译；因此 `--selftest` / `--check-formats` 等内部测试入口不随本分支的 App 提供。编辑、导出等正常功能不受影响。

## 已知限制

- 这是一份社区初版汉化；术语和措辞仍可能有改进空间。
- Magic 的 AI 回复由模型生成，通常仍是英文；Local 模式的说明文字也部分保留英文。
- 部分动态组合的消息（例如导出文件名、媒体文件名、轨道名）本身就是用户数据，不会被翻译。
- 上游的 Sparkle 自动更新仍然保留。如果以后安装上游新版本，界面会回到上游的英文版本（或上游日后自带的语言）。
