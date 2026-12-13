# cliany-site 2026 Q3 路线图

- **制定日期：** 2026-06-10
- **校准日期：** 2026-12-13

- **基线版本：** v0.16.400 发版准备基线（`v0.16.398..HEAD`，合并交付未单独发布的 v0.16.399 候选）。
- **已核对的正式版：** v0.16.398（[三端发布与正式包验收](https://github.com/pearjelly/cliany.site/pull/126#issuecomment-6815068430)）。
- **较早正式版：** [v0.16.397](https://github.com/pearjelly/cliany.site/pull/125#issuecomment-6813013687)、[v0.16.396](https://github.com/pearjelly/cliany.site/pull/121#issuecomment-6811949279)。
- **10月17日的上一公开版本：** v0.16.390（三端分发已验证；正式包新生成验收仍失败）
- **目标周期：** 滚动维护（2026-09-08 起）
- **公开视图：** [public-roadmap.md](public-roadmap.md)
- **配套节奏：** [release-cadence.md](release-cadence.md)、[每周维护者循环](weekly-maintainer-loop.md)

## 一句话定位

cliany-site 要成为「把真实网页工作流沉淀成可复用 CLI/SDK/API 能力」的开源项目，而不是只展示一次性浏览器自动化 demo 的玩具。

## 12月13日发版准备

跳过原规划的 `v0.16.399` 独立发布，将自 `v0.16.398..HEAD` 以来的全部改动（原 399、原 400、`02b9e5fd`、`#142`、`#143`、`#122` 及 `#147` 的 `doctor` JSON 示例与外部 WSS 连通排查文档）统一纳入 [v0.16.400 发布草案](releases/v0.16.400-draft.md)。`#141` 与 `#131` 保留至正式 `v0.16.400` 发布并完成公开包验收后再关闭；`browser-use` 1.x 适配单开专项推进。

## 11月12日当前优先级

正式 0.16.398 修复初始化期临时同名输入框造成的过早拒绝，并在执行前拦截同一轮连续点击同一个实测跨页链接。通过的候选包、最终 master 和实际 PyPI 安装包分别完成 3/3 个真实工作流、9/9 次返回行核对。[首个候选的重复点击失败](user-evidence/2026-11-12-duplicate-navigation-plan.md)与后续上游失败原样保留。修复不代表已查明 [Issue #124](https://github.com/pearjelly/cliany.site/issues/124) 的间歇公网失败。

[v0.16.399 候选](releases/v0.16.399-draft.md)一起修复两个首用问题：[PR #129](https://github.com/pearjelly/cliany.site/pull/129)在严格预检拦截格式错误的模型回复，[PR #127](https://github.com/pearjelly/cliany.site/pull/127)在最终 JSON 保留最后一次请求的脱敏失败分类。两份独立验证不替代组合候选及最终 master 的完整门禁。

[v0.16.400 组合候选](releases/v0.16.400-draft.md)准备将浏览器列表定位、明确零匹配、返回前缀和安装兼容检查一起交付。优先保护 v0.16.399 的既有验收，再复核新组合包的 Python 文档和 crates.io 工作流。固定候选包仍在本地，公开运行时、公开包和重放门禁全部通过前不晋级。

后续候选纳入[输入框未出现时的就绪判断](user-evidence/2026-11-12-missing-input-readiness.md)。原 Python Docs 失败另存；受控误报修正不等于确认原失败根因。

候选同时纳入[实时预检排查提示](user-evidence/2026-11-12-doctor-live-recovery-hint.md)和[诊断地址保护](user-evidence/2026-11-12-doctor-endpoint-privacy.md)。受控配置验证与真实模型门禁分开，不能补记早期失败。

独立试用固定 0.16.387，有效反馈 0/2 人。A/B、首次失败、帮助和重试分开，维护者复测不计入。上海时间 11 月 12 日已正式发布三版，当天不再发版，也不据此晋级案例。

## 10月28日断开清理发版前历史

正式395已通过源码、最终master、正式包与三端门禁。新的[受控断开取消](user-evidence/2026-10-28-chrome-disconnect-cleanup.md)在实际395中遗留自建Chrome和端口；396候选确保断开异常时仍清理本连接的进程，并保留原取消或未处理异常，外部复用浏览器不终止。首轮错误地预期TimeoutError传播的测试保留为测试设计失败，它原本属于已处理的OSError。此改动不解释Issue116旧超时。完整门禁须在396新源码、最终master和正式包分别重跑。新鲜在线检查为当天2/3，tag前再次核对。独立试用仍固定387、人次0/2；A/B、首次失败、帮助和重试分开，维护者不计入。不为配额发布或晋级案例。

## 10月28日启动清理发版前历史

已发布394完成三端与正式安装包验收。新的[启动取消失败](user-evidence/2026-10-28-chrome-startup-cancellation.md)显示：命令退出130后，本次Chrome仍存活。395候选清理失败启动，并在同步启动交接到异步调用方时兑现待处理取消；保留首个修复原生复测仍失败的证据。重跑源码、最终master、真实模型、实际包、两类CI、tagged、在线额度和三端审计后才发布。今天实际正式发布1/3，不为配额发布。独立首次试用仍0/2，固定387，A/B、首次失败、帮助和重试分开，维护者不计入。

## 10月27日发版前历史

394源码修复[本地CDP端口占用时的发现故障](user-evidence/2026-10-27-local-cdp-discovery.md)，不宣称解释旧的间歇性启动超时。源码、最终master、真实工作流、实际包、两类CI、在线发布额度、tagged及三端分发仍须分别验证。正式分发以393收据为准，不能从候选源码推定。

Click 命令执行时取消改为明确返回 `E_CANCELLED`；直接键盘中断退出 130，已有生成命令保留错误但外层仍退出 1。Issue 116 保留旧浏览器失败、信号对照与一次修改后实验超时；未确认其信号是否送达，不声称超时根因已解决。

固定387维护者首次尝试在下载适配器时失败，后续网络恢复后重试通过；两条记录分开保存。独立用户仍待两位未构建adapter的人试用，首次失败、帮助和重试分开，不将维护者测试计入；A不代替浏览器B。候选案例不晋级。

## 10月22日当前优先级

393源码针对[Issue113真实捕获的actor等待故障](user-evidence/2026-10-22-browser-wait-backend.md)，不是为日历凑版本。正式392六项原生失败、扩展原型失败和后续源码控制分开保留；393须重新完成精确源码/最终master、真实provider、实际包、CI、tagged、在线限额及三端发布门禁。候选访问检查在doctor/模型前停止，不晋级案例。下方392发布及额度是当时收据，不证明后继源码已发布或当前在线余量。

已发布392修复[失败当轮录像缺口](user-evidence/2026-10-22-rejected-plan-recordings.md)。[最终收据](https://github.com/pearjelly/cliany.site/pull/110#issuecomment-6333140966)已验证精确源码/最终master门禁、4000项实际测试ID（3909本地非浏览器+91远端浏览器，无遗漏/重叠）、GitHub/PyPI实际字节、正确生产首页/文档/别名及最终远端分发审计。正式PyPI392独立一批默认录像的真实3/3生成、9/9完整返回行对照通过；12项实际包Chromium控制、30次CLI/SDK/HTTP对照通过。私有失败计划不是执行回执；旧失败及发布后首次TLS/EOF、截断下载均保留，不重建旧缺失记录或增加独立人次。

[391发布收据](https://github.com/pearjelly/cliany.site/pull/109#issuecomment-6332109657)已验证最终提交、GitHub/PyPI精确包、官网生产及别名和最终远端审计。3900项本地非浏览器加89项远端浏览器覆盖全部3989项，无遗漏或重叠；正式包独立一批真实3/3生成、9/9逐行回放通过。100行前缀不是完整集合或通用可靠性证明，旧失败保持原分。

10月22日392发布后再次核对33/55公开评论及首次试用标题检索，未发现合格参与者报告。独立用户仍0/2，须由用户邀请两位未构建adapter的人，沿用固定已发布387的[试用步骤](first-use-trial.md)，最好一位也尝试浏览器B。至少一位需无维护者介入完成安装到真实结果及正常页面独立核对；A/B、首次失败、帮助和重试分开。维护者不能填人次，不静默更换试用版本，不晋级案例或宣称alpha就绪。

今天已验证391、392两次正式发布，本次实际发布时间在线计数2/3，不为日历凑第三版。下一步先收首次反馈、复现最常见真实阻塞、补失败回归再修复；[实际包问题契约审计](user-evidence/2026-10-22-post392-issue-acceptance.md)新增11项原生及142项契约控制，不是新模型探索或版本发布，未解决的可靠性/延迟问题继续开放，不重复处理下方旧391/392候选。

## 10月22日发布前历史

下列候选与阻塞是当时记录，不是当前分发状态；上方正式发布通过不替换原始失败成绩。

[新捕获的失败动作证据](user-evidence/2026-10-22-failed-value-actions.md)保留候选1/3工作流成功，3项回放通过、3项失败、3项未运行。向链接输入占位文字失败后仍生成成功命令的问题，须由执行前语义检查、动作失败即停止和静态拒绝共同修复；原生受控及120项重点通过不替代新完整门禁。391仍未发布，独立用户仍0/2。

PR103在其独立源码门禁通过后合并，但[最终master额外真实研究](user-evidence/2026-10-22-observed-extract-prerequisites.md)仍只有2/3工作流成功、6/9计划检查通过、3项未运行；391没有打tag或发布。后续修复在同一单次修正内推进已观测前置动作，普通CI仅补手动触发以恢复缺失的最终SHA运行。72项重点及4项原生受控通过不代替全部新源码、master、正式包门禁，旧失败原分保留。

[新的真实研究失败](user-evidence/2026-10-22-planning-observation-and-extraction.md)保留旧391 wheel的2/3工作流成功、6/9计划检查通过及3项未运行。独立诊断捕获空AX后模型猜测导航；不据此倒推未记录的旧选择器。修复让空观察消耗现有步骤重新捕获，并在执行前校验混合提取计划，共享原单次修正。原生旧包失败和新源码受控通过不替代新完整、精确SHA CI及真实研究门禁。

不沿用10月18日CI或在线额度。撤回当时额外加入、但项目发布清单未要求的人工视觉反馈硬门禁；候选页人工预览仍未完成，工具拒绝后不绕行，自动测试不冒充人工验收。发布说明保留视觉风险，生产首页、文档及别名仍需检查；当前源码、最终master、安装包、精确SHA CI、tagged readiness和在线额度须重新通过。独立用户仍0/2，试用固定已发布387。

## 10月18日源码定稿历史

[a10571d6 收据](https://github.com/pearjelly/cliany.site/issues/107#issuecomment-6227361707)分别记录3,933个本地/远端测试ID、30/30次CLI/SDK/HTTP完整结果比较，以及真实3/3生成、9/9回放。原始失败已[持久私有归档](https://github.com/pearjelly/cliany.site/issues/107#issuecomment-6227442566)，没有公开原始日志。10月18日初始在线正式发布0/3、干净源码严格target readiness通过，不代表最终源码、master、tagged、三端或正式包门禁已完成。源码文案定稿后须重跑新提交验证，不能沿用10月17日CI；发布事实以实际收据为准。独立用户仍0/2，试用固定已发布387，不晋级案例。

## 10月17日及此前证据

**已捕获的别名失败：** [Issue107 别名证据](user-evidence/2026-10-17-generated-parameter-aliases.md)保留旧391本地wheel的4项SDK/HTTP错误成功。58f41331原有通过样本不证明此边界；后续a10571d6通过另记。10月17日没有第四版，不计独立用户。

[v0.16.391 草案](releases/v0.16.391-draft.md)准备有实际修复价值的后继版本，今天不发第四版。版本化前9d0d0c0f通过3,902项完整离线回归、精确提交普通/Chromium CI、未加包装的真实3/3生成与9/9回放，以及另行声明的固定基线比较1/1生成与3/3诊断回放。[源码收据](https://github.com/pearjelly/cliany.site/issues/106#issuecomment-6226689026)不替代新版本本地 wheel、最终 master 或公开发布门禁。旧 adapter、归档和全部失败原分不变；独立用户0/2，试用固定0.16.387。实际日期及公开文案须在新鲜在线额度和全部门禁允许发布时定稿。
前一3835349d源码通过3,850项完整回归、精确提交普通/Chromium CI，以及未加诊断包装的3/3生成、9/9逐行研究。新的[分阶段工作流复核](user-evidence/2026-10-17-recorded-workflow-fidelity.md)，Issue106，仍捕获七项受控错误成功：生成时误删必要重复步骤，单个参数索引扩散并修改固定基线。未发布修正保留录制动作次数与显式输入所有权，同一参数复用需显式多索引，不按控件或默认值猜测。CLI/SDK/HTTP 真实浏览器红绿不算真实模型或独立用户验收，仍需新完整回归与精确提交 CI；今天正式容量3/3，独立用户0/2，不改旧 adapter、不晋级案例。

此前 bb 源码通过3,827项完整回归与精确提交普通/Chromium CI，但独立记录的诊断研究仍失败：1/3完整工作流，9次预定检查中3通过、3失败、3未执行。[Issue105证据](user-evidence/2026-10-17-collection-input-scope.md)保留固定查询与后续参数化结果混合，以及另一次无法语义落地的提取。后续未发布修正于执行前固定探测/业务/基线用途，保留完整历史并拒绝真实参数生效前的未声明业务读取；上方3835349d后续通过不重计原失败。独立用户0/2，今天正式容量3/3。

前一79ce9402源码通过完整3807项与未加诊断包装的真实3/3工作流、9/9逐行回放，旧失败保持原分。新的[参数实际效果复核](user-evidence/2026-10-17-parameter-binding-effects.md)发现仅保留参数名和后参数覆盖前参数可绕过原检查；未发布修正于全部替换后整体检查真实绑定，保留有效占位符、atom 映射与原共享一次修正额度。受控红绿与离线检查之后仍需新完整门禁，今天不发第四版，独立人次不增加。

新的[候选提示诊断](user-evidence/2026-10-17-extract-candidate-presentation.md)保存了实际 AX 与计划：已观察到的 class 列表存在语义平分，而同页锚点候选可唯一回放。未发布修正只过滤提取候选提示，不隐藏动作 ref、不改变运行时拒绝或增加修正额度。原 d33b9dae 普通研究仍为1/3完整工作流，只有3/9预定回放执行并通过；诊断记录器文件冲突另外保留，不能算产品 CDP 故障或通过验收。仍需新真实研究和完整门禁，今天不发第四版，独立用户仍0/2。

未发布 PR103 的首个固定源码通过 3,774 项完整回归与精确 SHA 普通/Chromium CI，但真实研究仍只有 **2/3 完整工作流、7/9 回放**：声明的 query 被写入导航 value，固定 URL 却没有改变。[Issue 104 证据](user-evidence/2026-10-17-parameter-binding-execution.md)保留原失败及真实浏览器红绿对照；下一修正于执行前拒绝不可执行绑定，共享原有一次语义规划修正，不猜测 URL 映射、不删除参数绕过。仍需新的组合源码真实研究和完整门禁，不增加独立人次、不发布今天第四版。

已发布 v0.16.390 的[收据](https://github.com/pearjelly/cliany.site/pull/101#issuecomment-6224129791)完成 3,739 项最终 master 回归、精确 SHA 普通/Chromium CI、GitHub/PyPI 实际字节一致、正确生产与严格远端分发审计；正式包独立研究却只有 **2/3 完整工作流、6/9 返回值检查**，即使九次 CLI 都成功。一组命令在无中间页面动作时重复同一集合，正向各返回两个相同的 100 行数组。[Issue 102](https://github.com/pearjelly/cliany.site/issues/102) 与[证据](user-evidence/2026-10-17-duplicate-terminal-collections.md)保留原失败、真实 Chromium 六行对三行复现及未发布的有限规划修正。定向源码通过不替代新真实模型研究或后续发布门禁；今天已达 3/3，不再推 tag。独立用户仍 0/2，试用固定 0.16.387，不晋级案例。

已发布 [v0.16.389 远程安装诊断](user-evidence/2026-10-17-remote-install-diagnostics.md)完成[三端与公开安装包验收](https://github.com/pearjelly/cliany.site/pull/99#issuecomment-6221489071)：3,698 项最终 master 回归、精确 SHA 普通/Chromium CI、GitHub/PyPI 字节一致、正确生产与严格远端审计通过。固定诊断不回显 URL 登录凭据或上游正文；受控 HTTPS 故障与旧公开下载失败分别保留，超时、重试、哈希和 TLS 策略不变。独立试用仍固定 0.16.387，人次为 0/2，不晋级案例。

v0.16.390 发布前的[语义就绪修复](user-evidence/2026-10-17-semantic-workflow-readiness.md)推进 Issue 100：新鲜正式包受控样本为 9/9，公开完整工作流却只有 1/3，三次提取失败和另一次搜索框缺失失败分别保留。四秒延迟的真实 Chromium 控件/列表场景复现了受控缺陷；源码只等待语义观察，不重复输入或提交。后续源码成功不重计原失败，也不能覆盖上方正式包的新失败。

首个固定源码研究仍只有 1/3 完整通过、7/9 次回放通过。后续只读事件边界诊断捕获到 DOMContentLoaded 前输入成功、随后实际提交为 `q=`；真实 Chromium 受控复现确认初始化会清空字段。命名输入于原预算内等待初始化并重新观察语义引用，不等待慢图片、不重复动作。当时 PR 101 保持草稿等待新研究，不放宽缺失列表门禁；此前未捕获边界的失败不追认此原因。

另一次新固定源码研究随后通过严格真实能力 doctor、三次全新生成与九次换词逐行对照，生成核心哈希不变；六项正向仍只是 100 行前缀，三项合法零匹配与正常页面空列表一致。版本化前源码通过 3,734 项完整回归及精确 SHA 普通/Chromium CI，随后进入 v0.16.390 发布准备。这不重计旧失败、晋级案例或增加独立用户人次；新正式包研究另记失败。

已发布 v0.16.388 完成[最终 master、三端与公开安装包验收](https://github.com/pearjelly/cliany.site/pull/98#issuecomment-6220439464)：3,650 项全量测试、精确 SHA 普通/Chromium CI、GitHub/PyPI 字节一致、正确生产和严格远端分发审计通过。[就绪预算修复](user-evidence/2026-10-17-list-settle-budget.md)纳入 CDP 探针并修复本轮捕获的空 body 条件；源码和正式包首次下载失败仍单独保留，复查不改分，也不替代独立用户。

新的公开回放诊断已捕获空 body 上调用 querySelector 的异常。缺少 scope 现在继续在原预算内等待；真实 Chromium 检查分别覆盖 body 随后出现和始终不出现。既有失败保持失败，不由后续成功改分。

已发布 v0.16.387 完成[最终 master、三端及公开安装包验收](https://github.com/pearjelly/cliany.site/pull/97#issuecomment-6188983342)：3,622 项回归、精确 SHA 普通/Chromium CI、GitHub/PyPI 文件一致、正确生产部署与最终严格分发审计通过。[逐行字段修复](user-evidence/2026-10-14-demo-row-integrity.md)保留 v0.16.386 的六项受控错误成功和所有源码门禁失败。Jenkins 的超时/503 与首次正式包浏览器 list_unsettled 失败保持原分，后续恢复和单独的有界浏览器复核不计为首次成功或独立用户。

已发布 v0.16.386 完成[最终 master、三端与公开包验收](https://github.com/pearjelly/cliany.site/pull/95#issuecomment-6159679381)：3,526 项离线回归、精确 SHA 普通/Chromium CI、GitHub/PyPI/官网别名、新鲜公开包 API/浏览器与受控故障检查通过。[首跑诊断修复](user-evidence/2026-10-14-demo-step-failures.md)和公开反馈表不替代独立用户验收，旧邀请版本与原失败继续保留。

已发布 v0.16.385 完成[最终 master、三端与公开包验收](https://github.com/pearjelly/cliany.site/pull/92#issuecomment-6121504202)：3,510 项离线测试、精确 SHA 普通/Chromium CI、三次公开包生成与九次换输入/独立浏览器检查通过。下方保留原源码候选研究的时点描述，不重计历史失败，也不替代独立首次使用。

已发布 v0.16.380 完成[新鲜公开包语义回放验收](https://github.com/pearjelly/cliany.site/issues/37#issuecomment-6076273211)和[三端发布](https://github.com/pearjelly/cliany.site/pull/81#issuecomment-6076272643)：三次真实公开包探索、六次变布局返回值/独立浏览器检查通过，#37 仅按原生语义范围结案。保留源 study 及公开包 273.46 秒等待；不据此声明普遍可靠、完整收集、延迟改善或独立首次使用。

已发布 v0.16.381 修复 HTTP 拒绝被正文网关关键词误判为重试，并提供不回显上游内容的失败类别。CLI/live doctor 保留认证失败，旧进度 callback 不变。[公开验收](https://github.com/pearjelly/cliany.site/pull/82#issuecomment-6094736906)记录最终 master 的 3,363 项测试、普通/Chromium CI、资产一致的 GitHub/PyPI 与生产官网及新鲜公开包检查。[复核](user-evidence/2026-10-10-safe-llm-retries.md)保留真实预检失败、未开始矩阵试验的记录；#38、独立首次用户及 Chrome 环境问题仍分别验收。

已发布 v0.16.382 完成 [SDK/HTTP 首次生成](user-evidence/2026-10-10-sdk-first-generation.md)与[结构化模型失败边界](user-evidence/2026-10-10-sdk-provider-errors.md)的[三端及公开包验收](https://github.com/pearjelly/cliany.site/pull/86#issuecomment-6095641288)。真实严格 doctor、一次 SDK 生成、六次 SDK/HTTP 有界/空结果回放和六次受控服务故障检查通过，#84 仅按结构化异常边界结案。不宣称完整入口一致性、普遍可用或独立用户成功。

已发布 v0.16.383 完成[参数完整性三端与公开包验收](https://github.com/pearjelly/cliany.site/pull/88#issuecomment-6096183398)，最终 master 的 3,462 项测试及普通/Chromium CI 通过。新鲜公开包拒绝 16 次拼错参数，并保留正确查询有界前缀比对；#87 仅按该范围结案，不代表独立用户或完整收集。

已发布 v0.16.384 完成[浏览器连接故障三端与公开包验收](https://github.com/pearjelly/cliany.site/pull/90#issuecomment-6118610345)。最终 master 的 3,500 项回归与普通/Chromium CI 通过；公开包五项实际连接失败、两条 HTTP JSON 503 及两项真实浏览器/加密会话检查通过。恢复探测转换为确定性模拟，#89 仅按该范围结案，案例不晋级。

当前 [v0.16.385 语义规划候选](user-evidence/2026-10-12-semantic-plan-review.md)保留原 2/3 失败及无法恢复的第三回合选择器；后续真实诊断抓到仅类名列表缺少唯一语义身份的失败。纯提取回合有当前只读 AX 候选时，执行/录制前的唯一身份检查与控件检查共用一次有限修正。新增真实 Chromium 与 3,510 项源码回归通过；声明的新研究 3/3 生成及 9/9 换输入/独立浏览器检查通过。结果仍受 100 行上限约束，不晋级案例，不替代版本化门禁、最终 master、三端公开包或独立首次使用验收。

已发布 v0.16.379 已完成[首次生成公开包验收](https://github.com/pearjelly/cliany.site/issues/77#issuecomment-6074014750)。[返回值复核](user-evidence/2026-10-09-returned-value-and-first-generation-review.md)记录逐行规则和公开站点的有界前缀；历史分数不能重计，100 行前缀不等于完整收集。[Alpha 契约审核](plans/2026-10-04-alpha-readiness-audit.md)仍判定未就绪，独立用户、迁移、并发、localStorage 与 HTTP 安全承诺仍有开放项。

2026-06-10 的原始路线图以 v0.14.2 为基线；当前已验证公开版本为 v0.16.389，未发布源码候选仍须独立通过门禁。v0.16.357 加入真实浏览器端到端回归覆盖的执行修复、Cookie 主机范围保存，以及显式授权的 Jev 只读意图定位；v0.16.358 使实时模型连接故障的 JSON 建议更具体；v0.16.359 区分当前 provider 的密钥和不可重试的认证失败。新配置的 OpenAI 兼容模型已通过 live preflight；PyPI adapter 的公开资产安装和严格验证已完成，正常搜索页的只读 online smoke 仍待验证。crates.io 从维护者网络返回 HTTP 403，浏览器及事件总线的导航超时现报告页面就绪错误而非泛用未知错误，案例尚未晋级。Jev 的真实准确率也未测量。过去几周的实际进展已经提前完成了原计划中的多项基础建设：

- 首次成功路径：README、README.zh、官网和 `doctor` 输出已经围绕 10 分钟路径、真实 demo、LLM live preflight 和可执行下一步重新组织。
- v0.16.365 的 [Confluence 维护包](user-evidence/2026-10-01-confluence-public-package-audit.md) 已从公开 Release 资产按固定 SHA-256 在隔离 HOME 中完成安装、严格校验和只读回放；维护版案例晋级 active，不修改用户已有 adapter，历史 v0.14.1 包仍不可用。
- v0.16.367 的 [Jenkins 维护包](user-evidence/2026-10-02-jenkins-public-package-audit.md) 已从公开 Release 资产按固定 SHA-256 在隔离 HOME 中完成安装、严格校验和只读回放；PyPI CLI 也独立返回 5/106 条顶层 job。维护版案例晋级 active，历史 v0.14.1 包仍不可用。
- 2026-09-28 的[独立 HOME 实测](user-evidence/2026-09-28-jira-demo.md)：官方 PyPI v0.16.363 的 `demo --case-id apache-jira-issues` 自动安装并严格验证公开 adapter，返回 5 条 SPARK issue；再次运行复用已安装包。该 adapter 使用 Jira 只读 API，不作为浏览器 replay 或其他站点成功证据。
- v0.16.364 候选的[真实模型本地页面验证](user-evidence/2026-09-28-live-local-explore.md)：完整参数化命令在独立 CDP 浏览器上两次重放成功；修复文本提取被误判为空，并拦截会丢失前置交互的拆分读取命令。临时替换系统 HOME 的测试出现导航超时；保留正常系统 HOME、仅隔离项目运行数据后，自动启动的 Chrome 两次成功访问本地页面。尚不能据此保证任意站点的冷启动可靠性。
- v0.16.364 候选的[生成命令浏览器生命周期实测](user-evidence/2026-09-28-generated-browser-lifetime.md)：修复嵌套步骤在导航后关闭自动启动 Chrome 的问题；本地表单用默认 headless 路径独立返回 `Ada:Blue`、`Grace:Red`。公开 PyPI adapter 已能输入并点击，随后被站点 `Client Challenge` 阻断；案例仍是 candidate。
- 真实案例库：`cliany-site cases` 已成为案例发现、单案例展开、issue template、evidence bundle 和 promotion plan 的统一入口。
- 发布门禁：`release_readiness.py`、`check_release_cadence.py`、`check_release_publication.py` 已覆盖版本号、CHANGELOG、草案、CI/release workflow、远端 refs、tag 决策、每日发布上限、GitHub Release、PyPI 和 publication audit。
- Publication audit 传输恢复：严格审计会有限重试短暂的 Git remote 或 GitHub/PyPI JSON 传输失败；持续失败和 HTTP 响应仍然是阻断证据，绝不会被重试包装成已发布。
- 官网运行可靠性：首页和文档页改用显式系统字体栈，不再向 Google Fonts 发起运行时请求；第三方字体网络失败不再产生控制台错误或影响渲染。
- API 查询参数契约：`GET /adapters?detail=` 与 `GET /doctor?llm_live=` 共用严格布尔解析；无效值稳定返回 `BAD_REQUEST` / HTTP `400`，不再静默退回简略 adapter 列表。
- API 查询歧义边界：上述布尔键各只能出现一次；重复或冲突值稳定返回 `BAD_REQUEST` / HTTP `400`，不依赖 query-string 的参数顺序。
- API 单值选择器边界：`GET /doctor` 的 `require_capability` 和 `GET /verify` 的 `domain` 同样拒绝重复键，避免在 SDK 前静默选择 capability 或 adapter domain。
- API 写入请求边界：`POST /explore`、`POST /execute` 与 `POST /login` 的必填文本字段已收紧为非空字符串；数组、对象或空白字符串在进入 SDK 前返回 `BAD_REQUEST` / HTTP `400`，而 `workflow_description` 仅在 `workflow` 缺席时保留兼容。每个写端点现在也拒绝未知 JSON 字段，避免客户端拼写错误后悄悄丢失参数。
- API 写 URL 边界：`POST /explore` 与 `POST /login` 只接受无空白、带 host 的 `http` 或 `https` URL；不支持的协议、缺失 host、畸形端口和含空白值在进入 SDK 或浏览器前返回 `BAD_REQUEST` / HTTP `400`，`POST /execute` 保持不变。
- SDK 写 URL 边界：直接调用 `ClanySite.explore()` 与 `ClanySite.login()` 复用同一安全 URL 校验；无效协议、缺失 host、畸形端口或非字符串值会在构造 explorer 或浏览器 session 前返回 `INVALID_URL`。
- SDK doctor 输入边界：`ClanySite.doctor()` 只接受实际布尔 `llm_live` 和字符串 capability；字符串、数字、`None` 或非字符串 capability 会在 CDP 或 live provider 检查前返回 `E_INVALID_PARAM`，不再依赖 Python truthiness。
- SDK 浏览器入口边界：`ClanySite.explore()` 只接受非空文本 workflow，`navigate()` 只接受无空白、带 host 的 HTTP(S) URL；非法输入会在创建 explorer 或浏览器 session 前返回稳定错误信封，避免把程序调用方的畸形输入带入浏览器工作。
- SDK 控制参数边界：`explore(force=...)`、`execute(..., params=..., dry_run=..., sandbox=...)` 与 `list_adapters(detail=...)` 仅接受声明类型；畸形值在 adapter 查找或浏览器工作前返回 `E_INVALID_PARAM`，同步 `execute()` 也公开 `sandbox=True` 并转发相同的本地预检。
- SDK session-host 边界：`save_session(domain)` 只接受带可选合法端口的主机、host:port 或 bracketed IPv6 host；空值、路径、URL 凭据、空白和无效端口会在连接 Chrome 或写 session 前返回 `E_INVALID_PARAM`，不把不受约束的标识带入浏览器和持久化路径。
- SDK 同步 session 入口：`save_session(domain, cdp_url=..., headless=...)` 为非 async 调用方复用同一条已校验的 session-host 与浏览器配置路径，不需要自行管理事件循环，也不会绕过 Chrome 或持久化安全边界。
- Release notes 可靠性：tag workflow 直接使用仓库中已审阅的版本化 GitHub Release Notes；readiness 会在 tag 前检查版本标题、用户可读正文并拒绝自动 compare-only notes，避免 PyPI 发布后才发现 GitHub Release 需要人工修复。
- Candidate 晋级证据：candidate 案例已经具备 promotion command plan、acceptance criteria、LLM preflight blocker handoff、issue artifacts 和 machine-readable evidence summary。
- Public issue freshness：`audit_candidate_issues.py` 会把开放 `case-proposal` candidate issue 与当前 template 比对，并把不在 manifest 中的 title 报为 `unexpected`；只有人工确认且没有 `missing`、`duplicate`、`unexpected` 时才重写 stale body，让 public issue 不会继续引导贡献者执行过期或孤立的 preflight 命令。
- 运行可靠性：`E_LLM_UNAVAILABLE`、结构化抽取质量、adapter 生成安全审计、Windows/Embodied CI 和离线案例验收已经进入默认维护面；list/search 命令可用 `expects_nonempty=false` 将合法零匹配保留为 `ok=true`，同时继续输出 `data.quality`，重新 explore 合并、打包和安装也会保留该声明。
- 结构化抽取诊断：失败的对象行质量报告现在可选输出 `data.quality.field_blank_rows`，按字段给出 1 起始结果行号，帮助用户定位字段映射或页面内容问题；该字段不改变成功结果或原有 partial/empty gate。
- 抽取失败语义：缺失、空白或非字符串的 extract selector 现在会记录 `E_PARSE_FAILED` 和步骤索引；默认回放停止，显式 `continue_on_error` 保留失败结果而不伪造成功。
- 生成 adapter 失败退出契约：新生成命令同样会拒绝无效 extract selector；当 JSON envelope 的 `ok=false` 时，写完结构化错误后以非零退出，避免 shell 或 CI 把真实回放失败当作成功。明确的 `expects_nonempty=false` 合法零结果仍保持成功。
- 远程运行文档：README 与官网现在将 `--headless`、`--cdp-url` 标为根选项，并分别给出“由 CLI 启动无头 Chrome”和“连接既有远程 CDP 浏览器”的可复制命令，避免把它们误写成 `explore` 子选项。
- 显式验证契约：`cliany-site verify <domain> --json` 在 adapter 未安装时返回非零 `ADAPTER_NOT_FOUND` 与 domain 详情；`market install --dry-run` 仍只预检包和安装计划，不会伪装为已安装。
- Dry-run 覆盖契约：同名 adapter 的 `market install --dry-run --json` 返回只读计划和 `requires_force=true`，而不是提前报错；调用方必须据此显式确认。真正不带 `--force` 的重复安装仍保持非零失败且不写入。
- Dry-run 版本决策：覆盖计划同时返回 incoming `version` 与 `installed_version`；`installed_version=null` 时不能推断 adapter 不存在，仍以 `would_replace` 判断。系统不对版本做升级或降级裁决，也不会自动覆盖。
- Active demo 可达性：SuiteCRM、Jira、Confluence 和 Jenkins 的案例目录与双语 README 现在提供已验证的 GitHub Release v0.14.1 HTTPS asset 与 SHA-256；`doctor` 会从打包目录选择无需登录的 Jira active demo，按安装、verify --strict、只读命令给出首次成功路径。当前版本验证隔离安装和静态完整性，不把第三方在线 replay 伪装成新鲜成功证据。
- Active demo 安全引导：当 active demo 的安装目标已占用时，`doctor` 保留兼容的静态三步 `commands`，但以 `recommended_commands` 先执行 `verify --strict` 与只读命令；严格验证会拦截缺失或不可加载的 `commands.py`，目标占用不被当作健康证明，也不会触发自动覆盖。
- Active demo 人类引导：当 active demo 目标未安装时，普通 `cliany-site doctor` 也逐条打印已发布固定 SHA-256 安装、`verify --strict` 和只读命令；它只提供可复制引导，不会自动安装、执行或覆盖 adapter。
- Candidate 命令边界：人类 `cliany-site cases` 输出会把 candidate 的 future adapter 命令标为当前不可运行；只有完成发布、安装和 `verify --strict` 后才是可执行命令。官网和 10 分钟路径也明确区分普通 `doctor` 的人类输出与 `doctor --json` 的自动化字段。
- Live provider 边界：普通人类 `cliany-site doctor` 现在先要求显式 `--llm-live --require-capability generate_adapters` 预检，成功后才显示 `explore`；默认检查绝不把本地配置当作 provider 已可用的证明。
- Live provider 恢复路径：显式 `doctor --llm-live` 已失败时，人类输出会保留已有 adapter 的安全路径，并打印相同的严格预检命令；修复 provider 后必须通过该 gate 才能回到 `explore`。
- SDK/API 集成边界：HTTP API 写操作现在拒绝非对象 JSON 与错误的 `params`、`force`、`dry_run` 类型，并将缺失 adapter/command、无法处理的工作流结果和暂不可用的 Chrome/LLM 分别映射为 `404`、`422`、`503`，同时保留 SDK JSON envelope。
- 根 CLI 静态诊断：发现的 current-schema adapter 若因 metadata、`commands.py` 缺失或加载失败而不能注册，根命令会返回带 `schema_error`、`commands_missing` 或 `commands_unloadable` verdict 的 `E_VERIFY_STATIC`，并引导先运行 `verify <domain> --strict --json`；这只说明本地静态状态，不替代浏览器、第三方网站或 live LLM 成功证据。
- Active case 首跑引导：人类 `cliany-site cases --status active` 现在按固定 SHA-256 HTTPS 安装、`verify --strict`、仅案例声明的登录、只读命令输出每个 active case 的顺序；它只给出可审阅指引，不会自动安装、登录、执行或覆盖，也不把目录占用当作健康证据。
- SDK/API 静态前置诊断：`ClanySite.execute()` 与 `POST /execute` 现在会在启动浏览器前拒绝不安全的 adapter 目录名、错误 metadata、缺失/不可加载/禁止模式/非 UTF-8 的 `commands.py`；参数错误保持 `E_INVALID_PARAM` / HTTP `400`，静态 adapter 错误保持 `E_VERIFY_STATIC` / HTTP `422`，不把本地诊断当作浏览器、LLM 或第三方工作流成功。
- SDK/API 预检入口：Python 可通过异步 `ClanySite.verify(domain)` 或同步 `verify(domain)`，服务可通过 `GET /verify?domain=<domain>` 获得与 CLI `verify --strict` 对齐的本地诊断，而不先启动浏览器或联系 LLM。该入口保持无效输入 `400`、未安装 adapter `404`、静态失败 `422` 的边界，并在导入 `commands.py` 前执行禁止模式和 UTF-8 检查。
- Sandbox 执行边界：新生成 adapter 的根 `--sandbox` 会在 atom 子命令开始前预检初始 URL 与录制动作；SDK `execute(..., sandbox=True)` 和 HTTP `POST /execute` 使用相同的参数替换后策略。违反策略返回本地 `E_SANDBOX_VIOLATION` / HTTP `422`，不启动 Chrome，也不构成页面、LLM 或第三方成功证据。
- Adapter 文件边界：严格 verify、根 CLI 和 SDK/API 的运行前预检会在读取或导入前拒绝符号链接 adapter 目录、核心文件和 manifest 声明文件，以 `security_issue` / `E_VERIFY_STATIC` 明确本地安装需重装，不把目录外内容误作已验证 adapter。根 CLI、`execute` 与 `POST /execute` 也会在导入命令或启动浏览器前执行同一生成模块源码扫描，拒绝禁用模式和非 UTF-8 内容；存在 manifest 时再复用 manifest 完整性检查，拒绝声明文件符号链接和哈希不匹配。
- Live explore 机器门禁：`doctor --json` 保留 `ready_for_explore` 的本地配置兼容语义，同时新增 `ready_for_live_explore` 与 `capabilities.generate_adapters.ready_for_live_explore`。只有严格 `--llm-live --require-capability generate_adapters` 成功后它们才为真，自动化不会把配置存在或 CDP 可用误作 provider 已连通。

这意味着 Q3 后续重点不再是「搭脚手架」，而是把已搭好的维护系统转换成用户可见的真实案例、可分发 adapter 资产和稳定集成路径。

截至 2026-08-26，案例目录为 8 total、4 active、3 candidate、1 known-gap；PyPI、npm 和 crates.io package-search 仍是 candidate，九项 adapter package、metadata validation、online smoke 证据均未完成。最近一次真实 `cliany-site doctor --llm-live --require-capability generate_adapters --json` 返回可重试的 `E_LLM_UNAVAILABLE`，因此 live LLM preflight 仍是生成 adapter package 与执行 online smoke 前必须保留的 blocker，而不是可由文档或离线证据替代的成功证明。

## 当前判断

2026-09-22 v0.16.356：共享执行器的 API/browser 分支已分离，普通动作与 API 失败回退会真正派发事件；dry-run 不执行页面动作；continue-on-error 不再隐藏 handler 错误。真实 Chromium 表单验证了输入、选择、点击与 dry-run 不变性，旧 v0.16.355 在同一测试中复现了 dry-run 修改页面。后续首要任务仍是原子 click/type 的 browser-use 接口迁移与生成 adapter 的完整回放验证，本次不宣称这些独立路径已修复。

后续首要任务：独立复现并修复并行审计提出的核心执行断点，包括普通 click/type/select 是否真正派发浏览器动作、原子 click/type 是否使用锁定 browser-use 支持的接口，以及 CLI/SDK/HTTP/workflow 的返回契约是否一致。以真实页面状态变化作为验收；Confluence/Jenkins 案例修复随后使用同一执行链验证。发布与离线测试通过不能替代这些端到端证据。

2026-09-22 第二轮真实案例审计：Jira 返回 5 条 issue；Confluence 搜索返回空列表，待核查有效性；Jenkins 公开包缺少 v3 必填字段，已降为 degraded。当前目录是 3 active、3 candidate、1 degraded、1 known-gap。安装与 dry-run 已补充 schema/domain 校验，避免哈希正确的坏包替换现有 adapter。下一轮优先处理 Confluence 空结果与采集脚本只检查信封的问题，Jenkins 恢复必须经过新包和真实 smoke。

2026-09-22：先修复 live preflight 的 JSON 模式兼容性；配置中的 provider 仍有 TLS 连接故障。下一次优先复核连通性并推进 PyPI 案例，若仍失败则复测已发布 active demo 的真实只读回放。9 月 9 日至 21 日没有新版本，日更目标未达成，需要恢复每日有实质改进且通过验证的发布节奏。

下一阶段的核心问题是：

1. 用户是否能在不理解内部发布/证据系统的情况下，看到清晰的公开路线和真实可运行场景。
2. 维护者是否能把 candidate 案例推进到 active，而不是只持续生产交接字段。
3. adapter 包是否能从本地生成资产变成可下载、可安装、可验证、可回滚的 release asset；远程安装必须绑定 HTTPS 和 SHA-256。
4. 探索、抽取、回放失败时，错误是否足够可解释，可以直接转化为测试、issue 或修复。
5. SDK/API/headless/remote CDP 是否有可复制示例，证明项目不只适合本机手动 CLI。

## 北极星指标

| 指标 | 2026-07-01 基线 | 2026-08-26 起的滚动目标 |
|------|------------------|------------------|
| 新用户首次成功路径 | 文档路径已成型，仍需更多真实资产支撑 | 10 分钟内完成安装、doctor、真实 demo replay，并知道下一步是否需要 LLM |
| 真实案例资产 | 4 个 active，3 个 candidate，1 个 known gap | 至少 8 个可验证案例；candidate 晋级证据和 release asset 可追溯 |
| adapter 可维护性 | metadata/package 校验和安全审计已进入门禁 | demo adapter 有 release asset、安装验证、回归报告和失败修复建议 |
| 探索/抽取可靠性 | LLM outage 和抽取质量已有结构化信号 | 常见失败能定位到 provider、页面状态、selector、字段质量或能力边界 |
| 集成可用性 | CLI 主路径强，SDK/API/headless 示例偏弱 | SDK、HTTP API、headless/remote CDP 均有可复制最小示例 |
| 发布节奏 | v0.16.356，GitHub Release / PyPI / 官网发布流程已跑通，PyPI latest 缓存滞后可由版本专属 endpoint 复核，官网 alias 由 `vercel inspect www.cliany.site` 复核，短暂远端传输失败有有限重试而持续失败仍阻断，首页与文档无 Google Fonts 运行时依赖，API 查询与写请求的非法、重复或未知字段都在 tag 前由回归保护，直接 SDK 的 browser-facing URL、workflow 文本、doctor live-preflight 参数与 session host 也会在资源创建前由回归保护，primary adapter handoff command aliases 与 doctor preflight evidence state 已进入维护者路径 | 每天 1~3 个可验证版本；每周至少 3 天有提交；发布后 publication audit 为绿 |

## 双视图维护规则

- 本文件是维护者执行版，允许包含版本节奏、门禁、验收命令和内部风险。
- [public-roadmap.md](public-roadmap.md) 是用户公开版，只描述用户会获得什么能力、哪些功能稳定、哪些仍实验性。
- 两份文档必须共享同一阶段划分：已完成、近期、中期、Q3 后段。
- 当本文件调整对外承诺、目标日期或能力状态时，同步检查公开版；当只调整内部命令、CI 或 release gate 时，不强制更新公开版。

## 产品主线

### 主线 A：真实案例与首次成功

目标：让新用户先跑通一个可理解的只读真实场景，再决定是否配置 LLM 生成自己的命令。

优先交付：

- 将 `pypi-project-search`、`npm-package-search`、`crates-io-crate-search` 从 candidate 推进到 active。
- 每个 active 案例都有 release adapter 包、离线 metadata 校验、只读 online smoke 摘要和示例 JSON envelope。
- README、README.zh、官网和公开路线图只展示已验证路径，不把 candidate 描述成已可用能力。

### 主线 B：adapter 生命周期

目标：adapter 能被生成、审计、打包、安装、验证、回滚，并在失败时有可执行修复建议。

优先交付：

- 明确 release asset 命名、hash、metadata schema v3、domain 校验和安装回滚路径。
- `market publish/install/rollback` 形成可复制的真实流程。
- `verify`、`validate_cases.py --packages-dir`、release readiness package gate 输出同一套失败原因。
- 生成代码安全审计继续阻止危险调用，不为通过测试放宽安全边界。

### 主线 C：探索、抽取与失败解释

目标：降低「偶尔成功」的浏览器自动化印象，强调可观测、可恢复、可解释。

优先交付：

- 继续扩充搜索/列表抽取质量 fixture，明确默认严格零匹配、`expects_nonempty=false` 的合法零匹配、字段缺失、partial quality 和严格模式错误；所有路径保留 `data.quality`。
- `explore` 失败区分 LLM provider、CDP、页面就绪、AXTree 语义匹配和能力不支持。
- 保持 AXTree 语义匹配原则，不引入脆弱 CSS selector 兜底。
- 失败报告能直接转成 issue 模板字段或回归测试输入。

### 主线 D：贡献者与维护自动化

目标：外部贡献者能在零真实 LLM key 环境下复现、修复、验证；维护者能按证据推进 release train。

优先交付：

- 贡献者入口继续围绕 `CLIANY_QA_OFFLINE=1`、case catalog、release readiness artifact 和 good-first issue 组织。
- Candidate issue artifacts 只作为证据交接，不替代真实 adapter package / online smoke。
- CI 继续扩展而不是重写，PR 默认不依赖真实 LLM key。
- 每周维护循环以 readiness/report 的 gate issues 为起点，而不是凭聊天记录判断。

### 主线 E：SDK/API 与远程运行

目标：证明 cliany-site 不只适合本机交互式 CLI，也能被服务、脚本和 headless 环境集成。

优先交付：

- SDK 最小示例覆盖 explore、execute、error envelope。
- HTTP API 示例覆盖启动、调用、错误处理和 session 边界。
- Docker/headless/remote CDP 路径重新验证，并记录不支持或实验性边界。
- Obscura 继续标注为实验性 provider；除非真实成功率明显提升，不新增 provider。

## 阶段归档

> 版本号是方向锚点，不再假设每周只对应一个 minor。每日仍按 1~3 个可验证版本发布；达到每日上限后只做下一版准备。

下表保留原始阶段的完成记录；2026-08-26 起的执行以本文件的五条产品主线、近期执行队列和每周维护者循环为准，不再把已经结束的日期当作当前承诺。

| 周期 | 主题 | 主要交付 | 验收标准 |
|------|------|----------|----------|
| 2026-06-10 ~ 2026-06-21 | 基础设施成型 | 首次成功路径、cases 命令、发布门禁、LLM preflight、CI 稳定化 | 已发布到 v0.16.256；Release/CI/Embodied CI 与 publication audit 全绿 |
| 2026-06-22 ~ 2026-07-07 | 真实案例晋级 | 3 个 candidate 案例补齐 adapter package、metadata validation、online smoke | `validate_cases.py --include-candidate-packages --strict` 通过；至少 1 个 candidate 晋级 active |
| 2026-07-08 ~ 2026-07-21 | adapter 生命周期闭环 | release asset 下载/安装/验证/回滚流程，package gate 与 failure hints 对齐 | README/官网展示可复制安装路径；package gate 失败给出明确 next action |
| 2026-07-22 ~ 2026-07-28 | 探索与抽取质量 | 搜索/列表抽取质量扩展，失败 envelope 与 issue 模板衔接 | 新增离线 fixture 和 pytest；默认严格零匹配、合法零匹配和 partial quality 都能稳定复现，且保留 `data.quality` |
| 2026-07-29 ~ 2026-08-05 | 1.0 alpha readiness | SDK/API/headless 示例，稳定/实验性能力清单，破坏性变更候选清单 | 发布 alpha readiness report；公开路线图标注下一阶段稳定承诺 |

## 近期执行队列

1. 选择一个 candidate 作为首要晋级对象，优先 `pypi-project-search`，因为 Python 用户与 PyPI 发布路径更贴近。
2. 运行 `cliany-site doctor --llm-live --require-capability generate_adapters --json`，如果返回 `summary.llm_live_preflight.ready=false`、`E_LLM_UNAVAILABLE` provider connection failure 或 `generate_adapters.ready=false`，记录 blocker，不伪造 adapter package evidence。
3. 生成 candidate adapter 包后放入 `~/.cliany-site/packages`，运行 candidate package validation。
4. 完成只读 online smoke，记录 JSON envelope 摘要和 `data.quality`；只有案例明确要求非空结果时才以 `row_count>0` 为验收条件，合法零匹配须由 `expects_nonempty=false` 明示。
5. 将案例状态从 candidate 改为 active 前，同步 README、README.zh、官网、cases README 和公开路线图。

## 发布与验证节奏

每日发布以“小而可验证”为原则：先读 readiness/plan 输出，再选择一条能在当天闭环的切片，最后按标准发版流程公开到 GitHub Release、PyPI 和官网。每天发布 1~3 个版本；当 `daily_release_limit_ok=false` 或 `release_count_today` 已达到 `max_daily_releases`，当天不再创建 tag。

推荐维护命令：

```bash
python scripts/plan_next_iteration.py --remote --json
python scripts/release_readiness.py --strict --remote
python scripts/validate_cases.py --strict
CLIANY_QA_OFFLINE=1 pytest tests/ -q
python scripts/check_release_publication.py --remote --json
```

如果改动涉及 candidate package：

```bash
python scripts/validate_cases.py --packages-dir ~/.cliany-site/packages --include-candidate-packages --strict
python scripts/release_readiness.py --packages-dir ~/.cliany-site/packages --require-packages --strict
```

如果改动涉及官网，继续按 `AGENTS.md` 的 Vercel 步骤从 `site/` 部署到 `cliany.site` 项目。

## 不做清单

- 不为了显得强大继续堆新 provider，除非能提高真实成功率。
- 不把真实 LLM key 放进 PR 门禁或 fork PR workflow。
- 不新增脆弱 CSS selector 兜底；元素定位继续以 AXTree 语义匹配为主。
- 不在 repo 内写入 adapter/session/snapshot 运行时状态。
- 不重写现有 CI 基础设施；只能扩展或新增。
- 不把 candidate 案例包装成 active 能力；缺少 release asset 或 online smoke 时必须保持 candidate。
- 不扩大 v1.0 前的破坏性 schema 变更，除非有迁移命令和清晰公告。

## 每周复盘问题

每周发布前回答这 7 个问题：

1. 本周版本让真实用户更容易成功了吗？
2. 是否至少推进了一个真实案例、adapter asset 或失败语义？
3. 是否有至少一个可复现案例或测试保护这次改动？
4. 是否更新了 CHANGELOG、README/官网或相关 docs？
5. 是否仍满足零真实 LLM key 的 PR 门禁？
6. 是否满足每日发布上限和每周三天提交记录？
7. 下周最小可交付版本是什么？
