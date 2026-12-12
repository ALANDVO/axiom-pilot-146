"""
OpenCode V2 guard - pinned release version.

Per design #585: approved design proposes 2.4.4, conditional on successful
macOS live run, with 2.4.3 as fallback.
"""
V2_RELEASE = "2.4.4"
V2_FALLBACK = "2.4.3"

# Pin: use 2.4.4 as the selected V2 release
V2_PINNED = V2_RELEASE

# Fallback if 2.4.4 live run fails
V2_FALLBACK_PIN = V2_FALLBACK

VERSION_INFO = (2, 4, 4)
VERSION = f"{V2_RELEASE}-axiom-pilot-146"

# Do not combine V1 and V2 interfaces - V1 CLI 1.18.29 is separate
V1_CLI_VERSION = "1.18.29"
V1_CLI_PINNED = V1_CLI_VERSION

# Explicit statement: this module provides V2 guard support only
V2_GUARD_ONLY = True
