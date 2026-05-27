set shell := ["bash", "-cu"]

clauz3 := env_var_or_default("CLAUZ3", "clauz3")

trusted-roots := "--trusted-root tools/filesystem/trusted --trusted-root tools/grep/trusted --trusted-root tools/editor/trusted --trusted-root tools/web_fetch/trusted --trusted-root tools/web_search/trusted --trusted-root tools/env/trusted"

# Default: bootstrap, then explain.
default: bootstrap

# Install all bundled stdlib tools and create the scratch dir.
bootstrap: install scratch info

install:
    {{clauz3}} install stdlib:filesystem --skills --force
    {{clauz3}} install stdlib:grep       --skills --force
    {{clauz3}} install stdlib:editor     --skills --force
    {{clauz3}} install stdlib:web_fetch  --skills --force
    {{clauz3}} install stdlib:web_search --skills --force
    {{clauz3}} install stdlib:env        --skills --force

scratch:
    mkdir -p scratch
    # scratch/notes.md ships with the repo so grep and read-side plans
    # have something to chew on out of the box.

info:
    @echo "Installed: filesystem, grep, editor, web_fetch, web_search, env"
    @echo "Sandbox:   ./scratch/"
    @echo "Plans:"
    @ls plans/*.py 2>/dev/null | sed 's/^/  /' || echo "  (none yet)"
    @echo ""
    @echo "Run a plan:    just run plans/01_hello.py"
    @echo "Prove only:    just prove plans/01_hello.py"

# Prove a plan against every installed trusted root.
prove plan:
    {{clauz3}} prove {{trusted-roots}} {{plan}}

# Prove + execute a plan (after approval).
run plan:
    {{clauz3}} run {{trusted-roots}} {{plan}}

# Re-install everything (pulls in any clauz3 upgrade).
reinstall: clean install

clean:
    rm -rf tools/ agents/
