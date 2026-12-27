"""
OpenCode V2 Guard Skill.

Provides V2 guard checks for the axiom-pilot-146 plugin.

Version: {V2_RELEASE} (pinned per design #585)
"""

from __future__ import annotations

from .adapter import (
    check_deny_env_files,
    check_deny_reviewer_edits,
    check_deny_shell_access,
    check_deny_network_calls,
    check_deny_mcp_resource_reads,
    check_deny_skills_tool_calls,
    check_deny_child_delegation,
    run_all_guard_checks,
    print_guard_results,
)

__version__ = "v2-guard-1.0.0"
__v2_release__ = "2.4.4"
__v1_cli__ = "1.18.29"

# V2 guard is separate from V1 CLI 1.18.29
# Do not combine V1 and V2 interfaces

# Exported for convenience
from .adapter import (
    get_installed_bundle_identity,
    get_inherited_instructions,
)
