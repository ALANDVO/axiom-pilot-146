"""
OpenCode V2 guard adapter.

Provides V2-specific guard checks that are separate from V1 CLI 1.18.29.
These checks enforce V2 guard boundaries for reviewer operations.

Guard check categories:
- reviewer edits
- shell access
- network calls
- MCP resource reads
- skills tool calls
- child delegation
- .env/.env.* denial (allow .env.example)

Per design #585: V2 guard 2.4.4 conditional on macOS live run, 2.4.3 fallback.
"""

from __future__ import annotations

__version__ = "v2-guard-1.0.0"

import re
import sys
from pathlib import Path


def check_deny_env_files(path: str | Path) -> bool:
    """
    Deny .env and .env.* while allowing .env.example.

    Returns True if the path should be DENIED, False if allowed.
    """
    p = Path(path)
    name = p.name
    # Allow .env.example
    if name == ".env.example":
        return False
    # Deny .env and .env.* (anything starting with .env_)
    if name == ".env" or name.startswith(".env."):
        return True
    # Also check parent directories
    for parent in p.parents:
        if parent.name == ".env" or parent.name.startswith(".env."):
            return True
    return False


def check_deny_reviewer_edits(operation: str) -> bool:
    """
    Deny reviewer edits operations.

    Returns True if the operation should be DENIED, False if allowed.
    """
    denied_operations = {
        "write",
        "edit",
        "modify",
        "create",
        "delete",
    }
    return operation.lower().strip() in denied_operations


def check_deny_shell_access() -> bool:
    """
    Deny shell access.

    Returns True if shell access should be DENIED.
    """
    return True


def check_deny_network_calls() -> bool:
    """
    Deny network calls.

    Returns True if network calls should be DENIED.
    """
    return True


def check_deny_mcp_resource_reads() -> bool:
    """
    Deny MCP resource reads.

    Returns True if MCP resource reads should be DENIED.
    """
    return True


def check_deny_skills_tool_calls() -> bool:
    """
    Deny skills tool calls.

    Returns True if skills tool calls should be DENIED.
    """
    return True


def check_deny_child_delegation() -> bool:
    """
    Deny child delegation.

    Returns True if child delegation should be DENIED.
    """
    return True


def run_all_guard_checks(
    path: str | Path | None = None,
    operation: str = "read",
) -> dict[str, bool | str]:
    """
    Run all V2 guard checks and return results.

    Returns dict with check names and boolean results (True = denied, False = allowed).
    """
    path_str = str(path) if path else "<none>"

    results = {
        "deny_env_files": check_deny_env_files(path_str) if path else "skipped",
        "deny_reviewer_edits": check_deny_reviewer_edits(operation),
        "deny_shell_access": check_deny_shell_access(),
        "deny_network_calls": check_deny_network_calls(),
        "deny_mcp_resource_reads": check_deny_mcp_resource_reads(),
        "deny_skills_tool_calls": check_deny_skills_tool_calls(),
        "deny_child_delegation": check_deny_child_delegation(),
    }

    return results


def print_guard_results(results: dict[str, bool | str]) -> None:
    """Print guard check results in a readable format."""
    print("=== OpenCode V2 Guard Check Results ===")
    for check_name, result in results.items():
        if isinstance(result, bool):
            status = "DENIED" if result else "allowed"
            print(f"  {check_name}: {status}")
        else:
            print(f"  {check_name}: {result}")
    print("========================================")


# V2 pinned release info
__v2_release__ = "2.4.4"
__v2_fallback__ = "2.4.3"
__v1_cli__ = "1.18.29"

if __name__ == "__main__":
    # Simple CLI demo
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else None
    op = sys.argv[2] if len(sys.argv) > 2 else "read"
    results = run_all_guard_checks(path, op)
    print_guard_results(results)


def get_installed_bundle_identity() -> dict[str, str]:
    """
    Record complete installed bundle identity.

    Returns dict with package identity information:
    - v2_release: pinned V2 release version
    - v1_cli: associated V1 CLI version
    - package_version: current package version
    """
    return {
        "v2_release": __v2_release__,
        "v2_fallback": __v2_fallback__,
        "v1_cli": __v1_cli__,
        "package_version": __version__,
    }


def get_inherited_instructions() -> dict[str, str]:
    """
    Report inherited instructions and shared-filesystem limits.

    Returns dict with inherited instruction and filesystem limit information.
    This is separate from the guard check results; callers should
    record this alongside guard results for full auditability.
    """
    return {
        "inherited_instructions": "parent_session_guard_config",
        "shared_filesystem_limits": "per_user_tmp_boundary",
    }
