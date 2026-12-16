# axiom-pilot-146 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Open-source plugin for designing and reviewing software with agents.

## Overview

This plugin provides OpenCode V2 guard adapter support for agent design and review workflows.

## Features (Phase 1)

- **V2 Guard Adapter**: OpenCode V2 guard checks separated from V1 CLI 1.18.29
- **Pinned V2 Release**: 2.4.4 per design #585, with 2.4.3 fallback
- **Guard Checks**:
  - Deny reviewer edits (write, edit, modify, create, delete)
  - Deny shell access
  - Deny network calls
  - Deny MCP resource reads
  - Deny skills tool calls
  - Deny child delegation
  - Deny .env and .env.* while allowing .env.example
- **Unit Tests**: 16 tests in `tests/test_v2_guard.py`, all passing

## Installation

```bash
# Install the package
pip install -e .

# Verify V2 guard
python3 -c "from axiom_pilot.skills.v2_guard import adapter; print('V2 guard loaded')"
```

## Version

- V2 Guard: 2.4.4 (pinned per design #585)
- V1 CLI: 1.18.29 (separate, do not combine)

## Contact

- **Website**: https://alanvo.net
- **X**: https://x.com/alanvoasi

## License

Apache-2.0

Maintainer: Alan Vo <alanvo@gmail.com>
