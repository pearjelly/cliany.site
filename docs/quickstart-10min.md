# 10 分钟成功路径

**目标：** 先确认 CLI 可用，验证一个已发布的只读 demo，再决定是否配置 LLM 生成自己的命令。

受邀做独立首次试用时，请用[固定版本试用步骤与反馈清单](first-use-trial.md)，保留首次失败，不用排障后的成功覆盖原结果；普通使用继续下方指南。

## 路径 A：先验证 CLI 并查看维护中的案例

这条路径优先验证安装、命令入口和维护中的公开案例。Jira 首跑案例使用其已发布 adapter 的公开只读 API，不要求先配置 LLM key 或 Chrome/CDP；生成自己的站点命令仍需要按 `doctor` 提示准备浏览器和模型。

### 1. 安装

```bash
pip install cliany-site
```

源码开发时：

```bash
git clone https://github.com/pearjelly/cliany.site.git
cd cliany.site
pip install -e ".[dev,test]"
```

### 2. 检查本机环境

```bash
cliany-site doctor
```

先看 human summary 中的三类提示。Chrome/CDP 或 LLM key 的提示不会阻塞本路径；它们会影响后续的 `login` 和 `explore`。

- `必须修复`：先处理，否则关键路径不可用。
- `建议处理`：建议处理；例如没有 LLM key 时仍可先查看维护中的案例。
- `诊断信息`：通常无需动作。

摘要中的 `下一步` 会直接告诉你当前应该配置 LLM key，还是先修复必须项。

普通 `cliany-site doctor` 不会输出 `data.summary` 字段，也不会真实调用 LLM provider；人类用户只需按它实际打印的命令顺序继续。自动化运行 `cliany-site doctor --json` 时，`ready_for_explore` 仍仅表示本地配置可用；只有 `ready_for_live_explore=true` 才能放行真实 `explore`。即使本地配置让摘要显示可以生成 adapter，运行 `explore` 前仍先执行 live preflight。

自动化脚本可以使用 JSON：

```bash
cliany-site doctor --json
```

如果在配置模型之前想先排查外部管理的 Chrome / WSS 连通性，可通过环境变量 `CLIANY_CDP_URL` 安全注入完整 WSS 地址后运行（`CLIANY_CDP_TIMEOUT` 默认为 `2.0` 秒，遇到延迟不确定的外部 WSS 可先放宽超时复测，再查地址和授权）：

```bash
CLIANY_CDP_TIMEOUT=15 cliany-site doctor --json
```

连接成功时（退出码 0、`ok=true`），从 `data.checks[]` 查找 `name == "cdp"`；硬检查失败时（退出码 1、`error.code == "E_CDP_UNAVAILABLE"`），从 `error.details.checks[]` 读取同一项。未配置模型时，即使 `cdp` 为 `ok`，`data.summary.ready_for_explore` 仍为 `false`。

需要能力门禁时运行：

```bash
cliany-site doctor --llm-live --require-capability generate_adapters --json
```

如果本机没有 Chrome/CDP，命令会以 `E_CDP_UNAVAILABLE` 退出；缺少当前探索 provider 的 LLM key 时以 `E_LLM_DISABLED` 退出；上游 401/403 认证失败时返回不可重试的 `E_LLM_AUTH_FAILED`，不回显响应正文；provider 网络或服务故障则返回 `E_LLM_UNAVAILABLE`。这些路径都会把完整 `checks`、`summary` 和 blockers 放在 `error.details`，方便脚本先修复正确依赖再重试；普通 `doctor --json` 在 Chrome/CDP 等硬检查失败时也使用同一套稳定错误码。

连接失败时可查看 `checks` 中 `llm_live.details.transport_reason`：例如 `tls_connection_closed` 表示 TLS 握手或传输中断，尚未得到 HTTP 响应，不能据此判断密钥是否有效。证书验证失败应修复信任链，不要关闭证书校验。

源码中的 `openai_base_url` 检查只报告 `details.configured`（是否设置了自定义地址），不再回显 `details.base_url`。地址无法解析时返回 `E_INVALID_PARAM`，理由为 `invalid_openai_base_url`，不会执行 live 请求。请在本机检查配置，只分享脱敏后的错误码和阶段，不要上传完整诊断。

重点看 `data.summary`：

- `must_fix`：先处理，否则关键路径不可用。
- `should_fix`：建议处理；例如没有 LLM key 时仍可先查看维护中的案例。
- `info`：诊断信息，通常无需动作。
- `capabilities`：按 `manage_adapters`、`run_browser_workflows`、`generate_adapters` 展示当前可用路径和 blockers。生成 adapter 时，`local_ready` / `local_blockers` 只表示本地前提，`live_blockers` 与 `ready_for_live_explore` 才表示真实 provider 门禁；provider 失败不会把已满足的本地前提改成未就绪，仍按 `next_step` 重跑严格命令。
- `recommended_next_step`：和 human 输出中的 `下一步` 一致，可用于脚本判断后续引导。
- `ready_for_existing_adapters`：当前环境是否可运行已有 adapter；和 human 输出的 `Existing adapter runtime ready` 一致。
- `ready_for_demo_adapters`：当前是否真的有可用的已发布 active demo adapter asset；只有它为 `true` 时，才执行 demo 快速路径。
- `case_catalog_quickstart`：可立即运行的案例目录命令；在获取到 adapter 包之前，先用它查看公开案例和各自的验证路径。
- `demo_adapter_quickstart`：当 `available=true`、`deprecated=false` 时，兼容字段 `commands` 保留固定 HTTPS + SHA-256 安装、诊断性 `verify` 和只读案例命令；`verify_command` 也继续保留该退出码为零的报告契约。实际执行 `recommended_commands`：`adapter_present=false` 时它包含安装、`verify --strict` 和只读命令；同名安装目标已占用时 `adapter_present=true`，它从 `verify --strict` 开始，不会重复安装或覆盖已有 adapter。严格验证会在缺失或不可加载的 `commands.py`、schema、安全扫描、manifest、legacy adapter 或显式 smoke 验证失败时以非零退出并在 error.details 保留诊断结果，顺序脚本不得继续执行只读命令。占用目标不代表 adapter 健康；即使目标是损坏目录或普通文件，也先避免重复安装并让严格验证给出实际诊断。它只会选择 `active`、无需登录的案例，不会把 candidate 当成可安装 demo。若 `deprecated=true` 或 `available=false`，不要执行其中的命令；读取 `replacement` 并改用 `case_catalog_quickstart`。

当 `ready_for_demo_adapters=true` 时，只按 `data.summary.demo_adapter_quickstart.recommended_commands` 的顺序执行：尚未安装时先安装并校验 archive，再运行 `verify --strict`；只有它成功时才执行最后的只读案例命令。已检测到同名目录时从 `verify --strict` 开始。安装和严格静态校验成功只证明归档可用；第三方站点的实际返回仍以最后一条命令的 JSON envelope 为准。

### 3. 查看维护中的案例

```bash
cliany-site cases --status active
```

这个命令会列出维护中的公开案例、状态和各案例当前的验证路径。human 输出会按「固定 SHA-256 安装、`verify --strict`、仅在案例声明登录时登录、只读命令」展示安全首跑顺序；它只给出指导，不会自动执行这些命令。已存在同名 adapter 时，直接运行 `cliany-site verify <adapter_domain> --strict --json`，不要重复安装或把占用目录当作健康证明。`doctor` 可诊断环境，但不会按指定 case 选择快速路径。先选择一个你关心的案例；需要机器可读输出时，可使用：

```bash
cliany-site cases --json
```

预期结果：

- 终端会显示案例库和 active 案例的安全首跑顺序。
- `--json` 输出是 `{ok, data, error, meta}` JSON envelope；`ok=true` 时，`data` 中包含案例和验证信息。
- 以当前 `cases` 输出为准，不要从历史文档复制旧的发布归档文件名。

### 4. 拿到第一条真实结果

当前无需登录的 Jira 案例可直接运行：

```bash
cliany-site demo --case-id apache-jira-issues --json
```

ASF Confluence 页面搜索也已完成公开包验收，可运行 `cliany-site demo --case-id apache-confluence-search --json`。
2026-10-02 的 [PyPI 首跑复测](user-evidence/2026-10-02-confluence-pypi-demo-audit.md)在全新 HOME 返回 6 条只读结果，并在第二次运行复用安装。
ASF Jenkins 只读 job 列表也已完成公开包验收，可运行 `cliany-site demo --case-id apache-jenkins-jobs --json`。

命令只在本地没有同名 adapter 时按案例固定 SHA-256 安装；随后执行 `verify --strict`，通过才运行案例声明的只读查询，并要求至少一条结果。`ok=true` 的 `data.result` 保留原始查询结果，`data.row_count` 给出实际行数。安装、校验、查询或结果门槛失败都会非零退出，且不会继续后续步骤。已有同名 adapter 不会被覆盖，但仍须通过严格校验。这个入口不运行 candidate、degraded 或需要登录的案例。Jira、Confluence 和 Jenkins 案例无需 LLM key 或 Chrome/CDP，但仍依赖 GitHub 发布资产与第三方站点可达。

2026-10-02 使用已发布 PyPI v0.16.368 CLI 的[全新 HOME Jira 首跑审计](user-evidence/2026-10-02-jira-pypi-demo-audit.md)返回 5 条只读 issue，第二次运行复用安装；这只证明捕获时点的公开结果。

维护者在 2026-08-17 真实复核了 `issues.apache.org` active demo：`cliany-site verify issues.apache.org --strict --json` 返回静态 verdict `ok`，通过后才执行 `cliany-site issues.apache.org list-issues --project SPARK --limit 5 --json`，返回 5 条只读结果。维护者可用下面的受边界约束的捕获器重跑同一路径并写出日期化 snapshot：

```bash
uv run --extra dev --frozen python scripts/capture_active_demo_evidence.py \
  --case-id apache-jira-issues \
  --output docs/user-evidence/$(date +%Y-%m-%d)-issues-apache-spark.md \
  --json
```

完整的本轮输出和边界说明见 [active demo evidence snapshot](user-evidence/2026-08-17-issues-apache-spark.md)；它不代表 candidate adapter package、live LLM 或第三方服务的持续可用性。捕获器只运行 active case manifest 声明的严格校验和只读 JSON 命令；严格校验失败时会跳过只读命令并返回非零。

## 可选：隔离运行数据

试跑时可以选择一个独立目录，保留现有 adapter 和 Session：

```bash
export CLIANY_RUNTIME_HOME="$HOME/.cliany-site/trials/first-result"
cliany-site demo --case-id apache-jira-issues --json
unset CLIANY_RUNTIME_HOME
```

在启动 CLI 前设置 `CLIANY_RUNTIME_HOME`；相对路径和 `~` 会转换为绝对路径。未设置或为空时仍使用 `~/.cliany-site`。adapter、Session 文件、命令索引、包与备份、修复缓存、录制、默认截图和日志都使用所选目录；一键 `demo` 的安装、严格校验和只读查询子进程也使用它。显式 `--out` 或构造器路径仍以调用方指定为准。

这个设置选择 cliany-site 的运行文件目录，旧版用户 `.env` 也从该目录读取；复用模型配置可使用 XDG 配置或真实环境变量。Chrome 的 OS `HOME`、用户自行指定的浏览器 profile、XDG 模型配置和系统 Keychain 不随之迁移。恢复默认目录后，试跑生成的文件仍保留在试跑目录；已有同名 adapter 的严格校验与禁止自动覆盖规则照常生效。

## 可选：试用浏览器生成的 Python 文档候选命令

这是公开的只读 browser-generated adapter，尚未晋级维护中的 active 案例。需要 Chrome 和可访问的 `docs.python.org`，运行已有命令不需要 LLM key。先在全新虚拟环境安装 PyPI 的 `cliany-site`，选择一个空的 `CLIANY_RUNTIME_HOME` 运行目录，并保留正常 OS `HOME`。运行目录不隔离浏览器：使用不含私密账号状态的测试环境或独立浏览器 profile，自动启动前确认所选 CDP 端口未被占用；可通过 `CLIANY_CDP_PORT` 选择专用端口。手动管理 Chrome 时，改用该测试实例专用的 loopback `--cdp-url`。再按顺序执行：

```bash
cliany-site market install https://github.com/pearjelly/cliany.site/releases/download/v0.16.373/docs.python.org-0.1.0.cliany-adapter.tar.gz --sha256 29f1ece48fd6749e53cf7384f5be0878c1617d1d8344641e284b6c37150f6592 --json
cliany-site verify docs.python.org --strict --json
cliany-site --headless docs.python.org search-python-docs --query pathlib --json
```

只在严格验证的 `verdict=ok` 后运行最后一条命令；已有同名 adapter 时不要强制覆盖，先验证现有安装。[PyPI v0.16.377 公开旧包复测](user-evidence/2026-10-08-public-python-docs-archive-replay.md)通过严格校验，返回的 100 条标题和链接与正常站点前 100 条逐项一致，首条为 `pathlib` / `library/pathlib.html#module-pathlib`；当时站点共有 131 条结果，仍是截断列表。这是维护者检查，不是独立用户验收。列表最多返回 100 行；从 v0.16.374 起，`data.quality.extracts[*].limit_reached=true` 表示碰到上限，**不**表示已收集全部匹配页面。请在 [独立试用 Issue #55](https://github.com/pearjelly/cliany.site/issues/55) 留下脱敏的首个结果或失败阶段，不要上传凭据、Cookie 或完整本地日志。

## 路径 B：生成自己的站点命令

这条路径会调用 LLM 并连接 Chrome/CDP，适合在路径 A 跑通后继续。

### 1. 配置 LLM

Anthropic:

```bash
export CLIANY_LLM_PROVIDER=anthropic
export CLIANY_ANTHROPIC_API_KEY="sk-ant-..."
```

OpenAI-compatible:

```bash
export CLIANY_LLM_PROVIDER=openai
export CLIANY_OPENAI_API_KEY="sk-..."
```

### 2. 准备 Chrome

cliany-site 可以自动管理 Chrome，也可以连接你自己启动的 CDP：

```bash
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --remote-debugging-port=9222 \
  --user-data-dir="$HOME/.cliany-site/chrome-profile"
```

### 3. 先执行 live preflight，再探索并生成 adapter

```bash
# 真实调用 provider；未就绪时以非零结果停止，修复后重跑同一命令，不要继续 explore
cliany-site doctor --llm-live --require-capability generate_adapters --json

cliany-site explore "https://github.com" "搜索 cliany.site 仓库并查看 README" --json
cliany-site list --json
```

### 4. 执行生成命令

生成的 domain 和 command 以 `cliany-site list --json` 输出为准，例如：

```bash
cliany-site github.com search --query "cliany.site" --json
```

## 常见分叉

| 情况 | 下一步 |
|------|--------|
| 没有 LLM key | 路径 A 到 `cases` 即可完成；需要生成自己的命令时再配置 LLM |
| 没有 Chrome/CDP | 先完成路径 A，再按 `doctor` 提示为 `explore` 准备 Chrome |
| 使用 Obscura provider | 目前不要用它跑 `explore`；Chrome 仍是探索默认路径 |
| 命令成功但没有业务数据 | 记录为任务级失败，参考 [搜索抽取复盘](../cases/cliany-site-case-review.md) |

## 判断是否成功

一次有效的首次成功应满足：

- `cliany-site doctor` 返回可读摘要和 `下一步`；`cliany-site doctor --json` 返回结构化 JSON 与 `recommended_next_step`。
- `cliany-site cases` 能列出维护中的案例；`cliany-site cases --json` 返回结构化 JSON。
- `cliany-site demo --case-id apache-jira-issues --json` 返回 `ok=true`，`data.row_count >= 1`，且 `data.result.data.issues` 中有真实 issue；只列出案例不算业务结果成功。
- 如果继续使用 `explore`，生成结果能被 `list` 发现，并能用 `--json` 执行。

## 跑通后的下一步

- 想贡献新的公开只读场景：使用 GitHub 的 `Real Demo Case Proposal` issue 模板，准备目标 URL、只读工作流、期望 CLI 命令、离线 JSON envelope 样例和验证方式。
- 想把候选场景变成案例库条目：更新 [cases/manifest.json](../cases/manifest.json)，补充 `cases/examples/` 下的样例输出，再运行 `python scripts/validate_cases.py --strict`。
- 想提交 PR：参考 [贡献者上手地图](contributor-starter.md)，按改动类型选择最小验证范围。
