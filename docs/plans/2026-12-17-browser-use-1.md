# browser-use 1.0 迁移草案

**待维护者决策。** 建议暂留 `browser-use==0.12.4`。若要迁移，先在隔离分支验证现有适配器能否通过确定性的 CDP 操作复用。直接合入 [#149](https://github.com/pearjelly/cliany.site/pull/149) 会让 CLI 在解析命令前退出。

## 复现与边界

2026-12-17 核对了 `master@64611fc2` 和 `#149@2689a8b3`。差异只有 `pyproject.toml` 的版本行，`uv.lock` 仍指向 0.12.4。分别在干净的 Python 3.11 环境按 CI 的安装方式运行以下命令。用独立的临时目录隔离 HOME，此步不启动浏览器。

```sh
uv pip install -e '.[test,dev]'
CLIANY_QA_OFFLINE=1 python -m pytest tests/ --collect-only -q --tb=short --no-cov
```

| 入口 | master | #149 |
| --- | --- | --- |
| pytest，未另装 Playwright | 收集 4074 项，无错误 | 收集 2983 项后中断，74 个模块都报缺少 `browser_use.browser.profile` |
| 浏览器入口 | CDP、AXTree、动作及生成命令相关回归 139 项通过 | `python -m cliany_site --headless --cdp-url http://127.0.0.1:1/json/version doctor --json` 在加载 `click_cmd → cdp` 时退出，未产生 JSON |

[Python 3.11 日志](https://github.com/pearjelly/cliany.site/actions/runs/49244139266/job/151497685385) 同样有 74 个收集错误。[检查列表](https://github.com/pearjelly/cliany.site/pull/149/checks) 有 7 项失败、3 项取消、6 项成功。取消项没有提供兼容性结论。

## 哪些行为需要重新实现

[上游 1.0.12 迁移指南](https://github.com/browser-use/browser-use/blob/1.0.12/MIGRATING.md) 说明引擎已转为 Python REPL、browser-harness 和 CDP。直接检查 [1.0.12 的 Browser 实现](https://github.com/browser-use/browser-use/blob/1.0.12/browser_use/browser/browser.py) 和已安装的发行包，确认以下差异。

| 仓库调用点 | 1.0.12 差异及验收要求 |
| --- | --- |
| `browser/cdp.py`、`sdk.py`、`session.py` | `BrowserSession`、`BrowserProfile` 及 `is_local` 均移除。空参 `Browser()` 默认走云端。须显式传 `cdp_url`，保留参数、环境、provider 的优先级，禁止静默改为云端或用户默认浏览器。 |
| `browser/launcher.py`、`browser/cdp.py` | `await Browser.start()` 返回给 REPL 的环境字典。停止时需同时处理 harness 和本项目启动的进程。外接 Chrome 必须保留，取消和异常路径也要验证。单一普通页面可自动附着，多页时须验证原来的目标选择。 |
| `browser/axtree.py`、`browser/selector.py` | `browser_use.dom.service` 和缓存节点接口消失。必须重新得到 role、name、节点引用、frame 和 shadow 信息，保留候选证据和歧义拒绝，禁止猜 CSS。 |
| `action_runtime.py`、`commands/browser/`、`explorer/` | `browser_use.browser.events`、`event_bus`、`navigate_to`、`get_current_page` 和按索引取节点均不可用。需要覆盖切页、输入清空、选择、提交、提取和截图。不能在回放阶段新增模型调用。 |
| `session.py`、`browser/{network_capture,console_capture,waiting}.py` | 缺少原来的 Cookie 读写方法及 `cdp_client`。必须保留按域过滤、加密、事件会话归属、超时和脱敏错误。 |

另用临时 Chrome、一个自有页面和独立 loopback 端口直接测试 1.0.12。HTTP 基址、浏览器 WebSocket、完整 `/json/version` 三种输入都能启动和停止，停止后原进程及页面仍在。用模拟 HTTP 传输检查发现上游对已有后缀仍追加 `/json/version`，严格代理可能拒绝重复路径。迁移时须覆盖代理前缀、查询参数、完整发现 URL、旧式无路径 ws 地址及 wss，不能在诊断中暴露令牌。此次未验证真实代理和多标签页。

## 可选方案

| 方案 | 用户行为与投入 | 主要风险 |
| --- | --- | --- |
| A 暂留 0.12.4 | 沿用现有 CLI、SDK、适配器和依赖锁。立即可用 | 需继续跟踪旧依赖的安全与维护状态，不能使用新引擎 |
| B 用 1.0 Browser 管理接入，另接确定性 CDP 层 | 保留现有命令和无模型回放。先做本地只读原型，再验证写操作。投入较大 | 双连接的标签页选择、节点失效、跨 frame 事件、清理顺序都需验证。若 harness 没有必要用途，应重新评估引入它的收益 |
| C 改用 1.0 Agent 的 Python 执行模式 | 重设探索执行边界、权限和记录格式。投入最大 | 模型执行代码、成本、可复现性和旧适配器兼容性均变化，需单独的产品及安全评审 |

建议 A 作为当前基线。若维护者要求继续 1.0，先批准 B 的隔离原型。先在同一受控页面验证发现、目标选择、AXTree 和断开，再对照现有生成及回放用例验证改参、歧义拒绝、零结果和 Cookie 隔离。通过后同步更新依赖声明及锁文件，跑完整离线和具身检查。任何一步无法保持行为时保留原依赖，单独记录差异。

## 冷启动基线与 Issue #36

选择 [#36](https://github.com/pearjelly/cliany.site/issues/36) 是因为它能在不调用模型、不访问外部站点的条件下独立验证进程归属。保留真实系统 HOME，每次使用独立运行目录、独立进程和空闲端口。macOS 27.3、Chrome 159.0.8154.59 下，在 master 上连续 10 次以 `CDPConnection.check_available()` 自动启动，耗时依次为 521、516、512、515、513、519、512、518、513、523 毫秒。第二个连接只探测端口，断开后原进程仍存活。启动方断开后 10 次端口均关闭。探测间隔为 500 毫秒，这组数值不能当作浏览器内部启动耗时。

新增的具身测试单独跑三次 `ensure_chrome`，以保留启动失败时的原始诊断。每次预先独占一个空目录，超时中的 `profile_present` 不能说明 Chrome 初始化已完成。失败试次须保留，不增加重试，也不改变原等待时间。在已安装 Playwright 和 Chromium 的环境中运行，保留系统 HOME。

```sh
export CLIANY_QA_OFFLINE=1
python -m pytest -s -q --no-cov tests/embodied/test_chrome_cold_start.py \
  tests/embodied/test_chrome_disconnect_cleanup.py tests/embodied/test_chrome_startup_cancellation.py
python -m pytest -q --no-cov tests/test_{chrome_launcher_readiness,remote_cdp,cdp_capabilities,cdp_endpoints}.py \
  tests/test_{local_cdp_discovery,axtree_pruning_integration,browser_generated_action_commands,action_runtime_branches}.py \
  tests/embodied/test_explore_embodied.py::test_generated_command_reuses_auto_launched_chrome \
  tests/embodied/test_explore_embodied.py::test_capture_axtree_from_headless_chrome
```

既有 Linux [master 具身检查](https://github.com/pearjelly/cliany.site/actions/runs/49085111089/job/150988645030) 首次运行通过了 115 项，包含生成命令用例。它没有执行新增的三次独立冷启动。上述样本未复现历史超时，不能据此关闭 #36。
