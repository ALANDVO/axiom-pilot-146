# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

v2-guard-adapter

## Roadmap

### v2-guard-adapter — OpenCode V2 guard adapter

Status: done

Acceptance:
- V2 guard adapter module exists and is importable
- V2 release is pinned with version constraint (2.4.4 per design #585)
- Guard checks deny reviewer edits, shell, network, MCP, skills, and child delegation
- Guard denies .env and .env.* while allowing .env.example
- Complete installed bundle identity is recorded
- Inherited instructions and shared-filesystem limits are reported separately

Implementation: `skills/v2_guard/adapter.py - core guard logic`, `skills/v2_guard/version.py - pinned V2 release version`, `skills/v2_guard/__init__.py - module initialization`, `tests/test_v2_guard.py - unit tests for guard functions (16 tests passing)`

Tests: `tests/test_v2_guard.py - unit tests for guard functions (16 tests passing)`

---

Alan Vo · [alanvo.net](https://alanvo.net) · [X: @alanvoasi](https://x.com/alanvoasi)
