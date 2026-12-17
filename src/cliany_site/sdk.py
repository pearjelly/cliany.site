# ---------------------------------------------------------------------------
# cliany-site Python SDK — 程序化调用接口
# ---------------------------------------------------------------------------
"""cliany-site 的 Python SDK，支持同步和异步调用。

用法示例::

    # 同步便捷函数
    from cliany_site.sdk import doctor, execute, explore, list_adapters, verify

    result = doctor()
    adapters = list_adapters()
    verification = verify("github.com")

    # 异步上下文管理器
    from cliany_site.sdk import ClanySite

    async with ClanySite() as cs:
        result = await cs.explore("https://github.com", "搜索仓库")
        adapters = await cs.list_adapters()
        verification = await cs.verify("github.com")
"""

from __future__ import annotations

import asyncio
import json
import logging
from types import TracebackType
from typing import TYPE_CHECKING, Any
from urllib.parse import urlparse

if TYPE_CHECKING:
    from collections.abc import Coroutine
    from typing import TypeVar

    from browser_use.browser.session import BrowserSession

    from cliany_site.browser.cdp import CDPConnection

    _T = TypeVar("_T")

from cliany_site.browser.navigation import NavigationTransportError, classify_navigation_transport
from cliany_site.config import get_config
from cliany_site.errors import (
    CDP_UNAVAILABLE,
    EXECUTION_FAILED,
    EXPLORE_FAILED,
    LLM_UNAVAILABLE,
    CdpError,
    DataCommandQualityError,
    LlmUnavailableError,
)
from cliany_site.response import error_response, success_response
from cliany_site.url_validation import is_safe_http_url, is_safe_session_domain

logger = logging.getLogger(__name__)


def _browser_unavailable_response() -> dict[str, Any]:
    return error_response(
        CDP_UNAVAILABLE,
        "无法建立浏览器 CDP 会话。",
        "请检查 Chrome 是否运行以及 CDP 地址和端口配置；运行 cliany-site doctor --json 后重试。",
        details={"phase": "browser_connect"},
    )


def _navigation_transport_response(exc: NavigationTransportError) -> dict[str, Any]:
    return error_response("E_PAGE_NOT_READY", str(exc), exc.hint, details=exc.details)


# ---------------------------------------------------------------------------
# 核心异步上下文管理器
# ---------------------------------------------------------------------------


class ClanySite:
    """cliany-site 的异步 SDK 入口。

    用法::

        async with ClanySite() as cs:
            result = await cs.explore("https://github.com", "搜索仓库")
            info = await cs.doctor()
            adapters = await cs.list_adapters()

    参数:
        cdp_url: 自定义 CDP 连接地址（如 ``ws://host:9222``）
        headless: 是否以 Headless 模式启动 Chrome
        port: CDP 端口号（默认 9222）
    """

    def __init__(
        self,
        cdp_url: str | None = None,
        headless: bool | None = None,
        port: int | None = None,
    ) -> None:
        self._cdp_url = cdp_url
        self._headless = headless
        self._port = port
        self._cdp: CDPConnection | None = None
        self._session: BrowserSession | None = None

    async def __aenter__(self) -> ClanySite:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        await self.close()

    async def close(self) -> None:
        """释放 CDP 连接和浏览器资源。"""
        if self._cdp is not None:
            await self._cdp.disconnect()
            self._cdp = None
            self._session = None

    async def _ensure_cdp(self) -> CDPConnection:
        if self._cdp is None:
            from cliany_site.browser.cdp import CDPConnection

            cfg = get_config()
            provider_name = cfg.browser_provider or None
            self._cdp = CDPConnection(
                cdp_url=self._cdp_url,
                headless=self._headless,
                provider_name=provider_name,
            )
        return self._cdp

    async def _ensure_browser_session(self) -> BrowserSession:
        """确保浏览器会话已建立并返回 BrowserSession 实例。"""
        cdp = await self._ensure_cdp()
        if self._session is None:
            port = self._port or get_config().cdp_port
            if not await cdp.check_available(port):
                raise CdpError(f"Chrome CDP 不可用 (port={port})")
            self._session = await cdp.connect(port)
        return self._session

    # ── explore ──────────────────────────────────────────

    async def explore(
        self,
        url: str,
        workflow_description: str,
        *,
        force: bool = False,
    ) -> dict[str, Any]:
        """探索网站工作流并生成 CLI adapter。

        Args:
            url: 目标网站 URL
            workflow_description: 工作流描述（中文或英文）
            force: 是否强制覆盖已有 adapter

        Returns:
            标准信封格式 ``{"success": bool, "data": {...}, "error": ...}``
        """
        if not is_safe_http_url(url):
            return error_response(
                "INVALID_URL",
                "url 必须是不含空白、带 host 的 http 或 https URL",
            )
        if not isinstance(workflow_description, str) or not workflow_description.strip():
            return error_response(
                "E_INVALID_PARAM",
                "workflow_description 必须是非空字符串。",
                "请传入要自动化的浏览器工作流描述。",
            )
        if not isinstance(force, bool):
            return error_response(
                "E_INVALID_PARAM",
                "force 必须是布尔值。",
                "请传入 True 或 False。",
            )

        from cliany_site.codegen.generator import AdapterGenerator, _safe_domain, save_adapter
        from cliany_site.codegen.merger import AdapterMerger
        from cliany_site.explorer.engine import WorkflowExplorer

        try:
            explorer = WorkflowExplorer(
                cdp_url=self._cdp_url,
                headless=self._headless,
            )
            explore_result = await explorer.explore(url, workflow_description, port=self._port)
        except LlmUnavailableError as e:
            auth_failed = e.status_code in {401, 403}
            return error_response(
                "E_LLM_AUTH_FAILED" if auth_failed else "E_LLM_UNAVAILABLE",
                "LLM 服务认证失败。" if auth_failed else "LLM 服务调用失败。",
                (
                    "请检查所选 LLM 服务的密钥、账户权限和 API 地址。" if auth_failed
                    else "请检查请求与服务配置。" if not e.retryable
                    else "请稍后重试；如果持续失败，请检查服务地址和上游状态。"
                ),
                details=e.invocation_details,
            )
        except NavigationTransportError as e:
            return _navigation_transport_response(e)
        except ConnectionError as e:
            return error_response(CDP_UNAVAILABLE, str(e), "请确保 Chrome CDP 可用")
        except DataCommandQualityError as e:
            return error_response(
                "E_EMPTY_RESULT",
                str(e),
                "请重新探索并确认数据命令的提取结果",
                details=e.details,
            )
        except OSError as e:
            if "API" in str(e) or "Key" in str(e):
                return error_response(LLM_UNAVAILABLE, str(e))
            return error_response(EXPLORE_FAILED, str(e))
        except (RuntimeError, ValueError) as e:
            return error_response(EXPLORE_FAILED, f"探索失败: {e}")

        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        adapter_dir = get_config().adapters_dir / _safe_domain(domain)

        adapter_has_core_files = any(
            path.exists() or path.is_symlink()
            for path in (adapter_dir / "commands.py", adapter_dir / "metadata.json")
        )
        if force or not adapter_has_core_files:
            gen = AdapterGenerator()
            code = gen.generate(explore_result, domain)
            metadata = {"source_url": url, "workflow": workflow_description}
            adapter_path = save_adapter(domain, code, metadata, explore_result=explore_result)
            commands_list = [cmd.name for cmd in explore_result.commands]
            return success_response(
                {
                    "domain": domain,
                    "adapter_path": adapter_path,
                    "adapter_mode": "created",
                    "commands": commands_list,
                    "commands_count": len(commands_list),
                    "pages_explored": len(explore_result.pages),
                    "actions_found": len(explore_result.actions),
                }
            )
        else:
            merger = AdapterMerger(domain)
            merge_result = merger.merge(explore_result, json_mode=True, workflow=workflow_description)
            commands_list = [cmd.get("name", "") for cmd in merge_result.merged]
            adapter_path = str(merger.metadata_path.parent / "commands.py")
            return success_response(
                {
                    "domain": domain,
                    "adapter_path": adapter_path,
                    "adapter_mode": "merged",
                    "commands": commands_list,
                    "commands_added": merge_result.added_count,
                    "commands_total": merge_result.total_count,
                    "pages_explored": len(explore_result.pages),
                    "actions_found": len(explore_result.actions),
                }
            )

    # ── execute ──────────────────────────────────────────

    async def execute(
        self,
        domain: str,
        command: str,
        *,
        params: dict[str, Any] | None = None,
        dry_run: bool = False,
        sandbox: bool = False,
    ) -> dict[str, Any]:
        """执行指定域名 adapter 中的命令。

        Args:
            domain: 网站域名（如 ``github.com``）
            command: 命令名称（如 ``search``）
            params: 命令参数字典
            dry_run: 是否仅验证而不真正执行
            sandbox: 是否在连接浏览器前限制跨域导航和危险操作

        Returns:
            标准信封格式
        """
        from cliany_site.marketplace import validate_adapter_domain

        try:
            validate_adapter_domain(domain)
        except ValueError:
            return error_response(
                "E_INVALID_PARAM",
                "domain 必须是单个安全 adapter 目录名。",
                "请传入已安装 adapter 的域名，例如 github.com。",
            )
        if not isinstance(command, str) or not command.strip():
            return error_response(
                "E_INVALID_PARAM",
                "command 必须是非空字符串。",
                "请传入已安装 adapter 中声明的命令名。",
            )
        if params is not None and not isinstance(params, dict):
            return error_response(
                "E_INVALID_PARAM",
                "params 必须是对象。",
                "请传入字典，或省略 params。",
            )
        if not isinstance(dry_run, bool) or not isinstance(sandbox, bool):
            return error_response(
                "E_INVALID_PARAM",
                "dry_run 和 sandbox 必须是布尔值。",
                "请传入 True 或 False。",
            )

        cfg = get_config()
        metadata_path = cfg.adapters_dir / domain / "metadata.json"
        if not metadata_path.exists():
            return error_response(
                "ADAPTER_NOT_FOUND",
                f"未找到 adapter: {domain}",
                "请先运行 explore 生成 adapter",
            )

        from cliany_site.commands.verify import _scan_security, _verify_manifest
        from cliany_site.loader import adapter_path_security_issues, load_adapter_from_path
        from cliany_site.metadata import LegacyMetadataError, MetadataParseError, load_metadata

        diagnostic: dict[str, str] | None = None
        path_issues = adapter_path_security_issues(
            metadata_path.parent, ("metadata.json", "commands.py", "manifest.json")
        )
        if path_issues:
            diagnostic = {"verdict": "security_issue", "reason": "; ".join(path_issues)}
        else:
            try:
                load_metadata(metadata_path)
            except LegacyMetadataError:
                pass
            except MetadataParseError as exc:
                diagnostic = {"verdict": "schema_error", "reason": str(exc)}
            else:
                commands_py = metadata_path.parent / "commands.py"
                if not commands_py.is_file():
                    diagnostic = {
                        "verdict": "commands_missing",
                        "reason": "commands.py 不是可加载的普通文件" if commands_py.exists() else "commands.py 不存在",
                    }
                else:
                    security_issues = _scan_security(commands_py)
                    if security_issues:
                        diagnostic = {
                            "verdict": "security_issue",
                            "reason": "; ".join(security_issues),
                        }
                    else:
                        manifest_result = _verify_manifest(metadata_path.parent, domain)
                        if manifest_result["status"] == "error":
                            diagnostic = {
                                "verdict": "manifest_error",
                                "reason": "; ".join(manifest_result["issues"]),
                            }
                        else:
                            _group, load_error = load_adapter_from_path(commands_py, domain)
                            if load_error is not None:
                                diagnostic = {"verdict": "commands_unloadable", "reason": load_error}
        if diagnostic is not None:
            return error_response(
                "E_VERIFY_STATIC",
                f"适配器 '{domain}' 无法加载：{diagnostic['reason']}",
                f"运行 cliany-site verify {domain} --strict --json 查看并修复静态校验失败。",
                details={"domain": domain, **diagnostic},
            )

        from cliany_site.action_runtime import execute_action_steps
        from cliany_site.session import load_session

        try:
            metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as e:
            return error_response(EXECUTION_FAILED, f"读取 adapter 元数据失败: {e}")

        recorded_commands = metadata.get("commands", [])
        command_defs = [
            item for item in recorded_commands
            if isinstance(item, dict) and "actions" in item
        ] if isinstance(recorded_commands, list) else []
        generated_command = any(item.get("name") == command for item in command_defs)
        recorded_names = {item.get("name") for item in command_defs}
        command_defs.extend(
            item for item in metadata.get("command_defs", [])
            if isinstance(item, dict) and item.get("name") not in recorded_names
        )
        cmd_def = None
        for cd in command_defs:
            if cd.get("name") == command:
                cmd_def = cd
                break

        if cmd_def is None:
            available = [cd.get("name", "") for cd in command_defs]
            return error_response(
                "COMMAND_NOT_FOUND",
                f"adapter '{domain}' 中未找到命令 '{command}'",
                f"可用命令: {', '.join(available)}" if available else "该 adapter 无可用命令",
            )

        actions_data = cmd_def.get("actions", [])
        if not actions_data:
            return error_response(
                EXECUTION_FAILED,
                f"命令 '{command}' 没有录制的操作步骤",
            )

        from cliany_site.action_runtime import substitute_parameters

        result_limit: int | None = None
        if generated_command:
            from cliany_site.codegen.naming import argument_parameter_names
            from cliany_site.codegen.params import (
                ParameterBindingError,
                auto_detect_params_from_actions,
                build_param_overrides,
            )
            from cliany_site.explorer.models import ActionStep
            from cliany_site.extract import LIST_EXTRACT_LIMIT

            try:
                recorded_actions = [ActionStep(**action) for action in actions_data]
            except (TypeError, ValueError) as exc:
                return error_response("E_VERIFY_STATIC", f"命令动作元数据无效: {exc}")
            indices = list(range(len(recorded_actions)))
            command_args = cmd_def.get("args") or auto_detect_params_from_actions(indices, recorded_actions)

            allowed_params = sorted({
                arg["name"] for arg in command_args
                if isinstance(arg, dict) and isinstance(arg.get("name"), str)
            })
            if cmd_def.get("result_limit") is True:
                allowed_params = sorted(set(allowed_params) | {"limit"})
                if params is not None and "limit" in params:
                    requested = params["limit"]
                    if type(requested) is not int or not 1 <= requested <= LIST_EXTRACT_LIMIT:
                        return error_response("E_INVALID_PARAM", f"limit 必须是 1 到 {LIST_EXTRACT_LIMIT} 的整数")
                    result_limit = requested
                    params = {name: value for name, value in params.items() if name != "limit"}
            unknown_params = sorted(str(name) for name in (params or {}) if name not in allowed_params)
            if unknown_params:
                return error_response(
                    "E_INVALID_PARAM",
                    f"不支持的命令参数: {', '.join(unknown_params)}",
                    f"可用参数: {', '.join(allowed_params)}" if allowed_params else "该命令不接受参数。",
                    details={"unknown_params": unknown_params, "allowed_params": allowed_params},
                )

            effective_params = {
                arg["name"]: arg["default"] for arg in command_args
                if isinstance(arg, dict) and arg.get("name") and arg.get("default") is not None
            }
            effective_params.update(params or {})
            for arg in command_args:
                if arg.get("required") and effective_params.get(arg.get("name")) is None:
                    return error_response("E_INVALID_PARAM", f"缺少必填参数: {arg.get('name')}")
            # Match the generated CLI's ordered raw-name/variable alias precedence.
            params = {}
            aliases = argument_parameter_names(command_args)
            for index, arg in enumerate(command_args):
                raw_name = str(arg.get("name") or "").strip()
                if raw_name and index < len(aliases) and arg.get("name") in effective_params:
                    value = effective_params[arg["name"]]
                    params[raw_name] = value
                    params[aliases[index]] = value

            original_indices = cmd_def.get("action_steps", indices)
            arguments = []
            try:
                if (not isinstance(original_indices, list) or len(original_indices) != len(recorded_actions)
                        or any(type(index) is not int for index in original_indices)
                        or len(set(original_indices)) != len(original_indices)):
                    raise ValueError("invalid original action index mapping")
                rebased = dict(zip(original_indices, indices, strict=True))
                for arg in command_args:
                    item = dict(arg)
                    if "action_index" in item:
                        value = item["action_index"]
                        item["action_index"] = rebased.get(value) if type(value) is int else None
                    if isinstance(item.get("action_indices"), list):
                        item["action_indices"] = [rebased.get(value) if type(value) is int else None
                                                  for value in item["action_indices"]]
                    arguments.append(item)
                overrides = build_param_overrides(arguments, indices, recorded_actions)
            except (TypeError, ValueError) as exc:
                return error_response(
                    "E_VERIFY_STATIC", "命令参数绑定无效，请重新 explore",
                    details={"reason": exc.reason if isinstance(exc, ParameterBindingError) else "invalid_ownership"},
                )
            actions_data = [
                {
                    **action,
                    "type": action.get("action_type"),
                    "ref": action.get("target_ref", ""),
                    "url": action.get("target_url", ""),
                    "fields": action.get("fields_map", {}),
                    "value": overrides.get(index, action.get("value", "")),
                }
                for index, action in enumerate(actions_data)
            ]
            source_url = metadata.get("source_url")
            if source_url:
                actions_data.insert(0, {"type": "navigate", "url": source_url})

        effective_actions = substitute_parameters(actions_data, params or {})
        if sandbox:
            from cliany_site.sandbox import SandboxPolicy, validate_action_steps

            violations = validate_action_steps(effective_actions, SandboxPolicy.from_domain(domain))
            if violations:
                first = violations[0]
                return error_response(
                    "E_SANDBOX_VIOLATION",
                    f"沙箱阻止执行: 第 {first['index']} 步 {first['action'] or 'unknown'}",
                    first.get("error") or "关闭 sandbox 或重新 explore 以调整动作路径",
                    details={"domain": domain, **first},
                )

        try:
            browser_session = await self._ensure_browser_session()
        except (CdpError, ConnectionError, TimeoutError):
            return _browser_unavailable_response()

        try:
            await load_session(domain, browser_session)
        except (OSError, RuntimeError, ValueError):
            logger.debug("加载 session 失败，继续执行: domain=%s", domain)

        try:
            extraction_results: list[dict[str, Any]] = []
            await execute_action_steps(
                browser_session,
                actions_data,
                continue_on_error=False,
                params=params,
                domain=domain,
                command_name=command,
                dry_run=dry_run,
                extraction_results=extraction_results,
            )
            from cliany_site.extract_quality import evaluate_extract_quality, project_result_rows

            extracts = [
                {
                    **evaluate_extract_quality(item["extract_mode"], item["data"], item.get("fields")).to_dict(),
                    "step_index": item["step_index"],
                    "extract_mode": item["extract_mode"],
                }
                for item in extraction_results if "data" in item
            ]
            quality_status = (
                "not_applicable" if not extracts else
                "partial" if any(
                    item["status"] == "partial"
                    or item.get("field_blank_rows")
                    or (item["status"] == "empty" and item["extract_mode"] not in {"list", "table"})
                    for item in extracts
                ) else
                "empty" if any(item["status"] == "empty" for item in extracts) else "ok"
            )
            quality = {"ok": quality_status in ("ok", "not_applicable"), "status": quality_status, "extracts": extracts}
            if result_limit is not None and len(extraction_results) == 1:
                result_item = extraction_results[0]
                rows = result_item.get("data")
                if result_item.get("extract_mode") == "list" and isinstance(rows, list):
                    result_item["data"] = project_result_rows(rows, result_limit, quality)
            requires_data = any(action.get("type") == "extract" for action in actions_data) or (
                command.lower().replace("_", "-").startswith(("list-", "search-", "read-", "extract-"))
            )
            if (
                not dry_run and requires_data and quality_status != "ok"
                and (quality_status != "empty" or cmd_def.get("expects_nonempty", True))
            ):
                return error_response(
                    "E_EMPTY_RESULT", "命令未返回符合要求的提取结果",
                    details={"quality": quality, "results": extraction_results},
                )
            return success_response(
                {
                    "domain": domain,
                    "command": command,
                    "actions_executed": len(actions_data),
                    "dry_run": dry_run,
                    "status": "completed",
                    "results": extraction_results,
                    "quality": quality,
                }
            )
        except NavigationTransportError as e:
            return _navigation_transport_response(e)
        except Exception as e:
            return error_response(
                EXECUTION_FAILED,
                f"执行失败: {e}",
                "请检查 Chrome 状态或重新 explore",
            )

    # ── login ────────────────────────────────────────────

    async def login(self, url: str) -> dict[str, Any]:
        """程序化登录 — 从当前浏览器捕获 Session。

        注意：此方法假设用户已在 Chrome 中完成登录操作。
        不同于 CLI 的 ``login`` 命令，SDK 版不会暂停等待用户输入。

        Args:
            url: 目标网站 URL

        Returns:
            标准信封格式，含 session_file 和 cookies_count
        """
        if not is_safe_http_url(url):
            return error_response(
                "INVALID_URL",
                "url 必须是不含空白、带 host 的 http 或 https URL",
            )

        from cliany_site.session import save_session

        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path

        try:
            browser_session = await self._ensure_browser_session()
        except (CdpError, ConnectionError, TimeoutError):
            return _browser_unavailable_response()

        try:
            try:
                await browser_session.navigate_to(url, new_tab=False)
            except (OSError, RuntimeError):
                logger.debug("导航到 %s 失败，尝试直接捕获当前页面 session", url)

            path, cookies_count = await save_session(domain, browser_session)

            if cookies_count == 0:
                return error_response(
                    "NO_COOKIES",
                    f"未从 {domain} 获取到任何 Cookie",
                    "请确认已在 Chrome 中完成登录",
                )

            return success_response(
                {
                    "domain": domain,
                    "session_file": path,
                    "cookies_count": cookies_count,
                }
            )
        except (OSError, RuntimeError, ValueError) as e:
            return error_response(EXECUTION_FAILED, f"Session 捕获失败: {e}")

    # ── doctor ───────────────────────────────────────────

    async def doctor(
        self,
        *,
        llm_live: bool = False,
        require_capability: str | None = None,
    ) -> dict[str, Any]:
        """检查运行环境，并复用 CLI 的结构化诊断契约。

        默认只检查本地配置。显式传入 ``llm_live=True`` 才会调用一次
        provider；``generate_adapters`` capability 同样要求 live preflight。

        Returns:
            兼容 SDK ``success/data/error`` 信封；失败时的 checks/summary
            同时保留在 ``data`` 和 ``error.details``。
        """
        from cliany_site.commands.doctor import (
            _CAPABILITY_CHOICES,
            _require_capability,
            _run_checks,
        )
        from cliany_site.envelope import ErrorCode

        if not isinstance(llm_live, bool):
            return error_response(
                ErrorCode.E_INVALID_PARAM,
                "llm_live 必须是布尔值。",
                "请传入 True 或 False。",
            )
        if require_capability is not None and (
            not isinstance(require_capability, str)
            or require_capability not in _CAPABILITY_CHOICES
        ):
            return error_response(
                ErrorCode.E_INVALID_PARAM,
                "require_capability 必须是已支持的 doctor capability。",
                "请选择 manage_adapters、run_browser_workflows 或 generate_adapters。",
            )
        if require_capability == "generate_adapters" and not llm_live:
            return error_response(
                ErrorCode.E_INVALID_PARAM,
                "require_capability=generate_adapters 需要 llm_live=True。",
                "请显式启用 live preflight 后重试。",
            )

        cdp = await self._ensure_cdp()
        result = await _run_checks(cdp, llm_live=llm_live, port=self._port)
        result = _require_capability(result, require_capability)
        if result.get("ok") is True:
            data = result.get("data")
            return success_response(data if isinstance(data, dict) else {})

        error = result.get("error")
        error_data: dict[str, Any] = dict(error) if isinstance(error, dict) else {}
        details = error_data.get("details")
        diagnostics = details if isinstance(details, dict) else {}
        response = error_response(
            str(error_data.get("code") or ErrorCode.E_UNKNOWN),
            str(error_data.get("message") or "doctor 诊断失败。"),
            str(error_data["hint"]) if isinstance(error_data.get("hint"), str) else None,
            details=diagnostics,
        )
        response["data"] = diagnostics
        return response

    # ── list_adapters ────────────────────────────────────

    async def list_adapters(self, detail: bool = False) -> dict[str, Any]:
        """列出所有已安装的 adapter。

        Args:
            detail: 是否包含详细元数据

        Returns:
            标准信封格式，data 中包含 adapters 列表
        """
        if not isinstance(detail, bool):
            return error_response(
                "E_INVALID_PARAM",
                "detail 必须是布尔值。",
                "请传入 True 或 False。",
            )

        from cliany_site.loader import discover_adapters

        adapters = discover_adapters()

        if detail:
            return success_response({"adapters": adapters})

        return success_response(
            {
                "adapters": [a["domain"] for a in adapters],
                "count": len(adapters),
            }
        )

    # ── verify ───────────────────────────────────────────

    async def verify(self, domain: str) -> dict[str, Any]:
        """严格静态验证一个已安装 adapter，不连接浏览器。"""
        from cliany_site.marketplace import validate_adapter_domain

        try:
            validate_adapter_domain(domain)
        except (TypeError, ValueError):
            return error_response(
                "E_INVALID_PARAM",
                "domain 必须是单个安全 adapter 目录名。",
                "请传入已安装 adapter 的域名，例如 github.com。",
            )

        from cliany_site.commands.verify import _load_schema, _verify_single

        cfg = get_config()
        if not (cfg.adapters_dir / domain).exists():
            return error_response(
                "ADAPTER_NOT_FOUND",
                f"adapter '{domain}' 不存在",
                "请先运行 explore 生成 adapter，或安装已发布的 adapter 包。",
                details={"domain": domain},
            )

        result = _verify_single(domain, _load_schema())
        if result.get("verdict") != "ok":
            return error_response(
                "E_VERIFY_STATIC",
                "严格 adapter 验证未通过。",
                f"修复问题后重新运行 cliany-site verify {domain} --strict --json。",
                details={
                    "domain": domain,
                    "results": [result],
                    "failed_domains": [domain],
                },
            )

        return success_response({"domain": domain, "results": [result]})

    # ── save_session ─────────────────────────────────────

    async def save_session(self, domain: str) -> dict[str, Any]:
        """保存当前浏览器的 Session 数据。

        Args:
            domain: 网站域名

        Returns:
            标准信封格式
        """
        if not is_safe_session_domain(domain):
            return error_response(
                "E_INVALID_PARAM",
                "domain 必须是不含凭据、路径或空白的主机名，可带端口。",
                "请传入例如 example.com、localhost:9222 或 [::1]:9222。",
            )

        from cliany_site.session import save_session as _save

        try:
            browser_session = await self._ensure_browser_session()
        except (CdpError, ConnectionError, TimeoutError):
            return _browser_unavailable_response()
        try:
            path, count = await _save(domain, browser_session)
            return success_response(
                {
                    "domain": domain,
                    "session_file": path,
                    "cookies_count": count,
                }
            )
        except (OSError, RuntimeError, ValueError) as e:
            return error_response(EXECUTION_FAILED, f"Session 保存失败: {e}")

    # ── navigate ─────────────────────────────────────────

    async def navigate(self, url: str) -> dict[str, Any]:
        """在浏览器中导航到指定 URL。

        Args:
            url: 目标 URL

        Returns:
            标准信封格式
        """
        if not is_safe_http_url(url):
            return error_response(
                "INVALID_URL",
                "url 必须是不含空白、带 host 的 http 或 https URL",
            )

        try:
            browser_session = await self._ensure_browser_session()
        except (CdpError, ConnectionError, TimeoutError):
            return _browser_unavailable_response()
        try:
            with classify_navigation_transport():
                await browser_session.navigate_to(url, new_tab=False)
            return success_response({"url": url, "status": "navigated"})
        except NavigationTransportError as e:
            return _navigation_transport_response(e)
        except (OSError, RuntimeError, TimeoutError) as e:
            if isinstance(e, TimeoutError) or (
                isinstance(e, RuntimeError) and str(e).startswith("Page.navigate() timed out after ")
            ):
                return error_response(
                    "E_PAGE_NOT_READY",
                    "页面导航超时",
                    "请确认目标站点在当前网络可访问后重试；若站点返回验证页，不要绕过其限制。",
                    details={"url": url, "reason": "navigation_timeout"},
                )
            return error_response(EXECUTION_FAILED, f"导航失败: {e}")

    # ── get_page_info ────────────────────────────────────

    async def get_page_info(self) -> dict[str, Any]:
        """获取当前页面信息（URL、标题、AXTree 元素数量）。

        Returns:
            标准信封格式
        """
        from cliany_site.browser.axtree import capture_axtree

        try:
            browser_session = await self._ensure_browser_session()
        except (CdpError, ConnectionError, TimeoutError):
            return _browser_unavailable_response()
        try:
            tree = await capture_axtree(browser_session)
            selector_map = tree.get("selector_map", {})
            return success_response(
                {
                    "url": tree.get("url", ""),
                    "title": tree.get("title", ""),
                    "elements_count": len(selector_map),
                }
            )
        except (OSError, RuntimeError) as e:
            return error_response(EXECUTION_FAILED, f"获取页面信息失败: {e}")


# ---------------------------------------------------------------------------
# 同步便捷函数
# ---------------------------------------------------------------------------


def _run_async(coro: Coroutine[Any, Any, _T]) -> _T:
    """在新事件循环中运行协程。如果已有事件循环，使用 nest_asyncio 或创建新线程。"""
    try:
        loop = asyncio.get_running_loop()
    except RuntimeError:
        loop = None

    if loop is None:
        return asyncio.run(coro)

    import concurrent.futures

    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(asyncio.run, coro)
        result: _T = future.result()
        return result


def explore(
    url: str,
    workflow_description: str,
    *,
    force: bool = False,
    cdp_url: str | None = None,
    headless: bool | None = None,
) -> dict[str, Any]:
    """同步版: 探索网站工作流并生成 adapter。

    Args:
        url: 目标网站 URL
        workflow_description: 工作流描述
        force: 是否强制覆盖已有 adapter
        cdp_url: 自定义 CDP 连接地址
        headless: 是否 Headless 模式

    Returns:
        标准信封格式

    示例::

        from cliany_site.sdk import explore
        result = explore("https://github.com", "搜索仓库并查看 README")
        if result["success"]:
            print(result["data"]["commands"])
    """

    async def _inner() -> dict[str, Any]:
        async with ClanySite(cdp_url=cdp_url, headless=headless) as cs:
            return await cs.explore(url, workflow_description, force=force)

    return _run_async(_inner())


def execute(
    domain: str,
    command: str,
    *,
    params: dict[str, Any] | None = None,
    dry_run: bool = False,
    sandbox: bool = False,
    cdp_url: str | None = None,
    headless: bool | None = None,
) -> dict[str, Any]:
    """同步版: 执行指定 adapter 命令。

    Args:
        domain: 网站域名
        command: 命令名称
        params: 命令参数
        dry_run: 是否仅验证
        sandbox: 是否在连接浏览器前限制跨域导航和危险操作
        cdp_url: 自定义 CDP 连接地址
        headless: 是否 Headless 模式

    Returns:
        标准信封格式

    示例::

        from cliany_site.sdk import execute
        result = execute("github.com", "search", params={"query": "cliany"})
    """

    async def _inner() -> dict[str, Any]:
        async with ClanySite(cdp_url=cdp_url, headless=headless) as cs:
            return await cs.execute(
                domain,
                command,
                params=params,
                dry_run=dry_run,
                sandbox=sandbox,
            )

    return _run_async(_inner())


def login(
    url: str,
    *,
    cdp_url: str | None = None,
    headless: bool | None = None,
) -> dict[str, Any]:
    """同步版: 从浏览器捕获 Session。

    Args:
        url: 目标网站 URL
        cdp_url: 自定义 CDP 连接地址
        headless: 是否 Headless 模式

    Returns:
        标准信封格式
    """

    async def _inner() -> dict[str, Any]:
        async with ClanySite(cdp_url=cdp_url, headless=headless) as cs:
            return await cs.login(url)

    return _run_async(_inner())


def save_session(
    domain: str,
    *,
    cdp_url: str | None = None,
    headless: bool | None = None,
) -> dict[str, Any]:
    """同步版: 保存当前浏览器的 Session 数据。"""

    async def _inner() -> dict[str, Any]:
        async with ClanySite(cdp_url=cdp_url, headless=headless) as cs:
            return await cs.save_session(domain)

    return _run_async(_inner())


def doctor(
    *,
    cdp_url: str | None = None,
    headless: bool | None = None,
    llm_live: bool = False,
    require_capability: str | None = None,
) -> dict[str, Any]:
    """同步版: 检查运行环境。

    默认不调用 LLM provider；传入 ``llm_live=True`` 才会执行 live
    preflight。``generate_adapters`` capability 需要该 preflight。

    Returns:
        标准信封格式
    """

    async def _inner() -> dict[str, Any]:
        async with ClanySite(cdp_url=cdp_url, headless=headless) as cs:
            return await cs.doctor(
                llm_live=llm_live,
                require_capability=require_capability,
            )

    return _run_async(_inner())


def list_adapters(detail: bool = False) -> dict[str, Any]:
    """同步版: 列出所有已安装的 adapter。

    Args:
        detail: 是否返回详细元数据

    Returns:
        标准信封格式
    """

    async def _inner() -> dict[str, Any]:
        async with ClanySite() as cs:
            return await cs.list_adapters(detail=detail)

    return _run_async(_inner())


def verify(domain: str) -> dict[str, Any]:
    """同步版: 严格静态验证一个已安装 adapter，不连接浏览器。"""

    async def _inner() -> dict[str, Any]:
        async with ClanySite() as cs:
            return await cs.verify(domain)

    return _run_async(_inner())
