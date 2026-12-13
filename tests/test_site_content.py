import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT_VERSION = str(tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"])


def test_final_release_copy_does_not_keep_current_preparation_banners():
    for relative in ("README.md", "README.zh.md", "site/index.html", "site/script.js", "site/docs/index.html"):
        text = (ROOT / relative).read_text(encoding="utf-8")
        for stale in ("release preparation, not published", "The unpublished391 candidate", "not published yet",
                      "Unpublished preparation; public distribution remains", "发布准备，尚未发布",
                      "未发布准备，公开分发仍为", "未发布391的SDK/HTTP", "v0.16.391 候选准备"):
            assert stale not in text, (relative, stale)
        assert "0.16.387" in text and "0/2" in text


def test_site_explains_recorded_workflow_fidelity_without_patching_old_adapters():
    index = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    script = (ROOT / "site" / "script.js").read_text(encoding="utf-8")
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    assert 'data-i18n="qs.workflowFidelity"' in index
    assert "A runtime upgrade does not patch old CLI files" in index
    assert "运行时升级不会改写旧 CLI" in script
    assert "A runtime upgrade does not patch old CLI files" in script
    assert "运行时升级不会改写旧 CLI" in docs
    for text in ("action_index", "action_indices", "probe", "baseline", "0.16.387", "0/2"):
        assert text in index and text in script and text in docs
    assert "JSON422" in docs and "E_VERIFY_STATIC" in docs


def test_site_explains_generated_parameter_integrity_without_legacy_promise():
    index = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    script = (ROOT / "site" / "script.js").read_text(encoding="utf-8")
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    assert 'data-i18n="qs.maintainer.sdkParams"' in index
    assert "From v0.16.383, SDK/HTTP reject undeclared" in script
    assert "从 v0.16.383 起，SDK/HTTP 会在浏览器工作前拒绝" in script
    assert "HTTP returns JSON 400" in index
    assert "legacy command_defs and value conversion are outside" in script
    for text in ("qurey", "unknown_params", "allowed_params", "dry_run=True", "E_INVALID_PARAM"):
        assert text in docs
    assert "这不是全部旧 adapter 的参数校验承诺" in docs


def test_site_docs_explain_jev_consent_and_session_boundary():
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    assert 'id="explore"' in docs
    assert "browser find --by intent" in docs
    assert "--allow-remote" in docs
    assert "TYPESAFE_API_KEY" in docs
    assert "不会点击、输入或自动生成 adapter" in docs
    assert "当前不支持恢复 LocalStorage" in docs


def test_site_keeps_safe_retry_scope_and_provider_availability_limits():
    index = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    script = (ROOT / "site" / "script.js").read_text(encoding="utf-8")
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    assert 'data-i18n="qs.maintainer.safeRetries"' in index
    assert "HTTP rejections stop without repeating" in script
    assert "不回显上游正文" in script
    assert "independent first use remain unverified" in index
    assert "explore_llm_attempt_error" in docs
    assert "retryable=false" in docs
    assert "其他旧进度事件仍可能含 workflow URL" in docs
    assert "llm-retry-diagnostics.md" in docs


def test_advanced_homepage_notes_are_collapsed_by_default():
    index = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    assert index.count('<details class="obscura-note reveal">') == 3
    for key in ("qs.contribute.title", "qs.maintainer.title", "obscura.title"):
        assert f'<summary class="obscura-title" data-i18n="{key}">' in index


def test_sdk_examples_include_an_async_entrypoint():
    for path in (ROOT / "README.md", ROOT / "README.zh.md", ROOT / "site" / "docs" / "index.html"):
        text = path.read_text(encoding="utf-8")
        assert "async def main():" in text
        assert "asyncio.run(main())" in text


def test_site_quickstart_matches_current_ten_minute_success_path():
    index = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    script = (ROOT / "site" / "script.js").read_text(encoding="utf-8")
    styles = (ROOT / "site" / "style.css").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    readme_zh = (ROOT / "README.zh.md").read_text(encoding="utf-8")
    evidence = (
        ROOT / "docs" / "user-evidence" / "2026-08-17-issues-apache-spark.md"
    ).read_text(encoding="utf-8")

    assert "cliany-site doctor" in index
    assert "10-Minute Success Path" in index
    assert "10 分钟成功路径" in docs
    assert "cliany-site cases" in index
    assert "cliany-site cases" in docs
    assert "issues.apache.org.cliany-adapter-v0.14.0.tar.gz" not in index
    assert "issues.apache.org.cliany-adapter-v0.14.0.tar.gz" not in docs
    assert "cliany-site verify issues.apache.org --json" not in index
    assert "cliany-site verify issues.apache.org --json" not in docs
    assert "cliany-site verify issues.apache.org --strict --json" in docs
    assert "cliany-site demo --case-id apache-jira-issues --json" in docs
    assert "2026-08-17" in index
    assert "2026-10-02" in docs
    assert "cliany-site verify issues.apache.org --strict --json" in evidence
    assert "cliany-site issues.apache.org list-issues --project SPARK --limit 5 --json" in evidence
    assert "It does not prove that the adapter is a downloadable release asset" in evidence
    assert "不需要先配置 LLM key" in docs
    assert "E_LLM_UNAVAILABLE" in docs
    assert "E_CDP_UNAVAILABLE" in docs
    assert "provider connection failure" in docs
    assert "generate_adapters.ready=false" in docs
    assert "Real Demo Case Proposal" in index
    assert "cliany-site cases --case-id pypi-project-search --issue-template" in index
    assert "Acceptance Criteria" in index
    assert "Primary Runbook" in index
    assert "Command SHA-256" in index
    assert "Promotion Command Plan Summary" in index
    assert "promotion_command_plan_summary" in index
    assert "issue_template_promotion_command_plan_summary" in index
    assert "candidate_promotions[*].promotion_command_plan_summary" in index
    assert "Promotion Command Plan</code> <code>command_sha256</code>" in index
    assert "<code>source</code> / <code>missing</code>" in index
    assert "Doctor Preflight Evidence Fields" in index
    assert "Doctor Preflight Evidence Template" in index
    assert "doctor_preflight_evidence_template" in index
    assert "doctor_preflight_evidence_template_field_count" in index
    assert "doctor_preflight_evidence_template_sha256" in index
    assert "summary.capabilities.generate_adapters.local_ready" in docs
    assert "summary.capabilities.generate_adapters.local_blockers" in docs
    assert "doctor_preflight_state_fields" in index
    assert "doctor_preflight_state_statuses" in index
    assert "preflight_state.status" in index
    assert "preflight_state.ready_for_adapter_package" in index
    assert "preflight_state.primary_reason" in index
    assert "preflight_state.reason_codes" in index
    assert "preflight_state.next_action" in index
    assert "missing_fields" in index
    assert "--doctor-json /tmp/cliany-doctor-preflight.json --json" in index
    assert "doctor_preflight_evidence_values" in index
    assert "doctor_preflight_evidence_ok" in index
    assert "doctor_preflight_evidence_missing_count" in index
    assert "doctor_preflight_state" in index
    assert "cases/manifest.json" in index
    assert "python scripts/validate_cases.py --strict" in index
    assert "cliany-site cases --case-id &lt;id&gt; --evidence-bundle --json" in index
    assert "promotion_command_plan[*].command_sha256" in index
    assert "cliany-site cases --status candidate --promotion-plan" in index
    assert "primary_issue_template_command" in index
    assert "promotion_plan.primary_doctor_preflight_evidence_template_sha256" in index
    assert "promotion_plan.primary_llm_live_preflight_command_sha256" in index
    assert "primary_doctor_preflight_evidence_template_sha256" in index
    assert "task_queue[*].doctor_preflight_evidence_template_sha256" in index
    assert "task_queue[*].llm_live_preflight_command_sha256" in index
    assert "promotion_evidence_summary.primary_next_task.doctor_preflight_evidence_template_sha256" in index
    assert "scripts/validate_cases.py --report" in index
    assert "scripts/validate_cases.py --strict" in index
    assert "promotion_evidence_primary_doctor_preflight_evidence_template_sha256" in index
    assert "promotion_evidence_primary_llm_live_preflight_command_sha256" in index
    assert "Candidate Promotion Runbook" in index
    assert "docs/candidate-promotion-runbook.md" in index
    assert "pypi.org-&lt;version&gt;.cliany-adapter.tar.gz" in index
    assert "issue_template_json_command" in index
    assert "primary_next_task_acceptance_criteria" in index
    assert "preflight_required" in index
    assert "preflight_blocker" in index
    assert "python scripts/plan_next_iteration.py --issues-dir" in index
    assert "Primary Acceptance Criteria" in index
    assert "docs/good-first-issues.md" in index
    assert "docs/weekly-maintainer-loop.md" in index
    assert "python scripts/release_readiness.py --json" in index
    assert "python scripts/check_release_cadence.py --json" in index
    assert "next_actions" in index
    assert "weekly_commit_cadence_ok" in index
    assert "release_count_today" in index
    assert "max_daily_releases" in index
    assert "daily_release_limit_ok" in index
    assert "daily_release_cap_blocked" in index
    assert "daily_release_resume_date" in index
    assert "case_promotion_evidence_primary_llm_live_preflight_required" in index
    assert "case_promotion_evidence_primary_llm_live_preflight_command_sha256" in index
    assert "case_promotion_evidence_primary_llm_live_preflight_blocker_comment" in index
    assert "case_promotion_evidence_primary_doctor_preflight_blocker_comment" in index
    assert "case_promotion_evidence_primary_doctor_preflight_evidence_template_sha256" in index
    assert "case_promotion_doctor_preflight_evidence_template_sha256" in index
    assert "doctor_preflight_evidence_fields" in index
    assert "candidate_promotions[*].issue_template_command" in index
    assert "issue-metadata.json" in index
    assert "Candidate Promotion Runbook" in docs
    assert "docs/candidate-promotion-runbook.md" in docs
    assert "pypi.org-&lt;version&gt;.cliany-adapter.tar.gz" in docs
    assert "cliany-site pypi.org search-packages --query cliany-site --json" in docs
    assert "cliany-site cases --case-id &lt;id&gt; --evidence-bundle --json" in docs
    assert (
        "audit_candidate_issues.py --repo pearjelly/cliany.site "
        "--doctor-json /tmp/cliany-doctor-preflight.json"
    ) in docs
    assert "1-3 releases/day loop" in index
    assert f"Current baseline: v{PROJECT_VERSION}" in index
    assert 'data-i18n="qs.maintainer.firstGeneration"' in index
    assert "'qs.maintainer.firstGeneration'" in script
    assert "preserves the observed starting URL and model" in script
    assert 'data-i18n="qs.maintainer.semanticExtract"' in index
    assert "'qs.maintainer.semanticExtract'" in script
    assert "missing regions cannot masquerade as valid zero matches" in script
    assert "new semantic adapters require a supporting runtime" in index
    assert 'data-i18n="qs.maintainer.semanticPlan"' in index
    assert "One shared correction stays within the original step budget" in script
    assert "类名候选不代表唯一语义身份" in docs
    assert "browser extract --target-json" in docs
    assert "新语义 adapter 需要 v0.16.380" in docs
    assert "首次探索只在发现" in docs
    assert "issues/55" in index
    assert 'data-i18n="qs.pythonDocs.title"' in index
    assert "'qs.pythonDocs.title'" in script
    assert 'data-i18n="qs.maintainer.challengeNavigate"' in index
    assert "Chrome 导航会检查实际页面语义树" in script
    assert "Repeated boolean query keys also return" in index
    assert "Repeated <code>require_capability</code> and <code>domain</code> keys" in index
    assert "POST /explore, POST /execute, and POST /login now require non-empty text fields" in index
    assert "HTTP write endpoints reject unknown JSON fields" in index
    assert "Dependabot now groups GitHub Actions upgrades" in index
    assert "actions/setup-python@v7" in index
    assert f"当前基线：v{PROJECT_VERSION}" in script
    assert "重复布尔键同样返回" in script
    assert "重复 <code>require_capability</code> 与 <code>domain</code> 键也返回" in script
    assert "POST /explore、POST /execute 与 POST /login 现在要求必填文本字段为非空字符串" in script
    assert "HTTP 写端点会以 <code>BAD_REQUEST</code>/400 拒绝未知 JSON 字段" in script
    assert "POST /explore and POST /login reject non-http(s)" in index
    assert "POST /explore</code> 与 <code>POST /login</code> 会在 SDK 或浏览器工作前" in script
    assert "ClanySite.explore() and ClanySite.login()" in index
    assert "ClanySite.explore()</code> 与 <code>ClanySite.login()" in script
    assert "Direct SDK <code>doctor()</code> accepts only a real boolean" in index
    assert "直接调用 SDK <code>doctor()</code> 时，<code>llm_live</code> 必须是实际布尔值" in script
    assert "Direct SDK <code>explore()</code> requires a non-blank workflow description" in index
    assert "workflow 必须是非空文本" in script
    assert (
        "malformed <code>force</code>, <code>params</code>, <code>dry_run</code>, "
        "<code>sandbox</code>, or <code>detail</code> values"
    ) in script
    assert "save_session(domain)</code> validates a host before opening Chrome" in script
    assert "Synchronous <code>save_session(domain, cdp_url=..., headless=...)</code>" in index
    assert "同步 <code>save_session(domain, cdp_url=..., headless=...)</code>" in script
    assert "save_session(domain)</code> 只接受可带合法端口的主机名" in docs
    assert "同步 <code>save_session(domain, cdp_url=..., headless=...)</code>" in docs
    assert "同步 <code>execute()</code> 支持 <code>sandbox=True</code>" in docs
    assert "构造 explorer 或浏览器 session 前返回 <code>INVALID_URL</code>" in docs
    assert "truthy 字符串意外启动 live preflight" in docs
    assert "Dependabot 现在将 GitHub Actions 升级合并为一个可审阅提案" in script
    assert "actions/setup-python@v7" in script
    assert f'en: "Current baseline: v{PROJECT_VERSION}.' in script
    assert f"en: 'Current baseline: v{PROJECT_VERSION}." not in script
    assert "adapter package is runnable" in index
    assert "adapter package 是否可运行" in script
    assert "source-safety scan" in index
    assert "源码安全扫描" in script
    assert "ready_for_live_explore=true" in index
    assert "ready_for_live_explore=true" in script
    assert "local_blockers" in index
    assert "E_LLM_DISABLED" in docs
    assert "普通 <code>doctor --llm-live</code> 也会把缺少 key 指向配置修复" in docs
    assert "普通 <code>doctor --json</code> 在硬检查失败时也返回同一套稳定错误码" in docs
    assert "local_blockers" in script
    assert "live_blockers=[&quot;llm_live&quot;]" in index
    assert "live_blockers=[&quot;llm_live&quot;]" in script
    assert "E_VERIFY_STATIC" in index
    assert "E_VERIFY_STATIC" in script
    assert "ADAPTER_NOT_FOUND" in index
    assert "ADAPTER_NOT_FOUND" in script
    assert "<code>404</code> 表示 adapter 或命令不存在" in docs
    assert "<code>503</code> 表示 Chrome 或 LLM 依赖暂不可用" in docs
    assert "params</code> 必须是对象" in docs
    assert (
        "必填 <code>url</code>、<code>workflow</code>、<code>domain</code> "
        "与 <code>command</code> 必须是非空字符串"
    ) in docs
    assert "不会让畸形 JSON 变成意外服务端错误" in docs
    assert "写操作端点只接受已声明字段，未知字段会在进入 SDK 前返回" in docs
    assert "不含空白、带 host 的 <code>http</code> 或 <code>https</code> URL" in docs
    assert "an `http` or `https` URL with a host and no whitespace" in readme
    assert "不含空白、带 host 的 `http` 或 `https` URL" in readme_zh
    assert 'cliany-site --headless serve --port 8080' in docs
    assert 'cliany-site --cdp-url "ws://chrome:9222" serve --port 8080' in docs
    assert "GET /health" in docs
    assert "doctor(llm_live=True, require_capability=\"generate_adapters\")" in docs
    assert "llm_live=true" in docs
    assert "require_capability=generate_adapters" in docs
    assert "GET /verify?domain=&lt;domain&gt;" in docs
    assert "await cs.verify(\"github.com\")" in docs
    assert "await cs.verify(\"github.com\")" in readme
    assert "await cs.verify(\"github.com\")" in readme_zh
    assert "GET /verify" in readme
    assert "GET /verify" in readme_zh
    assert "doctor(llm_live=True, require_capability=\"generate_adapters\")" in readme
    assert "doctor(llm_live=True, require_capability=\"generate_adapters\")" in readme_zh
    assert "llm_live=true&require_capability=generate_adapters" in readme
    assert "llm_live=true&require_capability=generate_adapters" in readme_zh
    assert "doctor()</code> 现在复用 CLI 的结构化" in docs
    assert "Python SDK and GET /doctor now reuse the CLI structured checks" in index
    assert "Python SDK 与 GET /doctor 现在复用 CLI 的结构化 checks" in script
    assert "静态 adapter 检查，不会连接 Chrome 或 LLM" in docs
    assert '"service":"cliany-site"' in docs
    assert "liveness probe" in docs
    assert "marketplace dry run only preflights the package" in script
    assert "64 个字符小写十六进制 SHA-256 摘要" in script
    assert "lowercase 64-character hexadecimal SHA-256 of the completed archive" in script
    assert "market publish" in index
    assert "package_sha256" in index
    assert "lowercase 64-character hexadecimal SHA-256 of the completed archive" in index
    assert f"v{PROJECT_VERSION} · Python" in docs
    assert "GET /adapters?detail=" in docs
    assert "BAD_REQUEST" in docs
    assert "各只能出现一次" in docs
    assert "require_capability</code> 与 <code>domain</code> 各只能出现一次" in docs
    assert "重复 domain 返回 <code>BAD_REQUEST</code> / <code>400</code>" in docs
    assert "持续失败和 HTTP 响应仍是阻断证据" in docs
    assert "fonts.googleapis.com" not in index
    assert "fonts.gstatic.com" not in index
    assert "fonts.googleapis.com" not in docs
    assert "fonts.gstatic.com" not in docs
    assert "system-ui" in styles
    assert "ui-monospace" in styles
    assert "E_SANDBOX_VIOLATION" in docs
    assert "root --sandbox" in index
    assert "路线图版本滞后会在创建 tag 前阻断发布" in docs
    assert "scripts/capture_active_demo_evidence.py" in docs
    assert "daily_release_capacity_remaining" in script
    assert "rate-limit <code>403</code>" in index
    assert "限流型" in script
    assert "Retry-After" in index
    assert "reset 时间戳" in script
    assert "installed_version" in docs
    assert "installed_version=null" in docs
    assert "would_replace" in docs
    assert "audit_candidate_issues.py" in docs
    assert "unexpected" in docs
    assert "实际 title 和 URL" in docs
    assert "issue_template_command" in index
    assert "GraphQL" in index
    assert "HTTP <code>500/502/503/504</code>" in index
    assert "issue_template_command" in script
    assert "GraphQL" in script
    assert "HTTP <code>500/502/503/504</code>" in script
    assert "不会创建公网 issue" in script
    assert "cliany-site demo --case-id apache-jira-issues --json" in index
    assert "data-clipboard=\"cliany-site demo --case-id apache-jira-issues --json\"" in index
    assert "verify --strict" in docs
    assert "固定 SHA-256 安装" in docs
    assert "不覆盖已有 adapter" in docs
    assert "cliany-site cases --status active" in docs
    assert "data.row_count &gt;= 1" in docs
    assert "会把未来的 adapter 命令标为“当前不可运行”" in docs
    assert "不能当作 active demo 快速命令" in docs
    assert "provider 预检失败时" in docs
    assert "local_ready=true" in docs
    assert "cliany-site doctor --llm-live --require-capability generate_adapters --json" in docs
    assert "ready_for_live_explore" in docs
    assert "commands.py" in docs
    assert "click.Group" in index
    assert "click.Group" in script
    assert "POST /execute" in docs
    assert "E_VERIFY_STATIC" in docs
    assert "不会先启动浏览器" in docs
    assert "命令模块或 manifest" in docs
    assert "声明文件必须是普通文件且哈希匹配" in docs
    assert "E_PARSE_FAILED" in index
    assert "E_PARSE_FAILED" in script
    assert "Generated adapter commands now preserve failed JSON envelopes and exit nonzero" in index
    assert "生成的 adapter 命令会保留失败 JSON envelope 并以非零状态退出" in script
    assert "cliany-site [ROOT OPTIONS] explore" in docs
    assert "--record / --no-record" in docs
    assert 'cliany-site --headless explore "https://github.com" "搜索仓库" --json' in docs
    assert 'cliany-site --cdp-url "ws://localhost:9222" explore "https://github.com" "搜索仓库" --json' in docs
    assert 'cliany-site explore "https://github.com" "搜索仓库" \\\n+  --headless' not in docs
    assert "--headless      无头模式（服务器/CI 环境）" not in docs
    assert "--cdp-url &lt;ws://host:port&gt;" not in docs
    assert "### Server and Docker Browser Setup" in readme
    assert 'cliany-site --headless explore "https://github.com" "Search repositories" --json' in readme
    assert (
        'cliany-site --cdp-url "ws://chrome:9222" explore '
        '"https://github.com" "Search repositories" --json' in readme
    )
    assert 'cliany-site --headless serve --port 8080' in readme
    assert 'cliany-site --cdp-url "ws://chrome:9222" serve --port 8080' in readme
    assert "curl -i http://localhost:8080/health" in readme
    assert '"service":"cliany-site"' in readme
    assert 'cliany-site --headless serve --port 8080' in readme_zh
    assert 'cliany-site --cdp-url "ws://chrome:9222" serve --port 8080' in readme_zh
    assert "curl -i http://localhost:8080/health" in readme_zh
    assert '"service":"cliany-site"' in readme_zh
    assert "cliany-site demo --case-id apache-jira-issues --json" in docs
    assert "exposes <code>recommended_commands</code>" in script
    assert "verify --strict" in script
    assert "commands.py" in script
    assert "package_sha256" in docs
    assert "64 个字符小写十六进制 SHA-256 摘要" in docs
    assert "pypi-project-search" in index
    assert "E_LLM_UNAVAILABLE" in index
    assert "expects_nonempty" in index
    assert "list/search/read/extract" in index
    assert "extract action" in index
    assert "expects_nonempty=false" in script
    assert "list/search/read/extract" in script
    assert "extract action" in script
    assert "not silently rewritten" in script
    assert "expects_nonempty=false" in docs
    assert "data.quality" in docs
    assert "data.quality.field_blank_rows" in index
    assert "data.quality.field_blank_rows" in docs
    assert "data.quality.field_blank_rows" in script
    assert "read-" in docs
    assert "extract-" in docs
    assert "E_EMPTY_RESULT" in docs
    assert "cliany-site market install &lt;package&gt; --dry-run --json" in index
    assert "--sha256 &lt;64-hex-sha256&gt;" in index
    assert "<code>requires_force=true</code> 的只读计划" in docs
    assert "website alias inspect" in index
    assert "PyPI version-specific publication audit" in index
    assert "10-Minute Success Path" in script
    assert "至少一条 issue" in script
    assert "cliany-site cases --case-id suitecrm-accounts" in docs
    assert "primary_next_task_acceptance_criteria" in script
    assert "cliany-site cases --case-id &lt;id&gt; --evidence-bundle --json" in script
    assert "promotion_command_plan[*].command_sha256" in script
    assert "cliany-site cases --status candidate --promotion-plan" in script
    assert "primary_issue_template_command" in script
    assert "promotion_plan.primary_doctor_preflight_evidence_template_sha256" in script
    assert "promotion_plan.primary_llm_live_preflight_command_sha256" in script
    assert "primary_doctor_preflight_evidence_template_sha256" in script
    assert "task_queue[*].doctor_preflight_evidence_template_sha256" in script
    assert "task_queue[*].llm_live_preflight_command_sha256" in script
    assert "promotion_evidence_summary.primary_next_task.doctor_preflight_evidence_template_sha256" in script
    assert "scripts/validate_cases.py --report" in script
    assert "scripts/validate_cases.py --strict" in script
    assert "promotion_evidence_primary_doctor_preflight_evidence_template_sha256" in script
    assert "promotion_evidence_primary_llm_live_preflight_command_sha256" in script
    assert "Candidate Promotion Runbook" in script
    assert "docs/candidate-promotion-runbook.md" in script
    assert "pypi.org-&lt;version&gt;.cliany-adapter.tar.gz" in script
    assert "issue_template_json_command" in script
    assert "python scripts/plan_next_iteration.py --issues-dir" in script
    assert "Primary Acceptance Criteria" in script
    assert "Generate Your Own" in script
    assert "After Your First Success" in script
    assert "cliany-site cases --case-id pypi-project-search --issue-template" in script
    assert "Acceptance Criteria" in script
    assert "Primary Runbook" in script
    assert "Command SHA-256" in script
    assert "Promotion Command Plan Summary" in script
    assert "promotion_command_plan_summary" in script
    assert "issue_template_promotion_command_plan_summary" in script
    assert "candidate_promotions[*].promotion_command_plan_summary" in script
    assert "Promotion Command Plan</code> <code>command_sha256</code>" in script
    assert "<code>source</code> / <code>missing</code>" in script
    assert "Doctor Preflight Evidence Fields" in script
    assert "Doctor Preflight Evidence Template" in script
    assert "doctor_preflight_evidence_template" in script
    assert "doctor_preflight_evidence_template_field_count" in script
    assert "doctor_preflight_evidence_template_sha256" in script
    assert "--doctor-json /tmp/cliany-doctor-preflight.json --json" in script
    assert "doctor_preflight_evidence_values" in script
    assert "doctor_preflight_evidence_ok" in script
    assert "doctor_preflight_evidence_missing_count" in script
    assert "doctor_preflight_state" in script
    assert "doctor_preflight_state_fields" in script
    assert "doctor_preflight_state_statuses" in script
    assert "preflight_state.status" in script
    assert "preflight_state.ready_for_adapter_package" in script
    assert "preflight_state.primary_reason" in script
    assert "preflight_state.reason_codes" in script
    assert "preflight_state.next_action" in script
    assert "missing_fields" in script
    assert "First-time contributors" in script
    assert "Maintainer Loop" in script
    assert "weekly_commit_cadence_ok" in script
    assert "release_count_today" in script
    assert "max_daily_releases" in script
    assert "daily_release_limit_ok" in script
    assert "daily_release_cap_blocked" in script
    assert "daily_release_resume_date" in script
    assert "case_promotion_evidence_primary_llm_live_preflight_command_sha256" in script
    assert "case_promotion_evidence_primary_llm_live_preflight_blocker_comment" in script
    assert "case_promotion_evidence_primary_doctor_preflight_blocker_comment" in script
    assert "case_promotion_evidence_primary_doctor_preflight_evidence_template_sha256" in script
    assert "case_promotion_doctor_preflight_evidence_template_sha256" in script
    assert "doctor_preflight_evidence_fields" in script
    assert "candidate_promotions[*].issue_template_command" in script
    assert "issue-metadata.json" in script
    assert "cliany-site market install &lt;package&gt; --dry-run --json" in script
    assert "--sha256 &lt;64-hex-sha256&gt;" in script
    assert "website alias inspect" in script
    assert "pypi_latest_version" in script
    assert ".first-success-card .code-block-container" in styles
    assert ".first-success-card .copy-btn" in styles
    assert "position: static;" in styles
    assert ".first-success-card .code-block" in styles
    assert "white-space: pre-wrap;" in styles


def test_site_doctor_docs_use_current_json_envelope_and_external_wss_check():
    docs = (ROOT / "site" / "docs" / "index.html").read_text(encoding="utf-8")
    quickstart = (ROOT / "docs" / "quickstart-10min.md").read_text(encoding="utf-8")

    # Legacy doctor JSON example must not remain in public docs (#147).
    assert '{"success": true, "data": {"cdp": true' not in docs
    assert '"ok": true' in docs
    assert '"name": "cdp"' in docs
    assert '"ready_for_explore": false' in docs
    assert '"code": "E_CDP_UNAVAILABLE"' in docs
    assert "data.checks[]" in docs
    assert "error.details.checks[]" in docs
    assert "CLIANY_CDP_TIMEOUT=15 cliany-site doctor --json" in docs
    assert "CLIANY_CDP_URL" in docs
    assert "CLIANY_CDP_TIMEOUT" in docs

    assert "CLIANY_CDP_TIMEOUT=15 cliany-site doctor --json" in quickstart
    assert "data.checks[]" in quickstart
    assert "error.details.checks[]" in quickstart

