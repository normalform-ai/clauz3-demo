# ruff: noqa: F821
"""05_env_inspect — read a small allowlist of env vars.

Demonstrates the env stdlib tool's name allowlist (cannot read anything
outside the explicit set) plus a blanket veto on any AWS_* / SECRET_*
prefix as defence-in-depth.
"""

from cz3tools.env.trusted import contracts as envc
from cz3tools.env.trusted.effects import read_env

import clauz3


@clauz3.guarantee(envc.only_vars(["USER", "HOME", "SHELL"]))
@clauz3.guarantee(envc.never_var_prefix("AWS_"))
@clauz3.guarantee(envc.never_var_prefix("SECRET_"))
@clauz3.guarantee(envc.env_reads_at_most(3))
def main() -> None:
    read_env("USER")
    read_env("HOME")
    read_env("SHELL")
