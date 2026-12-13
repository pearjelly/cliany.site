# cliany-site

**v0.16.393 源码基线：** 修复显式浏览器等待与固定actor后端不兼容的问题，按当前目标页的真实生命周期或已有显式selector条件等待，不关闭页面或重新导航。[失败证据](docs/user-evidence/2026-10-22-browser-wait-backend.md)分别保留正式392失败与源码检查；393正式可用须以完整发布收据为准。392的私有失败计划记录保持，见[录像与隐私说明](docs/exploration-recordings.md)。独立用户仍0/2，人工试用固定387。

[![PyPI version](https://img.shields.io/pypi/v/cliany-site)](https://pypi.org/project/cliany-site/)
[![Python](https://img.shields.io/pypi/pyversions/cliany-site)](https://pypi.org/project/cliany-site/)
[![CI](https://github.com/pearjelly/cliany.site/actions/workflows/ci.yml/badge.svg)](https://github.com/pearjelly/cliany.site/actions/workflows/ci.yml)
[![License](https://img.shields.io/github/license/pearjelly/cliany.site)](LICENSE)

> 🌐 Languages: [English](README.md) | [简体中文](README.zh.md)

> 把重复的浏览器操作，变成可复用的 CLI 命令。

cliany-site 通过 Chrome CDP 观察浏览器工作流，用 LLM 将其转成站点专属命令，并以结构化 JSON 回放。先完成一次快速就绪检查，再查看维护中的案例，或自动化你自己的工作流。

**从这里开始：** [10 分钟成功路径](docs/quickstart-10min.md) · [发布记录](CHANGELOG.md)

## Start here

```bash
pip install cliany-site
cliany-site doctor
cliany-site cases
cliany-site demo --case-id apache-jira-issues --json
```

从 v0.16.386 起，`demo` 的子命令启动、超时或输出格式失败会在原 `error.details.stage` 下保留 `upstream_error.details.reason`，新增本地诊断不回显原始输出、参数或异常正文；有效上游错误仍按原约定转发。子进程统一 UTF-8，不改终端设置。受邀首跑请用[独立试用步骤](docs/first-use-trial.md)，分别记录首次失败、帮助和重试；维护者检查不计为独立用户。

从 v0.16.387 起，`demo` 逐行检查案例声明的非空文本字段：Jira 的 key/summary、Confluence 的 id/title、Jenkins 的 name/url。缺失、纯空白或非文本值返回 `E_EMPTY_RESULT`、`stage=oracle` 与从 1 起始的 `error.details.field_invalid_rows`，不回显错误值；成功信封和可选字段不变。这只是本地存在性与类型检查，不证明事实正确或 URL 安全，仍须打开正常公开页面独立核对。

`doctor` 会给出下一步建议；`cliany-site cases --status active` 列出维护中的公开案例。`demo` 仅在本地没有目标 adapter 时按固定哈希安装，严格校验后运行只读查询，并要求至少返回一条结果；Jira、Confluence 和 Jenkins 可用，需要登录或尚未发布的案例不可用。首次运行的前提条件见 [10 分钟成功路径](docs/quickstart-10min.md)；准备自动化自己的站点时，再配置 Chrome/CDP 与 LLM。

从 v0.16.388 起，原有列表就绪等待的 10 秒预算也覆盖正在等待的浏览器探针，截止后到达的稳定结果不能变成成功。旧 atom/回放失败会区分 `settle_probe_failed`、`settle_probe_invalid` 与 `settle_probe_timeout`，不附探针值或异常正文。这是协作式就绪预算，不是整个命令的总期限或自动重试；100 行上限、语义目标检查与生成文件不变。独立试用仍固定为已发布 0.16.387，既有首次失败与后续重试分别保留。

本轮另捕获并修复了空 body 探针异常：缺少文档 scope 时继续在原预算内等待；body 始终不出现仍失败，不返回空成功。

从 v0.16.389 起，远程 `market install` 失败会给出 `error.details.stage=download`、固定 `reason` 和可用的数字 HTTP `status_code`。资产缺失、访问被拒与证书信任分别提示下一步，不再统一要求检查安装包格式；诊断不附 URL 登录凭据、query/fragment、异常正文或响应体。`demo` 保留上游分类并在验证/查询前停止。哈希、TLS 校验、禁止覆盖及原超时/重试策略不变，不增加自动重试。旧失败未捕获的原因不能倒推；独立试用继续固定在 0.16.387。

从 v0.16.390 起，命名输入在原有 10 秒准备预算内等待文档初始化，并重新观察语义引用后只输入一次，不等待慢图片。延迟出现的命名字段及列表/表格/状态区域可在各自既有预算内就绪；缺失区域仍报错，不冒充零匹配。这不是整个工作流的总时限，也不重复输入、提交、导航或模型调用。[证据记录](docs/user-evidence/2026-10-17-semantic-workflow-readiness.md)保留旧失败及另外三次真实探索、九次逐行对照；100 行前缀不等于完整收集，独立试用仍固定为已发布 0.16.387。

**v0.16.391：** 新生成命令保留录制阶段与显式参数所有权。固定基线不是可变 query；单次输入使用 `action_index`，同一参数复用到多个输入需显式 `action_indices`，默认值匹配多个动作时不猜测。结构性 `probe` 保留完整历史但不进入业务回放；用户明确要求的 `baseline` 数据仍返回。运行时升级不会修复旧 CLI 已生成的步骤或占位符，需以明确工作流重新探索或正常合并。[源码证据](docs/user-evidence/2026-10-17-recorded-workflow-fidelity.md)及[已完成源码收据](https://github.com/pearjelly/cliany.site/issues/106#issuecomment-6226689026)不替代最终版本与正式包门禁。正式分发以发布收据为准，不能由源码分支推定；独立报告仍 0/2，人工试用固定 0.16.387。

### 告诉我们结果

v0.16.400 合并了自 v0.16.398 以来的全部改动（原规划的 v0.16.399 未单独发布）：为单列表搜索增加明确零匹配和输出条数选项、安装前运行时兼容性检查、表单跳转后延迟结果重观察与跨页点击观察边界、严格模型预检拦截非 JSON 对象回复、探索终态 JSON 保留脱敏失败分类，并更新 `doctor` 文档示例与外部 Chrome WSS 连通检查（`CLIANY_CDP_TIMEOUT`）。详见[浏览器结果与兼容性说明](docs/semantic-extract-targets.md)与[模型失败诊断](docs/llm-retry-diagnostics.md)。crates.io 仍是候选，须先验证公开运行时和固定包。

从 v0.16.398 起，按名称定位输入框时会在文档初始化后重新核对同分目标。临时重复项消失后才输入；若仍有多个同分目标，则不输入、不提交。探索也会在执行前要求修正连续重复点击同一实测跨页链接的计划。[输入复现证据](docs/user-evidence/2026-11-12-settled-input-target.md) · [导航计划证据](docs/user-evidence/2026-11-12-duplicate-navigation-plan.md)。

从 v0.16.397 起，已识别的 Chrome 网页连接错误返回 `E_PAGE_NOT_READY` 和 `reason=navigation_transport_failed`，与 CDP 不可用区分。回放停止，不发送后续输入。先在普通浏览器确认网页可访问，再手动重试。[证据及边界](docs/user-evidence/2026-11-12-navigation-transport.md)。

v0.16.391的SDK/HTTP修复按CLI现有规则替换内部参数别名；请求仍使用元数据原始参数名。[别名证据](docs/user-evidence/2026-10-17-generated-parameter-aliases.md)保留旧391本地wheel的四项错误成功，须另做完整门禁，不重写原有通过样本。

- 安装、探索或回放不符合预期？请[提交 Bug](https://github.com/pearjelly/cliany.site/issues/new?template=bug_report.yml)。
- 想要某项能力或自动化流程？请[提交功能建议](https://github.com/pearjelly/cliany.site/issues/new?template=feature_request.yml)。
- 有其他人也能安全运行的公开只读流程？请[提交案例建议](https://github.com/pearjelly/cliany.site/issues/new?template=case_proposal.yml)。

## 特性

### 核心能力

- **零侵入探索** — Chrome CDP 捕获页面 AXTree，无需注入脚本
- **LLM 驱动代码生成** — Claude / GPT-4o 理解页面语义，自动生成 Python CLI 命令
- **LLM 调用重试机制** — 网络抖动时自动重试，提升探索成功率
- **可重试 LLM 上游故障信号** — `explore --json` 会把网关、限流或服务不可用归类为 `E_LLM_UNAVAILABLE`，返回清洗后的重试详情，而不是原始 HTML。
- **统一 JSON 信封** — 所有命令支持 `--json`，输出机器可读的 `{ok, data, error, meta}` 信封 (v1)
- **持久化 Session** — 跨命令恢复适用于目标主机的 Cookie；暂不支持恢复 LocalStorage
- **动态适配器加载** — 按域名自动注册 CLI 子命令，随时扩展
- **自动浏览器管理** — 自动管理 Chrome 调试实例或实验性 Obscura 二进制文件
- **带质量信号的数据抽取** — 支持从页面提取结构化数据、保存 Markdown 报告，并持续通过 `data.quality` 暴露空结果与字段缺失；生成的数据命令必须返回真实提取结果，除非明确声明零匹配本来合法

### 开发体验

- **适配器增量合并** — 重复 explore 同一网站时智能合并，保留已有命令
- **原子命令系统** — 自动提取可复用的原子操作，跨适配器共享
- **实时进度反馈** — explore/execute 过程中展示 Rich 进度条和 NDJSON 流式事件
- **智能自愈** — AXTree 快照对比，selector 热修复，无需重新 explore
- **CSS Selector 候选预计算** — 预生成多个 selector 候选，提升元素匹配韧性
- **断点续执行** — adapter 命令失败后记录断点，可通过 `cliany-site <domain> <command> --resume` 从断点恢复
- **会话式探索** — `--interactive` 逐步确认、`--extend <domain>` 增量扩展、探索录像自动保存（`~/.cliany-site/recordings/`）

### 企业级特性

- **Headless & 远程浏览器** — 支持 `--headless` 和 `--cdp-url ws://host:port`，可在服务器/Docker 中运行
- **Obscura 生命周期管理** — 专属 `obscura` 命令组，支持二进制安装、回滚和健康检查
- **YAML 工作流编排** — 声明式多步骤工作流，步骤间数据传递 + 条件判断 + 重试策略
- **数据驱动批量执行** — CSV/JSON 批量参数，并发控制，汇总报告
- **Session 加密存储** — Fernet 对称加密 + 系统 Keychain 密钥管理
- **沙箱执行模式** — `--sandbox` 会在 atom 执行前预检新生成 adapter 的动作；SDK 与 HTTP 调用方也可显式使用同一条本地边界
- **生成代码安全审计** — AST 静态分析检测 eval/exec/os.system 等危险模式

### 生态集成

- **Python SDK** — `from cliany_site import explore, execute`，程序化调用
- **HTTP API** — `cliany-site serve --port 8080` 启动 REST API 服务
- **适配器市场** — 打包、安装、卸载、回滚适配器，团队共享自动化能力
- **TUI 管理界面** — 基于 Textual 的终端 UI，可视化管理适配器
- **iframe/Shadow DOM** — 递归 AXTree 采集，跨域 iframe 和 Shadow DOM 穿透

### v0.11.0 新功能

- **Obscura 实验性提供者** — 集成 Obscura 轻量级浏览器后端。通过 `CLIANY_BROWSER_PROVIDER=obscura` 启用。
- **Obscura 命令组** — 新增 `cliany-site obscura` 命令：`install/use/status/clean/rollback/upgrade/doctor`。
- **多平台支持** — 为 `darwin-arm64`, `darwin-x86_64`, `linux-x86_64`, `windows-x86_64` 提供预构建二进制文件。
- **能力快照与特性门禁** — 浏览器提供者抽象层，支持显式能力路由。
- **注意**: `explore` 目前在 Obscura 下被门禁（暂不支持）。探索功能仍默认使用 Chrome。

### v0.10.0 新功能 (BREAKING)

> ⚠️ **BREAKING**: metadata schema v3 硬切换。v2 适配器必须进行迁移。  
> 运行 `cliany-site migrate --json` 以升级所有旧版适配器。

- **DOM 剪枝与复合控件** — 4 层 AXTree 剪枝（深度/数量/角色/压缩）+ 自动提取 `<select>` / `<input type=date>` / `<input type=file>` 选项元数据。减少 30-50% 的提示词 Token 消耗。
- **Lazy Adapter Registry** — `discover()` 仅读取 `metadata.json`；`get(domain, cmd)` 按需加载。CLI 启动速度提升 2-5 倍。
- **修复缓存** — 修复结果缓存于 `~/.cliany-site/adapters/{domain}/repair-cache.json`（每域名 LRU 100 条）。重复故障可跳过 LLM 调用。
- **网络与控制台捕获** — 探索阶段自动捕获网络请求（超过 1MB 停止）和控制台日志（500 条环形缓冲区），存储在 StepRecord 中。
- **能力路由** — 在探索时嗅探 API 端点；回放时自动在浏览器/API 间路由。通过 `--force-browser` 强制走浏览器模式。
- **`migrate` 命令** — `cliany-site migrate [--json] [--dry-run]` 扫描并升级所有旧版适配器至 schema v3，并保留 `.bak` 备份。
- **诊断模式** — `cliany-site --diagnose --json <domain> <cmd>` 在失败时触发 LLM 诊断，输出 `root_cause`（根本原因）+ `suggested_fix`（建议修复）。通过 `diagnose_if_enabled()` 内置于生成的适配器模板中。

### v0.9.x 新功能

- **Metadata Schema v2 硬切换** — 强制使用 schema_version=2，旧 adapter 自动拒绝并提示 `cliany-site explore <url> "<workflow>"` 重新生成
- **智能自愈 (`--heal`)** — AXTree快照 diff + selector 热修复，无需重新 explore；支持修复上限（cap）和旁路记录（sidecar）
- **静态校验 (`verify`)** — 不打开浏览器，检查 adapter schema、签名、依赖完整性；`cliany-site verify <domain> --json`
- **自描述端点 (`--explain`)** — `cliany-site --json --explain` 输出机器可读的 Agent 契约，便于自动化集成
- **AGENT.md 自动改写** — 项目 AGENT.md 含哨兵+hash，新功能上线自动改写，保持 agent 契约最新
- **原子命令系统** — generated commands 调用可复用的 atom commands，而非内嵌 CDP 操作，跨适配器共享
- **统一信封 (`ok()`)** — 所有内置命令使用统一 `{ok, data, error, meta}` 输出格式
- **Doctor 扩展健康检查** — 涵盖 registry / legacy adapter 检测 / agent-md 一致性验证
- **断点续执行 (`--resume`)** — adapter 命令失败后记录断点，支持从断点恢复；`cliany-site <domain> <command> --resume`

## 快速开始 (v0.11.0+)

首次上手建议先走 [10 分钟成功路径](docs/quickstart-10min.md)：从安装、运行 `doctor` 到查看维护中的案例；跑通后可通过 `Real Demo Case Proposal` 路径贡献新的公开只读案例。

后续规划可看面向用户的 [公开路线图](docs/public-roadmap.md) 和面向维护者的 [Q3 路线图](docs/roadmap-2026-q3.md)。

### 安装

```bash
# PyPI 安装
pip install cliany-site

# 或源码安装
git clone https://github.com/pearjelly/cliany.site.git
cd cliany.site
pip install -e .
```

### 基础流程

```bash
# 环境确认
cliany-site doctor --json

# explore 前：真实调用一次 provider 做 live preflight
cliany-site doctor --llm-live --require-capability generate_adapters --json

# 查看维护中的真实 demo 案例
cliany-site cases --json
cliany-site cases --status candidate --promotion-plan
cliany-site cases --json --status candidate --promotion-plan
cliany-site cases --case-id pypi-project-search --json
cliany-site cases --case-id pypi-project-search --issue-template
cliany-site cases --case-id pypi-project-search --evidence-bundle
cliany-site cases --case-id pypi-project-search --evidence-bundle --json

# 探索网页工作流（需要 LLM）
cliany-site explore "https://github.com" "搜索后查看结果" --json

# 查看已生成的命令
cliany-site list --json

# 执行已生成的命令（无需 LLM）
cliany-site github.com search --query "cliany-site" --json

# 静态校验
cliany-site verify github.com --json

# 查询 Agent 契约
cliany-site --json --explain
```

### 配置

```bash
# LLM Provider（二选一）
export CLIANY_LLM_PROVIDER=anthropic
export CLIANY_ANTHROPIC_API_KEY="sk-ant-..."

# 或 OpenAI
export CLIANY_LLM_PROVIDER=openai
export CLIANY_OPENAI_API_KEY="sk-..."

# 实验性：Obscura 浏览器提供者
# export CLIANY_BROWSER_PROVIDER=obscura
```

启动 CLI 前设置 `CLIANY_RUNTIME_HOME`，可把试跑的 adapter、Session、缓存和录制放到独立目录；`demo` 的安装、验证与查询子进程会使用同一目录。默认仍是 `~/.cliany-site`，Chrome 的 OS HOME 和系统凭据不随之改变。示例见[隔离运行数据](docs/quickstart-10min.md#可选隔离运行数据)。

也支持 `.env` 文件配置，查找顺序：`~/.config/cliany-site/.env` → 所选运行目录的 `.env`（默认 `~/.cliany-site/.env`）→ 项目目录 `.env` → 环境变量。

如果 `explore --json` 返回 `E_LLM_UNAVAILABLE`，先读 `error.details.retryable`。为 `true` 时可以稍后重试，并检查所选服务的状态；为 `false` 时，先检查请求和服务配置再重试。`status_code` 和 `phase` 提供上下文；如果有 `reason`，可区分连接失败、超时和请求被拒绝，不会回显上游正文。这不代表 adapter 或 AXTree selector map 已损坏。见[模型失败诊断](docs/llm-retry-diagnostics.md)。

OpenAI 兼容客户端使用 120 秒网络操作超时，并关闭 SDK 内部重试。探索仍通过现有外层循环重试，JSON 模式在 stderr 输出尝试与退避事件；doctor 只做一次显式预检。这不是整个流程的 120 秒总时限：响应分块、重试和多个工作流阶段都可能延长耗时，重试也可能产生额外模型费用。验证结果与限制见[集成证据](docs/user-evidence/2026-10-08-request-budget-integration.md)。

从 v0.16.378 起，[命令信封计时](docs/command-envelope-timing.md)定义可选的 `meta.duration_measured` 标记。只有显式 `true` 才表示已测量调用时段；旧版或手工构造的元数据没有该标记时，不能用于延迟判断。SDK/HTTP 继续使用各自的旧信封格式。这是计时正确性修正，不代表工作流变快。

从 v0.16.379 起，首次 `explore` 遇到仅有提取/快照辅助文件的目录时，会保留实测起始 URL 和模型并新建 adapter，不再误走空 adapter 合并。不会重写已有 adapter。[返回值与首次生成复核](docs/user-evidence/2026-10-09-returned-value-and-first-generation-review.md)分别记录该修复、结果上限、provider 长等待与尚未完成的独立用户验收。

从 v0.16.380 起，新生成的提取会保存实测语义目标，回放时先查找当前页面再读取。结果区域改名后可按语义重新定位；缺失区域不能冒充合法零匹配。新语义 adapter 需要支持该能力的运行时，已有 adapter 不会自动迁移。原生列表/表格支持、无法消除的定位歧义及 100 行上限仍是明确边界。见[语义提取目标](docs/semantic-extract-targets.md)。

从 v0.16.385 起，探索会在执行和录制前拒绝当前页面的歧义控件计划。有当前只读 AX 候选时，纯提取回合也必须使用实测且可唯一重定位的目标；两项检查共用原步数预算内的一次规划修正，不录制拒绝动作，不改变命令动作索引。修正可能增加模型费用；导航与提取混合回合仍使用原有实时校验，未来布局变化和旧 adapter 不会自动修复。见[失败定位与真实工作流检查](docs/user-evidence/2026-10-12-semantic-plan-review.md)。

从 v0.16.381 起，实测 HTTP 状态优先于正文中的网关关键词，被拒绝的模型请求不再重复调用。CLI/live doctor 保留认证失败类型；重试警告和可选的单次错误事件使用固定摘要，不回显上游正文。见[失败与重试诊断](docs/llm-retry-diagnostics.md)；这不代表成功请求提速或 provider 持续可用。

一台 macOS 维护机上，空的临时 OS `HOME` 会让 Chrome 的 CDP 探测成功、HTTP 导航却超时。保留正常 OS `HOME`，用 v0.16.376 起提供的 `CLIANY_RUNTIME_HOME` 选择空的 CLI 运行目录；浏览器 profile 须另行隔离，手动管理 Chrome 时只连接该测试实例专用的 loopback `--cdp-url`。这个目录设置不会隔离已有 CDP 浏览器、XDG 模型配置或系统凭据。见[有界 CDP 对照](docs/user-evidence/2026-10-04-synthetic-home-cdp-controls.md)；具体 Chrome 原因和独立首次用户验收仍未完成。

### 实验性：Obscura 浏览器提供者

Obscura 是一个轻量级浏览器提供者，目前处于**实验性**阶段。探索功能仍默认使用 Chrome。

> **注意**: Obscura 暂不支持 `explore` (AXTree/Accessibility)。请将其用于执行现有适配器或轻量级导航任务。

#### 支持平台
- `darwin-arm64` (Apple Silicon)
- `darwin-x86_64` (Intel Mac)
- `linux-x86_64`
- `windows-x86_64`

#### 设置与使用
```bash
# 1. 安装 Obscura 二进制文件 (版本 >= 0.1.0)
cliany-site obscura install 0.1.0 --json

# 2. 启用 Obscura 作为提供者
export CLIANY_BROWSER_PROVIDER=obscura

# 3. 检查状态
cliany-site obscura status --json

# 4. 切回 Chrome
unset CLIANY_BROWSER_PROVIDER
```

更多详情请参阅 [Obscura 实验性指南](docs/walkthroughs/obscura-experimental-guide.md)。

### 验证环境

```bash
cliany-site doctor --json
cliany-site doctor --llm-live --require-capability generate_adapters --json
```

默认 `doctor` 只检查本地配置、CDP、目录和 key，不会真实调用 LLM provider。`data.summary.ready_for_explore` 与 `data.summary.capabilities.generate_adapters.local_ready` 仍只表示本地配置可用；`local_blockers` 只解释这些本地前提，`live_blockers` 独立描述未运行或失败的 provider 预检。自动化必须读取 `data.summary.ready_for_live_explore=true`（或等价 capability 字段）才可放行真实 `explore`。因此 provider 出现可重试故障时，可以同时看到 `local_ready=true`、整体 `ready=false` 和 `live_blockers=["llm_live"]`；`next_step` 会给出严格重试命令。准备运行耗时较长的 `explore` 前，使用 `--llm-live --require-capability generate_adapters` 执行严格 provider 门禁；服务不可用会以非零结果返回 `E_LLM_UNAVAILABLE`，完整检查数据保留在 `error.details`。普通 `doctor --json` 在硬检查失败时也返回稳定错误码，例如 CDP 不可用时为 `E_CDP_UNAVAILABLE`，不会退回通用 `E_UNKNOWN`。

## 使用示例

### 基础流程

```bash
# 1. 探索工作流
cliany-site explore "https://github.com" "搜索仓库并查看 README" --json

# 2. 查看已生成命令
cliany-site list --json

# 3. 执行生成的命令
cliany-site github.com search --query "browser-use" --json
```

### 结构化抽取质量

```bash
# 从当前浏览器页面抽取卡片数据
cliany-site browser extract \
  --selector ".result-card" \
  --mode list \
  --fields-json '{"title": ".title", "url": "a@href"}' \
  --json

# 如果所有行为空或关键字段缺失，则直接失败
cliany-site browser extract \
  --selector ".result-card" \
  --mode list \
  --fields-json '{"title": ".title", "url": "a@href"}' \
  --strict-quality \
  --json
```

不带 `--mode` 时，`browser extract` 读取当前页面正文或 `--selector` 指定的元素。`--format text` 返回可见文本，`--format markdown` 转换所选 HTML，`--format json` 将所选元素的文本解析为 JSON。未找到元素返回 `E_SELECTOR_NOT_FOUND`；JSON 无法解析返回 `E_PARSE_FAILED`。

结构化抽取响应会包含 `data.quality`。生成的 `list-`、`search-`、`read-` 和 `extract-` adapter 命令，以及包含 `extract` action 的任何命令，都会以这份摘要兑现读取语义。它们的 `expects_nonempty` 默认值为 `true`：零条数据、关键字段缺失和 partial 行都会返回 `E_EMPTY_RESULT`。只有零匹配本来就是合法结果时，命令才可声明 `expects_nonempty=false`；此时零匹配返回 `ok=true`，但仍保留 `data.quality` 作为机器可读的行数和数据质量信号。失败的结构化对象行还会在 `data.quality.field_blank_rows` 中按字段列出受影响的 1 起始行号，让用户无需猜测即可定位字段映射或页面内容问题。对某个命令重新运行 `explore` 会把该规则应用到新生成的代码，但不会静默改写已安装的旧 adapter。即使允许零匹配，关键字段缺失和关键字段部分缺失的 partial 结果仍然失败，让自动化能够区分“命令执行了”“预期没有匹配数据”和“数据需要复核”。

### 会话式探索（v0.8）

```bash
# 交互式探索（每步确认）
cliany-site explore "https://github.com" "搜索仓库" --interactive

# 增量扩展已有适配器
cliany-site explore "https://github.com" "查看 Issues 列表" --extend github.com

# 回放探索录像
cliany-site replay github.com --step
```

### Python SDK

从 v0.16.382 起，SDK/HTTP 首次生成按核心文件识别已有 adapter，辅助提取目录不再丢失起始 URL 路径与模型记录。结构化模型服务异常返回安全的 `E_LLM_AUTH_FAILED` 或 `E_LLM_UNAVAILABLE` 信封，保留 retryability/status；HTTP 对上游依赖返回 503，不代表调用者登录失败。重试前先读取 `retryable`，旧生成文件和信封形状不自动改写。见[限定范围的失败契约](docs/llm-retry-diagnostics.md#sdk-and-http-from-v016382)。

从 v0.16.383 起，SDK/HTTP 在浏览器工作前以 `E_INVALID_PARAM`（HTTP JSON 400）拒绝生成命令未声明的参数名，包含 dry-run。请使用录制的原始参数名，拼错不能静默改用默认值；详情只列出 `unknown_params` 与 `allowed_params` 名称，不回显参数值。旧 `command_defs` 与参数值转换保持不变。见[输入完整性复现](docs/user-evidence/2026-10-10-sdk-parameter-integrity.md)。

```python
import asyncio

from cliany_site.sdk import ClanySite


async def main():
    async with ClanySite() as cs:
        result = await cs.verify("github.com")

    if not result["success"]:
        error = result["error"] or {}
        raise RuntimeError(f"{error.get('code')}: {error.get('message')}")

    print(result["data"]["results"][0])


asyncio.run(main())
```

SDK 方法统一返回 `{success, data, error}` 信封。`doctor()` 现在复用 CLI 的结构化 `checks` 与 `summary` 契约，包含稳定的硬阻塞错误码和 `error.details` 诊断。默认不会调用 provider；只有自动化在 `explore` 前确实需要 live preflight 时，才传入 `doctor(llm_live=True, require_capability="generate_adapters")`。`llm_live` 必须是实际 Python 布尔值：字符串、数字和 `None` 会在 CDP 或 provider 检查前返回 `E_INVALID_PARAM`，不会让 truthy 字符串意外启动 live preflight。`explore(url, workflow_description)` 要求 workflow 是非空文本，`navigate(url)` 只接受无空白、带 host 的 HTTP(S) URL；非法输入会在创建 explorer 或浏览器 session 前返回错误信封。直接 SDK 的控制参数同样严格：`explore(force=...)`、`execute(..., params=..., dry_run=..., sandbox=...)` 与 `list_adapters(detail=...)` 会在 adapter 查找或浏览器工作前以 `E_INVALID_PARAM` 拒绝畸形值；`save_session(domain)` 只接受可带合法端口的主机名，会在打开 Chrome 前拒绝凭据、路径、空白和无效端口；同步 `execute()` 也支持 `sandbox=True` 并转发同一条本地预检。`verify(domain)` 与 `cliany-site verify <domain> --strict` 使用相同的严格静态检查：metadata、生成模块安全、manifest 完整性，以及 `commands.py` 是否真正导出可加载的 Click group；它不会连接 Chrome 或 LLM。adapter 目录、`metadata.json`、`commands.py`、manifest 或 manifest 声明文件若为符号链接，会在读取内容或导入模块前以 `security_issue` 拒绝。根 CLI 直接执行 adapter 命令也会在导入 `commands.py` 前运行生成模块源码扫描：禁用模式和非 UTF-8 模块返回 `E_VERIFY_STATIC` / `security_issue`。存在 manifest 时，它还会校验每个声明文件的哈希；失配返回 `E_VERIFY_STATIC` / `manifest_error`。未安装 adapter 返回 `ADAPTER_NOT_FOUND`，静态校验失败返回带 `data.results` 兼容诊断的 `E_VERIFY_STATIC`。调用 `explore` 前仍需先通过严格的 live provider 预检；仅有配置过的凭据并不能证明 adapter 生成当前可用。

同步 `save_session(domain, cdp_url=..., headless=...)` 与 `await ClanySite(...).save_session(domain)` 使用同一条主机校验和浏览器配置路径，不会绕过 Chrome 或 session 安全检查。

## 体验真实演示

以下适配器可在 [GitHub Release v0.14.1](https://github.com/pearjelly/cliany.site/releases/tag/v0.14.1) 的资源中下载。
可维护案例索引见 [cases/README.md](cases/README.md) 与 [cases/manifest.json](cases/manifest.json)。
下面的安装命令使用已发布的 HTTPS 资源及其 release SHA-256；只想检查包时，可先追加 `--dry-run --json`，不会安装。
若由 doctor 引导 active demo，执行 `data.summary.demo_adapter_quickstart.recommended_commands`，不要直接执行兼容字段 `commands`：它使用 `verify --strict`，静态校验失败（包括缺失或不可加载的 `commands.py`）会以非零退出，顺序脚本不会继续执行后面的只读命令。安装目标已占用时它从这个门禁开始，绝不会自动覆盖；兼容字段 `verify_command` 仍保留诊断性、退出码为零的报告路径。
可以运行 `cliany-site cases --json`，直接从 CLI 查看 active demo、candidate 工作流、离线验证命令和 candidate 晋级下一步；`promotion_evidence_summary.primary_next_task` 会把自动化指向第一个待推进的 candidate 任务，`promotion_evidence_summary.primary_next_task_acceptance_criteria` 会直接给出该任务必须贴上的完成证据。追加 `--promotion-plan` 可直接输出所有匹配 candidate 的晋级队列；同时加 `--json` 可读取 `promotion_plan.primary_next_item`、`promotion_plan.primary_runbook`、`promotion_plan.primary_issue_template_command`、每个 candidate 的首要任务、预期 release asset 名称 `expected_adapter_package`、每个 candidate 的 `issue_template_json_command` 和未完成 `task_queue`。使用 `cliany-site cases --case-id pypi-project-search --json` 可以展开单个案例的验证和晋级详情，包括 `promotion_command_plan_summary`；去掉 `--json` 时会输出适合复制交接的 Promotion Tasks。candidate human handoff 现在也会渲染 `preflight_required`、`preflight_blocker` 和 `runbook_first`，让贡献者在开始真实 `explore` 前先看到 live LLM gate。追加 `--issue-template` 可直接打印带 Acceptance Criteria、`expected_adapter_package`、`Primary Runbook`、LLM preflight `Command SHA-256`、`Promotion Command Plan Summary`、`Promotion Command Plan` 的 `command_sha256` 子行和 `source` / `missing` 元数据、标准 LLM/doctor blocker comments 和 `Doctor Preflight Evidence Fields` 的 candidate 晋级 GitHub issue body；同时加 `--json` 会额外输出 `issue_template_promotion_command_plan_summary`，以及带同一组 acceptance、runbook、preflight 字段、结构化 `doctor_preflight_evidence_template` 映射和 `doctor_preflight_evidence_template_field_count` / `doctor_preflight_evidence_template_sha256` 的 `issue_template_primary_task`，让自动化不用解析 Markdown 就能读取首要待补证据任务。追加 `--evidence-bundle` 可输出结构化本地证据清单；再加 `--json` 可得到机器可读的 evidence bundle，其中 `promotion_command_plan_summary` 会汇总命令数量、缺失数量和 all-declared 状态，`promotion_command_plan` 会先列出 `llm_live_preflight`，再列出 adapter package、metadata validation 和 online smoke 的执行命令，并为每条命令提供 `promotion_command_plan[*].command_sha256` 漂移检查；`primary_next_task_runbook` 与 `primary_next_task_runbook_first_command` 会给出当前首要任务的有序 checklist 和第一条应执行命令，adapter package 任务会带 `llm_live_preflight_required`、`llm_live_preflight_command_sha256`、`doctor_preflight_evidence_fields`、`doctor_preflight_evidence_template` 与模板 count/hash 别名，`expected_adapter_package` 会给出应上传/校验的包名模板，`acceptance_criteria` 会列出每个证据任务必须附上的完成证明。运行 `python scripts/plan_next_iteration.py --issues-dir /tmp/cliany-candidate-issues` 可生成可审阅的候选 issue artifacts；planner JSON 会输出 `candidate_promotions[*].issue_template_command`、`candidate_promotions[*].issue_template_json_command`、`candidate_promotions[*].promotion_command_plan_summary`、`candidate_promotions[*].doctor_preflight_evidence_template` 与模板 count/hash 别名，`issue-metadata.json` 和 artifacts README 也会把同源的 Issue Template / Issue Template JSON 交接命令、`promotion_command_plan_summary`、`Primary Evidence Status`、`Primary Acceptance Criteria`、`primary_next_task_acceptance_criteria`、compact 的 `case_promotion_evidence_primary_runbook_steps` / hash 字段、`case_promotion_evidence_primary_runbook_first_command`、`case_promotion_evidence_primary_llm_live_preflight_required`、`case_promotion_evidence_primary_llm_live_preflight_command_sha256`、`case_promotion_evidence_primary_llm_live_preflight_blocker_comment`、`case_promotion_evidence_primary_doctor_preflight_blocker_comment`、`case_promotion_evidence_primary_doctor_preflight_evidence_template_sha256`、`case_promotion_doctor_preflight_evidence_template_sha256`、`doctor_preflight_evidence_fields`、`required_labels`、`required_label_count`、`required_labels_sha256`，以及 `case_promotion_llm_live_preflight_evidence_fields` 的数量和 hash 别名一起展示，便于维护者先比较 artifact 是否漂移。Candidate 晋级会把 `summary.capabilities.run_browser_workflows.ready=false`、`summary.llm_live_preflight.ready=false`、`generate_adapters.ready=false` 或任意 `llm_live` warning/error（例如 `E_LLM_UNAVAILABLE` provider connection failure）视为 blocker 证据，此时保持 `adapter_package` pending 或 blocked，不伪造 adapter package 证明。
candidate 的 human 输出会把未来 adapter 命令标记为“当前不可运行”；只有完成包发布、安装并通过 `verify --strict` 后它才可执行，绝不会把它当作 active demo 的快速命令。
`--promotion-plan --json` 还会把 doctor template 漂移元数据同步到 `promotion_plan.primary_doctor_preflight_evidence_template_field_count`、`promotion_plan.primary_doctor_preflight_evidence_template_sha256`、`promotion_plan.primary_llm_live_preflight_command_sha256`、每个 candidate 的 `primary_doctor_preflight_evidence_template_sha256`，以及每个未完成 `task_queue[*].doctor_preflight_evidence_template_sha256` / `task_queue[*].llm_live_preflight_command_sha256`；只读取候选队列的机器人不用打开完整 evidence bundle，也能比对当前 doctor 证据契约。
`scripts/validate_cases.py --json` 也会在 `promotion_evidence_summary.primary_next_task.doctor_preflight_evidence_template_sha256` 暴露同源漂移信号；`scripts/validate_cases.py --report` 会在 Candidate Promotion Evidence Summary 表格中渲染 `primary_doctor_preflight_evidence_template_field_count` 与 `primary_doctor_preflight_evidence_template_sha256`；纯文本 `scripts/validate_cases.py --strict` 也会打印 `promotion_evidence_primary_doctor_preflight_evidence_template_field_count`、`promotion_evidence_primary_doctor_preflight_evidence_template_sha256` 和 `promotion_evidence_primary_llm_live_preflight_command_sha256`，方便只保存 stdout 的验证日志直接比对。
`doctor_preflight_state_fields` 契约固定包含 `preflight_state.status`、`preflight_state.ready_for_adapter_package`、`preflight_state.primary_reason`、`preflight_state.reason_codes` 和 `preflight_state.next_action`；`doctor_preflight_state_statuses` 只允许 `ready`、`blocked` 与 `missing_fields`，因此只看 README 的维护者也能判断应继续真实 `explore`，还是先把 blocker evidence 贴回 issue。带 `--doctor-json` 的 evidence bundle 还会分别输出 `doctor_preflight_evidence_missing_count` / `doctor_preflight_evidence_missing_fields` 与 `doctor_preflight_evidence_null_count` / `doctor_preflight_evidence_null_fields`：前者表示 selector 不存在，后者表示字段存在但值为 JSON `null`，连接级失败不会再与 schema 漂移混在一起。
`--issue-template` 还会输出 `Doctor Preflight Evidence Template`，为每个 doctor preflight 字段提供可粘贴 `cliany-site doctor --llm-live --require-capability generate_adapters --json` 结果的占位符，方便在 `E_LLM_UNAVAILABLE` 或 CDP blocker 时直接补齐 issue 证据。

如需让已开放的 candidate issue 保持与当前严格交接一致，运行 `python scripts/audit_candidate_issues.py --repo pearjelly/cliany.site --json`。默认只读，会连同 body hash 报告 `current`、`stale`、`missing`、`duplicate` 与未被当前 manifest 识别的 `unexpected` issue；非 JSON 的人工报告还会直接给出 unexpected issue 的实际标题和 URL，维护者无需先解析 JSON 才能定位 blocker。只有审阅 stale body 并先解决其余状态后才使用 `--apply --confirm-rewrite`，工具不会创建、关闭或提前晋级 issue。

如果审计期间 GitHub API 或网络不可用，JSON 结果会返回可重试的 `E_GITHUB_UNAVAILABLE` 和下一步动作。此时只能说明尚未读取远端 issue 状态，不能把它判为 `missing`，也不要运行 `--apply`；待远端读取成功后再审计。

Doctor evidence 契约包含 `summary.capabilities.generate_adapters.local_ready` 和 `summary.capabilities.generate_adapters.local_blockers`。它们能在 live provider 被阻塞时说明本地前提是否健康，但不能替代 candidate `explore` 所需的 `summary.llm_live_preflight.ready=true` 门禁。

当审计报告某个 candidate issue 为 `missing` 时，读取条目中的 `issue_template_command`（例如 `cliany-site cases --case-id pypi-project-search --issue-template --json`），审阅生成的正文后再决定是否手工创建；审计只提供交接，不会创建公网 issue。

如果 GitHub GraphQL 请求以 `EOF` 结束，审计会返回可重试的 `E_GITHUB_UNAVAILABLE`，不会合成 issue 状态；等待远端 API 恢复后重试，远端 issue 列表未成功读取时不要执行修改。

### SuiteCRM Demo (企业 CRM)
```bash
# 1. 安装适配器
cliany-site market install https://github.com/pearjelly/cliany.site/releases/download/v0.14.1/demo.suiteondemand.com-0.14.1.cliany-adapter.tar.gz --sha256 1671dd92d3828cecb1f04f41eefceb7bdc727d0dee1f35d4f14ca360432ced31

# 2. 在登录或回放前严格校验已安装的 adapter
cliany-site verify demo.suiteondemand.com --strict --json

# 3. 登录 (会打开浏览器 — 请使用 https://demo.suiteondemand.com/ 提供的 demo 账号)
cliany-site login https://demo.suiteondemand.com/

# 4. 查询账户 (登录后无需开启浏览器)
cliany-site demo.suiteondemand.com list-accounts --limit 5 --json
```

### ASF Jira (任务追踪)

已发布的 PyPI v0.16.368 CLI 在全新 HOME 重复固定哈希首跑，返回 5 条只读 Spark issue；第二次运行复用已校验的 adapter。详见[日期化审计](docs/user-evidence/2026-10-02-jira-pypi-demo-audit.md)。第三方站点可用性与 issue 总数可能变化。

```bash
cliany-site market install https://github.com/pearjelly/cliany.site/releases/download/v0.14.1/issues.apache.org-0.14.1.cliany-adapter.tar.gz --sha256 ad5867d361f372914c536fb59c8f26837af96ed407859cf69dc8464922f05319
cliany-site verify issues.apache.org --strict --json
cliany-site issues.apache.org list-issues --project SPARK --limit 5 --json
```

### ASF Confluence (Wiki)

历史 v0.14.1 包使用精确标题过滤，关键词搜索返回空结果。维护中的 v0.16.365
只读包已通过公开资产固定哈希安装、严格校验和查询验收，案例现为 active。
已有同名 adapter 不会自动覆盖；先用
`--dry-run --json` 查看替换计划，确认后才显式使用 `--force`。

```bash
cliany-site market install https://github.com/pearjelly/cliany.site/releases/download/v0.16.365/cwiki.apache.org-0.16.365.cliany-adapter.tar.gz --sha256 85ab3e918f32070fd69ae2947e69530b936a9d6655588d5153612d2686cac84f
cliany-site verify cwiki.apache.org --strict --json
cliany-site cwiki.apache.org search-pages --space SPARK --query "release" --json
```

### ASF Jenkins (构建状态)

历史 v0.14.1 包缺少 schema v3 必填元数据。维护版 v0.16.367 只读包已通过公开
Release 资产和 PyPI CLI 的独立验收：固定哈希安装、严格校验并返回 5/106 条顶层
job，案例现为 active。已有 adapter 不会自动覆盖；见[公开验收记录](docs/user-evidence/2026-10-02-jenkins-public-package-audit.md)。

```bash
cliany-site market install https://github.com/pearjelly/cliany.site/releases/download/v0.16.367/builds.apache.org-0.16.367.cliany-adapter.tar.gz --sha256 10ac9f4dc1ce2b4cc364d9fe9517e1ecabd50743885f404040abf8fc248ef18b
cliany-site verify builds.apache.org --strict --json
cliany-site builds.apache.org list-jobs --limit 5 --json
```

> **免责声明**：以上 demo 站点由第三方维护，可能临时不可用。cliany-site 仅提供 CLI 适配层，不控制 demo 数据或可用性。


### HTTP API

#### 沙箱预检

新生成 adapter 的命令会在任何 atom 子命令启动前兑现根 `--sandbox`。SDK 可调用 `execute(domain, command, sandbox=True)`，HTTP `POST /execute` 接受布尔字段 `sandbox`。参数替换后的动作会在 Chrome 启动前做本地检查；跨域导航、危险 URL scheme、JavaScript 执行或下载返回 `E_SANDBOX_VIOLATION` / `422`。这条本地结果不代表 Chrome、LLM 或第三方工作流已就绪。

```bash
# 使用默认 Chrome 连接启动本地 API 服务
cliany-site serve --port 8080

# 让 cliany-site 为这个服务启动无头 Chrome
cliany-site --headless serve --port 8080

# 或复用已经运行的远程 CDP 浏览器
cliany-site --cdp-url "ws://chrome:9222" serve --port 8080

# 调用 API
curl -i http://localhost:8080/health
# {"status":"ok","service":"cliany-site","version":"<installed-version>"}
curl -i http://localhost:8080/doctor
# 自动化在 explore 前可显式运行 live provider 预检
curl -i "http://localhost:8080/doctor?llm_live=true&require_capability=generate_adapters"
curl -i http://localhost:8080/adapters
# 集成需要 adapter 元数据时显式请求 detail
curl -i "http://localhost:8080/adapters?detail=true"
curl -i "http://localhost:8080/verify?domain=github.com"
curl -X POST http://localhost:8080/explore \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com", "workflow": "搜索仓库"}'
```

`GET /health` 用于确认 HTTP 服务可访问，并返回服务名和已安装包版本。它只是 liveness probe，不代表 CDP 或 LLM provider 已就绪；`GET /doctor` 会返回与 CLI 相同的结构化 checks、summary、稳定硬阻塞错误码和修复建议。默认不会联系 provider，只有显式 `llm_live=true` 才会调用；`require_capability=generate_adapters` 必须同时使用该参数。`GET /adapters?detail=true` 会返回 adapter 元数据。`llm_live`、`detail`、`require_capability` 与 `domain` 各只能出现一次；`llm_live` 与 `detail` 只接受 `true`/`false`、`1`/`0` 或 `yes`/`no`。非法布尔值或重复键返回 `400`，不会静默改变响应形状、所选能力或 adapter domain。Chrome、LLM 或指定能力暂不可用时返回 `503`。浏览器路径三选一：`--headless` 为当前服务启动 Chrome，`--cdp-url` 连接已有远程 Chrome；两者都是全局选项，不能写在 `serve` 之后。

`GET /verify` 必须提供且只能提供一个安全的 `domain` 查询参数，并且只运行严格静态 adapter 检查，不会连接 Chrome 或 LLM。重复 `domain` 返回 `BAD_REQUEST` / `400`；无效目录名返回 `E_INVALID_PARAM` / `400`；不存在的 adapter 返回 `404`；已安装但不安全、缺失、无法读取、无法加载或核心文件为符号链接的 adapter 返回 `E_VERIFY_STATIC` / `422`，应先运行 `cliany-site verify <domain> --strict --json` 修复。`POST /execute` 在启动浏览器前使用同一套本地静态契约：它会在读取或导入前拒绝符号链接 adapter 目录、metadata、命令模块或 manifest；若 manifest 存在，其声明文件必须是普通文件且哈希匹配。这不代表 Chrome、LLM 或第三方工作流已经就绪。写操作端点只接受 JSON 对象，未知字段会返回 `BAD_REQUEST` / `400`：`POST /explore` 只接受 `url`、`workflow`、兼容旧调用的 `workflow_description` 与 `force`；`POST /execute` 只接受 `domain`、`command`、`params`、`dry_run` 与 `sandbox`；`POST /login` 只接受 `url`。`params` 必须是对象，`force` / `dry_run` / `sandbox` 必须是布尔值，必填的 `url`、`workflow`、`domain` 与 `command` 必须是非空字符串。对 `POST /explore` 与 `POST /login`，`url` 还必须是不含空白、带 host 的 `http` 或 `https` URL；不支持的 scheme、缺失 host 或畸形 URL 会在 SDK 或浏览器启动前返回 `BAD_REQUEST` / `400`。直接调用 `ClanySite.explore()` 或 `ClanySite.login()` 使用同一 URL 契约，并会在创建 explorer 或浏览器 session 前返回 `INVALID_URL`。数组、对象或空白字符串会在进入 SDK 前返回 `BAD_REQUEST` / `400`，不会让畸形 JSON 变成意外的服务端错误。其他响应保留 SDK 信封：`503` 表示 Chrome 或 LLM 依赖暂不可用，`500` 表示意外的服务端失败。

### YAML 工作流编排

```yaml
# workflow.yaml
name: GitHub 搜索流程
steps:
  - name: 搜索仓库
    adapter: github.com
    command: search
    params:
      query: "cliany-site"
  - name: 查看详情
    adapter: github.com
    command: view
    params:
      repo: "$prev.data.results[0].name"
```

```bash
cliany-site workflow run workflow.yaml --json
cliany-site workflow validate workflow.yaml --json
```

### 批量执行

```bash
# 从 CSV 批量执行
cliany-site workflow batch github.com search data.csv --concurrency 3 --json
```

### 适配器市场

运行时目录、`.cliany-adapter.tar.gz` 包格式、兼容性约束与回滚流程见 [Adapter 生命周期与包格式](docs/adapter-lifecycle.md)。

```bash
# 打包适配器
cliany-site market publish github.com --version 1.0.0 --json

# 预检本地适配器包（不写入运行时目录）
cliany-site market install ~/.cliany-site/packages/github.com-1.0.0.cliany-adapter.tar.gz --dry-run --json

# 预检或安装发布者提供的远程包（必须固定 SHA-256）
cliany-site market install https://publisher.example/releases/github.com-1.0.0.cliany-adapter.tar.gz --sha256 <64-hex-sha256> --dry-run --json

# 成功的 dry-run 只校验包；在运行 verify <domain> 前，移除 --dry-run 完成安装。

# 查看 dry_run、package_sha256、version、installed_version、files、would_replace、would_create_backup 和 requires_force 后再安装
# requires_force 为 true 时，以 would_replace 确认存在性，并在可用时比较 version 与 installed_version；dry-run 仍未写入，只有明确要替换已安装 adapter 时才添加 --force。
cliany-site market install ~/.cliany-site/packages/github.com-1.0.0.cliany-adapter.tar.gz

# 回滚
cliany-site market rollback github.com
```

发布成功 JSON 中的 `data.package_sha256` 是完成归档的 64 个字符小写十六进制 SHA-256 摘要。将该值交接给安装方，并填入远程包的 `--sha256 <64-hex-sha256>` 参数。

## 命令参考

| 命令 | 参数 | 说明 |
|------|------|------|
| `doctor` | `[--json]` | 检查环境（CDP、LLM Key、目录结构） |
| `login <url>` | `[--json]` | 打开 URL 等待登录，保存 Session |
| `explore <url> <workflow>` | `[--json] [--interactive] [--extend <domain>] [--record]` | 探索工作流，生成 adapter |
| `list` | `[--json]` | 列出已生成的 adapter |
| `cases` | `[--case-id <id>] [--status <status>] [--detail] [--issue-template] [--evidence-bundle] [--promotion-plan] [--json]` | 列出维护中的真实 demo 案例和候选工作流 |
| `verify <domain>` | `[--json]` | 静态校验适配器 schema、签名、依赖完整性 |
| `migrate` | `[--json] [--dry-run]` | 迁移所有旧版适配器至 schema v3 |
| `replay <domain>` | `[--session <id>] [--step]` | 回放探索录像，终端展示每步截图和动作 |
| `check <domain>` | `[--json] [--fix]` | 检查适配器健康状态 |
| `tui` | | 启动 TUI 管理界面 |
| `serve` | `[--host] [--port]` | 启动 HTTP API 服务 |
| `market publish <domain>` | `[--version] [--json]` | 打包导出适配器 |
| `market install <source>` | `[--sha256] [--force] [--dry-run] [--json]` | 安装本地包，或安装带固定 SHA-256 的 HTTPS 包 |
| `market uninstall <domain>` | `[--json]` | 卸载适配器 |
| `market rollback <domain>` | `[--index] [--json]` | 回滚到备份版本 |
| `workflow run <file>` | `[--json] [--dry-run]` | 执行 YAML 工作流 |
| `workflow validate <file>` | `[--json]` | 验证工作流文件 |
| `workflow batch <adapter> <cmd> <data>` | `[--concurrency] [--json]` | 批量执行 |
| `report list` | `[--domain] [--json]` | 列出执行报告 |
| `report show <id>` | `[--json]` | 查看报告详情 |
| `<domain> <command>` | `[--json] [args...]` | 执行适配器中的命令 |

**全局选项：** `--json` `--verbose` `--debug` `--cdp-url <ws://host:port>` `--headless` `--sandbox` `--explain` `--force-browser` `--diagnose`

## 架构概览

```
cliany-site/src/cliany_site/
├── cli.py              # 主入口，SafeGroup 全局异常捕获
├── config.py           # 统一配置中心（环境变量 + .env）
├── errors.py           # 异常层级体系 + 错误码
├── response.py         # JSON 信封 {ok, data, error, meta} (v1)
├── logging_config.py   # 结构化日志（JSON format + 脱敏）
├── sdk.py              # Python SDK（同步 + 异步）
├── server.py           # HTTP API 服务（aiohttp）
├── security.py         # Session 加密（Fernet + Keychain）
├── sandbox.py          # 沙箱策略执行
├── audit.py            # 代码安全审计（AST 分析）
├── marketplace.py      # 适配器市场（打包/安装/回滚）
├── browser/            # CDP 连接 + AXTree + Chrome 启动 + iframe
├── explorer/           # LLM 工作流探索 + 原子提取 + 验证
├── codegen/            # 代码生成（模板/参数推导/去重/合并）
├── workflow/           # YAML 编排 + 批量执行
├── commands/           # 内置 CLI 命令
└── tui/                # Textual 终端 UI
```

## 安全特性

- **Session 加密**：Fernet 对称加密，密钥存入系统 Keychain（macOS Keychain / Linux Secret Service），无 Keychain 时降级为文件密钥
- **沙箱模式**：对新生成 adapter，根 `--sandbox` 会在 atom 执行前预检初始 URL 与录制动作。SDK `execute(..., sandbox=True)` 和 HTTP `POST /execute` 的 `"sandbox": true` 使用相同边界；违反策略会在 Chrome 启动前返回 `E_SANDBOX_VIOLATION`
- **代码审计**：codegen 输出自动 AST 扫描，检测 `eval` / `exec` / `os.system` / `subprocess` 等危险调用

## 路线图 / Roadmap

当前迭代计划见 [docs/roadmap-2026-q3.md](docs/roadmap-2026-q3.md)。发布与提交节奏见 [docs/release-cadence.md](docs/release-cadence.md)：每天 1~3 个可验证版本，每周至少三天有提交记录。维护者可按 [每周维护者循环](docs/weekly-maintainer-loop.md) 选择下一块可验证发布切片，并读取 `scripts/release_readiness.py --json`、`scripts/check_release_cadence.py --json` 或 `scripts/check_release_publication.py --json` 中各自可用的 `next_actions`、`primary_next_action`、`weekly_commit_cadence_ok`、`release_count_today`、`max_daily_releases`、`daily_release_limit_ok`、`daily_release_cap_blocked` 与 `daily_release_resume_date`，同时确认最新本地 tag 是否已经公开可见。`daily_release_capacity_remaining` 仅由 `scripts/check_release_cadence.py --json` 的 cadence report 输出；`daily_release_limit_ok` 继续仅表示现有 tag 数量没有超额，当 `daily_release_capacity_remaining=0` 时，即使当前数量尚未超额，自动化也必须暂停当天的新 tag。本周提交天数不足仍会作为 cadence next action 明确提示，但当天发版硬门禁由发布数量上限以及 tag/version/CHANGELOG/worktree 等必要检查决定；当 `daily_release_cap_blocked=true` 时，`scripts/release_readiness.py --json` 还会在下一次允许尝试 tag 的日期旁输出 `daily_release_resume_command` 和 `daily_release_resume_command_sha256`。tag workflow 完成后，`scripts/check_release_publication.py --remote --distribution --json` 还会核对 GitHub Release 与 PyPI 是否暴露目标版本；短暂的远端 Git 或 JSON 传输失败会有限重试，持续失败和 HTTP 响应仍是阻断证据。当 PyPI project latest 缓存滞后时，`distribution.pypi_latest_version`、`distribution.pypi_release_version` 和兼容字段 `distribution.pypi_version` 会说明版本专属 PyPI release 是否已经公开。自动化可比对 `next_actions_sha256`、`publication_blockers_sha256`、`publication_next_actions_sha256`、`publication_publish_commands_sha256`、`target_tag_commands_sha256`、`daily_release_resume_command_sha256` 和 `distribution.next_actions_sha256`，无需解析 Markdown report 就能检测发布动作是否漂移。

## 贡献指南 / Contributing

欢迎参与贡献！请查阅 [CONTRIBUTING.md](CONTRIBUTING.md) 了解开发环境搭建、代码规范和 PR 流程。

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for development setup, code style, and PR workflow.

首次贡献者可以从 [贡献者上手地图](docs/contributor-starter.md) 或 [Good First Issues](docs/good-first-issues.md) 候选清单开始；这两条路径默认不需要真实 LLM key，并附带本地验证命令。

## 限制说明

- 需要 Chrome/Chromium（自动启动或手动 `--remote-debugging-port=9222`）
- 需要有效的 LLM API Key（Anthropic 或 OpenAI）
- 生成的命令依赖页面 DOM 结构，大幅页面改版后可能需要重新 explore（小幅变化由模糊匹配和自愈机制处理）
- Session 不跨浏览器 Profile 共享
- 跨域 iframe 默认启用递归采集（可通过 `CLIANY_CROSS_ORIGIN_IFRAMES` 配置）

## 更新日志 / Changelog

查看完整更新日志：[CHANGELOG.md](CHANGELOG.md)

有关 v0.14.4 质量门禁的详细信息，请参阅[发布草案](docs/releases/v0.14.4-draft.md)。

See full changelog: [CHANGELOG.md](CHANGELOG.md)
