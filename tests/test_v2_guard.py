"""
Unit tests for OpenCode V2 guard adapter.

Tests the guard check functions for V2 support.
"""

from __future__ import annotations

import sys
import os

# Add the skill to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'skills'))

from v2_guard.adapter import (
    get_installed_bundle_identity,
    get_inherited_instructions,
    check_deny_env_files,
    check_deny_reviewer_edits,
    check_deny_shell_access,
    check_deny_network_calls,
    check_deny_mcp_resource_reads,
    check_deny_skills_tool_calls,
    check_deny_child_delegation,
    run_all_guard_checks,
)


def test_env_example_allowed():
    """ .env.example should be allowed (not denied). """
    assert check_deny_env_files(".env.example") is False


def test_env_denied():
    """ .env should be denied. """
    assert check_deny_env_files(".env") is True


def test_env_local_denied():
    """ .env.local should be denied. """
    assert check_deny_env_files(".env.local") is True


def test_env_star_denied():
    """ .env.*.local should be denied. """
    assert check_deny_env_files(".env.*.local") is True


def test_other_files_allowed():
    """ Other files should be allowed. """
    assert check_deny_env_files("README.md") is False
    assert check_deny_env_files("config.yaml") is False


def test_write_denied():
    """ write operation should be denied. """
    assert check_deny_reviewer_edits("write") is True


def test_edit_denied():
    """ edit operation should be denied. """
    assert check_deny_reviewer_edits("edit") is True


def test_read_allowed():
    """ read operation should be allowed. """
    assert check_deny_reviewer_edits("read") is False


def test_list_allowed():
    """ list operation should be allowed. """
    assert check_deny_reviewer_edits("list") is False


def test_all_guard_checks_return_dict():
    """ run_all_guard_checks should return a dict. """
    results = run_all_guard_checks()
    assert isinstance(results, dict)


def test_shell_denied():
    """ Shell access should be denied. """
    assert check_deny_shell_access() is True


def test_network_denied():
    """ Network calls should be denied. """
    assert check_deny_network_calls() is True


def test_mcp_denied():
    """ MCP resource reads should be denied. """
    assert check_deny_mcp_resource_reads() is True


def test_skills_denied():
    """ Skills tool calls should be denied. """
    assert check_deny_skills_tool_calls() is True


def test_child_delegation_denied():
    """ Child delegation should be denied. """
    assert check_deny_child_delegation() is True


def test_run_all_contains_denied_checks():
    """ run_all_guard_checks should have all expected denied keys. """
    results = run_all_guard_checks()
    expected_keys = {
        "deny_env_files",
        "deny_reviewer_edits",
        "deny_shell_access",
        "deny_network_calls",
        "deny_mcp_resource_reads",
        "deny_skills_tool_calls",
        "deny_child_delegation",
    }
    assert set(results.keys()) == expected_keys


def test_get_installed_bundle_identity():
    """ get_installed_bundle_identity returns correct identity dict. """
    identity = get_installed_bundle_identity()
    assert isinstance(identity, dict)
    assert identity["v2_release"] == "2.4.4"
    assert identity["v1_cli"] == "1.18.29"
    assert identity["package_version"] == "v2-guard-1.0.0"


def test_get_inherited_instructions():
    """ get_inherited_instructions returns inherited info dict. """
    instructions = get_inherited_instructions()
    assert isinstance(instructions, dict)
    assert "inherited_instructions" in instructions
    assert "shared_filesystem_limits" in instructions
