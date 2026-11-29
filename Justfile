set shell := ["bash", "-cu"]

# Pinned clauz3 release (from PyPI). Override with CLAUZ3=clauz3 to use your own.
clauz3 := env_var_or_default("CLAUZ3", "uvx clauz3@0.3.0")

trusted-roots := "--trusted-root .clauz3/cz3tools/filesystem/trusted --trusted-root .clauz3/cz3tools/web_fetch/trusted --trusted-root .clauz3/cz3tools/web_search/trusted --trusted-root .clauz3/cz3tools/env/trusted"

# Default: bootstrap, then explain.
default: bootstrap

# Install all bundled stdlib tools and create the scratch dir.
bootstrap: install scratch info

install:
    {{clauz3}} install stdlib:filesystem --skills --force
    {{clauz3}} install stdlib:web_fetch  --skills --force
    {{clauz3}} install stdlib:web_search --skills --force
    {{clauz3}} install stdlib:env        --skills --force

scratch:
    mkdir -p scratch
    # scratch/notes.md ships with the repo so grep and read-side plans
    # have something to chew on out of the box.

info:
    @echo "Installed: filesystem, web_fetch, web_search, env"
    @echo "Sandbox:   ./scratch/"
    @echo "Plans:"
    @ls plans/*.py 2>/dev/null | sed 's/^/  /' || echo "  (none yet)"
    @echo ""
    @echo "Run a plan:    just run plans/01_hello.py"
    @echo "Prove only:    just prove plans/01_hello.py"

# Prove every example plan (the repo's check).
check:
    {{clauz3}} prove {{trusted-roots}} plans/*.py

# Prove a plan against every installed trusted root.
prove plan:
    {{clauz3}} prove {{trusted-roots}} {{plan}}

# Prove + execute a plan once an approval service approves it.
run plan:
    {{clauz3}} run {{trusted-roots}} {{plan}}

# Re-install everything (pulls in the pinned clauz3's stdlib).
reinstall: clean install

clean:
    rm -rf .clauz3/cz3tools/ .clauz3/skills/
