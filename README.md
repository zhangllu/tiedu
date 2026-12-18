# 贴读 tiedu

**粘贴即读的本地 Markdown 阅读器。** 一个 HTML 文件，双击打开，不用安装，不用联网，不用注册。

把 AI 对话、网页里复制来的长文（Markdown）往里一贴，就能看到排版好的效果。可以直接在上面修改，划重点、写批注、全文搜索，读完导出成 `.md`。

![贴读截图](docs/screenshot.png)

## 下载和使用

1. 下载 [**tiedu.html**](https://github.com/zhangllu/tiedu/raw/main/tiedu.html)（右键「链接另存为」，大约 120 KB）
2. 双击用浏览器打开（Chrome / Edge / Safari / Firefox 都可以）
3. 按 `Ctrl/⌘ + V` 粘贴，开始阅读

想先看看效果，可以打开在线版：<https://zhangllu.github.io/tiedu/>（需要仓库开启 GitHub Pages）。

> 数据只保存在**你自己电脑的浏览器**里，不会上传到任何地方。换浏览器、清理浏览器数据之前，记得先「导出」备份。

## 功能

| | |
|---|---|
| **粘贴即排版** | 支持标题、列表、表格、代码块、引用、链接；能自动纠正从 AI 对话里复制时常见的格式问题（比如 `#` 后少空格、整段缩进） |
| **所见即所得编辑** | 直接在排版好的页面上修改，自动保存；行首输入 `# ` `- ` `1. ` `> ` 可以转换格式；也能切到 Markdown 源码修改 |
| **高亮和批注** | 选中文字后点颜色或按 `1`-`4` 高亮，点高亮可以写批注；修改正文后高亮还在原位置 |
| **大纲** | 左侧显示一级、二级标题，点击跳转，滚动时标出当前章节 |
| **全文搜索** | `Ctrl/⌘ + K` 搜索所有文章和批注，空格分隔多个关键词，`Enter` 跳到下一处 |
| **导出** | 单篇导出 `.md`；选多篇或全部导出为 zip（文件夹里每篇一个 `.md`）；完整备份（JSON，含高亮批注，可导入恢复） |
| **多选管理** | 多选后批量导出、删除；支持 `Ctrl/⌘` 点击、`Shift` 连选 |
| **阅读体验** | 侧栏可拖动或隐藏、`Ctrl + 滚轮` 缩放字号、宽度四档可调、宽表格自动加宽、深色模式 |

## 常用快捷键

| 快捷键 | 作用 |
|---|---|
| `Ctrl/⌘ + V` | 粘贴新文章（光标不在正文里时）/ 插入到当前文章（光标在正文里时） |
| `Ctrl/⌘ + K` | 搜索 |
| `1` `2` `3` `4` | 选中文字后高亮 |
| `Ctrl/⌘ + S` | 立即保存 |
| `Ctrl/⌘ + \` | 显示/隐藏侧栏 |
| `Ctrl + 滚轮` | 放大/缩小 |
| `Ctrl/⌘ + 点击链接` | 打开链接 |

## 常见问题

**数据存在哪里？** 存在浏览器的 IndexedDB 里，和这个 HTML 文件所在的位置有关。把文件挪到别的文件夹或换一个浏览器打开，会看到一个空的库。这时候用「导出 → 完整备份」和「导入」来迁移。

**能多台电脑同步吗？** 目前不能。可以把导出的 JSON 或 MD 放进网盘里自己同步。

**安全吗？** 整个程序就是这一个文件，打开后不会发出任何网络请求，可以断网使用。

## 从源码构建

```bash
python3 scripts/build.py   # 生成 tiedu.html 和 index.html
```

- `src/template.html`：界面和全部逻辑
- `src/marked.min.js`：Markdown 解析，[marked](https://github.com/markedjs/marked) v15.0.12（MIT）
- `src/turndown.js` + `src/tdgfm.js`：HTML 转回 Markdown，[turndown](https://github.com/mixmark-io/turndown) v7.2.0 和 [turndown-plugin-gfm](https://github.com/mixmark-io/turndown-plugin-gfm) v1.0.2（MIT）

## 许可证

[MIT](LICENSE)
