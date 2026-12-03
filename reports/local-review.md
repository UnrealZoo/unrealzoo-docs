# UnrealZoo-docs 本地优化与验收

> 本文件记录首轮文档交付。后续视频压缩、完整 GIF 原件恢复和播放验证以 `reports/video-optimization.md` 为准；旧代理 GIF 的完整性解码并不代表原始动画完整，其截断问题已在后续恢复中修正。

## 本地交付

- 仓库：`/home/zfw/github-work/unrealzoo-docs`
- 分支：`docs/local-reading-experience`；基于 `961a000`，未 commit、push 或发布。
- 本地静态预览：`http://127.0.0.1:8000/`；中文：`http://127.0.0.1:8000/zh/`。
- 当前服务仅绑定回环地址，不对公网开放。源码改动后重新构建；若需要热更新可在另一个端口运行 `.venv/bin/mkdocs serve -a 127.0.0.1:8001`。

## 阅读体验

1. 一级导航收敛为五组：入门、接口与工具、场景与实体、任务与示例、参考。
2. 双语首页加入明确起步路径、组件边界、八类可点击研究工作流。
3. 系统字体、正文行距、表格/代码样式、暗色模式、代码复制、移动端单列卡片；不依赖 Google Fonts。
4. 快速开始补齐安装命令、真实下载入口、三个终端平台选项卡、路径检查、当前启动脚本和排错。旧示例移到独立历史存档，不混入推荐路径。
5. 场景画廊保留110条原始记录；24张一批，搜索/筛选覆盖全库；无JavaScript时仍可展开完整属性表并访问预览。补齐锚点、弹窗语义、焦点陷阱、Escape和焦点恢复；加载新一批时焦点到第一个新增条目；外部嵌入视频按需加载。

## 旧 Notion 覆盖

详见 `reports/notion-coverage.md` 与 `reports/notion-coverage.json`。

- 抓取132个公开可达页面：根页面、21个技术/wiki页面、110个场景条目；无未解析可达块、无抓取失败。
- 保留并逐项核查5,423个正文/代码/链接单位：5,185个文字/表格属性、50个代码属性、188个超链接。
- 使用“维护中的当前指南 + 明确标注的旧版原文存档”覆盖内容。存档不进入默认搜索，避免旧命令抢占当前结果。中文存档明确回退到英文原文，并非已完成逐页中文翻译。
- 262个媒体出现项：190个有本地文件（171个图片/GIF、19个视频项），72个为原始外部视频链接；无未本地保留的可达上传媒体块。
- 所有171个源块专属图片/GIF已逐帧解码，共1,764帧。十个新下载上传视频完成完整视频流解码，其中包含补齐的首页307 MiB视频。
- 不声称恢复私有、删除或不再链接的历史页面；外部视频不是离线镜像；Notion图片代理可能转码，故不声称与原始上传逐字节相同。

## 最新版代码与指令依据

详见 `reports/upstream-command-audit.md`。

- UnrealZoo-Gym：`v3.1` / `01f56d4180c8dba2f5ca65430a61cb59e76b2ba0`。
- UnrealCV：默认`5.2` / `67d466a246c7bacffab5392312b0746191fa5c10`；另外独立读取在线`/en/latest/`文档，不把其构建等同于默认Git分支。
- 明确Python>=3.9、Gym 0.10.9、UnrealCV 1.3.2；扩展接口使用`UnrealCvPlusAPI`，区分核心插件与UnrealZoo开发能力，加入`vget /unrealcv/commands`准确模板检查。
- 64个Python代码块语法、66次API签名绑定、8个真实隔离CLI解析器、4个真实指令构造方法均通过。重生成133条C++指令模板，与上游已提交模板集一致。
- **未启动模拟器**，未声称完成GPU、二进制、场景资产、Blueprint执行、图像采集或MCP端到端验证。

## 最终验收输出

实际执行：

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m unittest discover -s tools -p 'notion*_test.py'
.venv/bin/python tools/check_upstream_examples.py --gym /home/zfw/.hermes/cache/scratch/audit-unrealzoo-gym --unrealcv /home/zfw/.hermes/cache/scratch/audit-unrealcv
PATH="$PWD/.venv/bin:$PATH" bash scripts/build_docs.sh
```

- 检查器7项测试、Notion审计9项测试通过。
- 全媒体关卡：654个文件，0失败（已将新增Notion媒体目录接入构建关卡）。
- 构建产物资源检查：1,022处引用，0失效。
- 全站链接/片段/标题检查：327个HTML页面，18,738处本地引用，0错误。
- 严格MkDocs构建通过；`git diff --check`通过。
- 保存的浏览器回归脚本：`tests/gallery-browser-smoke.js`；EN桌面和ZH移动端各15项通过，证据`reports/gallery-browser-test.json`。
- 独立审阅发现的画廊分页焦点问题已修复并复审；空构建目录被错误当作成功的问题已新增失败用例并修复。
- 桌面、移动端截图：`reports/screenshots/`。

## 发布前注意

归档源媒体约732 MB，其中单个首页视频约307 MiB，超GitHub单文件限制。该大视频已本地下载并被Git忽略，当前预览可用；正式发布前应选择独立媒体托管或压缩替代，不能将当前源码直接当作已经可发布的完整Git提交。所有更改当前仅在本地。
