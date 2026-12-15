#!/usr/bin/env python3
"""推送前隐私扫描：命中密钥/邮箱/cookie 值就退出 1，阻止上传到公开仓库。

用法：python3 scripts/check-secrets.py [目录]（默认仓库根目录）
只报告文件名和命中类型，绝不打印命中的值本身。
"""
import re
import sys
from pathlib import Path

PATTERNS = [
    ("openrouter-key", re.compile(r"sk-or-v1-[0-9a-f]{32,}")),
    ("generic-sk-key", re.compile(r"\bsk-[A-Za-z0-9_-]{32,}\b")),
    ("github-token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|github_pat_[A-Za-z0-9_]{30,}")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private-key-block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("bearer-token", re.compile(r"Bearer\s+[A-Za-z0-9._-]{30,}")),
    ("assigned-secret", re.compile(r"(?i)(api[_-]?key|secret|password|passwd)\s*[:=]\s*['\"][^'\"]{16,}['\"]")),
    ("email", re.compile(r"[A-Za-z0-9._%+-]+@(gmail|outlook|hotmail|qq|163|126)\.(com|cn)\b")),
    ("cookie-value", re.compile(r"(?i)(sessionid|sid_guard|passport_csrf_token)\s*=\s*[A-Za-z0-9%._-]{16,}")),
]
SKIP_DIRS = {".git", "__pycache__", "secrets"}
SELF = Path(__file__).resolve()


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    hits = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.resolve() == SELF:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for name, pat in PATTERNS:
            if pat.search(text):
                hits.append(f"{path.relative_to(root)}: {name}")
    if hits:
        print("发现疑似隐私信息，停止推送：")
        for h in hits:
            print(" -", h)
        return 1
    print("扫描干净：未发现密钥/邮箱/cookie 值，可以推送。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
