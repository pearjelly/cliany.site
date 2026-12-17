"""用独立进程区分全新 Chrome 冷启动和已有 CDP 端口复用。"""

import asyncio
import multiprocessing
import os
import shutil
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pytest

from cliany_site.browser import launcher
from cliany_site.browser.cdp import CDPConnection

playwright = pytest.importorskip("playwright.sync_api")


def _cold_start(port: int, binary: str) -> int:
    # 每个试次独占一个进程。若 PID 对应的目录已存在，拒绝复用或删除它。
    profile = Path(f"/tmp/cliany-site-chrome-{os.getpid()}")
    launcher.find_chrome_binary = lambda: Path(binary)
    assert not launcher._tcp_port_open(port)
    profile.mkdir(mode=0o700)
    process = None
    try:
        started = time.monotonic()
        _, process = launcher.ensure_chrome(port, headless=True)
        elapsed_ms = round((time.monotonic() - started) * 1000)
        assert process is not None
        peer = CDPConnection(cdp_url=f"http://127.0.0.1:{port}", headless=True)
        try:
            assert asyncio.run(peer.check_available())
            assert not peer._chrome_auto_launched
        finally:
            asyncio.run(peer.disconnect())
        assert process.poll() is None
        assert launcher.detect_running_chrome(port)
    finally:
        if process is not None:
            launcher._stop_owned_chrome(process)
        if process is None or process.poll() is not None:
            shutil.rmtree(profile)
    assert process.poll() is not None
    assert not launcher._tcp_port_open(port)
    return elapsed_ms


@pytest.mark.embodied
@pytest.mark.parametrize("trial", range(1, 4))
def test_cold_start_and_borrowed_port(trial, unused_tcp_port, tmp_home, clean_env, monkeypatch):
    import pwd

    # macOS Chrome 需要真实系统 HOME，产品状态仍使用隔离目录。
    monkeypatch.setenv("HOME", pwd.getpwuid(os.getuid()).pw_dir)
    monkeypatch.setenv("CLIANY_RUNTIME_HOME", str(tmp_home / ".cliany-site"))
    monkeypatch.setenv("CLIANY_QA_OFFLINE", "1")
    binary = launcher.find_chrome_binary()
    if binary is None:
        with playwright.sync_playwright() as api:
            binary = Path(api.chromium.executable_path)
    with ProcessPoolExecutor(max_workers=1, mp_context=multiprocessing.get_context("spawn")) as pool:
        elapsed_ms = pool.submit(_cold_start, unused_tcp_port, str(binary)).result()
    print(f"Chrome cold start {trial}: {elapsed_ms} ms")
