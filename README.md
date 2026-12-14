# ELM369 Termux FileForge v0.1.0

**File Generator · Project Builder · ZIP Builder · Integrity Verification**

Additive development only. Existing ELM369 baselines remain untouched.

Anchor: `Kokomo_46902_JMR0824197846902`  
Compatible with: Termux · Python 3 · Android storage · standard library only (no external deps).

---

## Features

| Component              | Description                                              |
|------------------------|----------------------------------------------------------|
| **File Generator**     | Create Python, JSON, TXT, Markdown, shell, config files  |
| **Project Builder**    | Generate complete directory structures from manifests    |
| **ZIP Builder**        | Package projects into distributable archives             |
| **Integrity**          | SHA-256 generation & verification                        |
| **Template Library**   | Reusable templates under `templates/`                    |
| **Build Manager**      | Track versions, artifacts, and build results             |
| **Safety Controls**    | Refuse overwrites and protected baseline paths by default|

---

## Quick Start (Termux / any Python 3)

```bash
# From the package root
python3 fileforge.py status

# Create a file
python3 fileforge.py create hello.py -c 'print("ELM369")'

# Create with template
python3 fileforge.py create app.py --template python_script \
  --var title="My App" --var message="Hello from FileForge"

# Build a project from manifest
python3 fileforge.py project my_manifest.json

# Package a directory
python3 fileforge.py zip my_project --name my_project_v0.1.0.zip

# Verify integrity
python3 fileforge.py verify hello.py <sha256-hex>

# List recorded builds
python3 fileforge.py list-builds
```

### Optional: make it importable / installable

```bash
# Temporary (current session)
export PYTHONPATH="$PWD:$PYTHONPATH"

# Or add a simple launcher in ~/bin (Termux)
mkdir -p ~/bin
cat > ~/bin/fileforge << 'EOF'
#!/data/data/com.termux/files/usr/bin/bash
exec python3 /path/to/ELM369_Termux_FileForge_v0.1.0/fileforge.py "$@"
EOF
chmod +x ~/bin/fileforge
```

---

## Manifest Format (Project Builder)

```json
{
  "name": "my_elm_project",
  "dirs": ["src", "tests", "docs"],
  "files": [
    {
      "path": "src/main.py",
      "content": "def main():\n    print('ready')\n"
    },
    {
      "path": "README.md",
      "template": "readme_basic",
      "variables": {
        "project_name": "My ELM Project",
        "description": "Built with FileForge",
        "main_script": "src/main.py"
      }
    }
  ]
}
```

Save as `manifest.json` and run:

```bash
python3 fileforge.py project manifest.json
```

---

## Safety Rules

- **Additive by default**: existing files are never overwritten unless `--overwrite` is explicitly passed.
- Protected names (`.git`, `LICENSE`, `vault`, `sealed`, `ELM369_BASELINE`, etc.) cannot be written into.
- Paths are confined to the chosen workspace.
- Every generated Python / shell file receives a provenance header (tool, version, anchor, UTC).

---

## Running the Test Suite

```bash
cd ELM369_Termux_FileForge_v0.1.0
python3 tests/test_fileforge.py
```

All tests use a temporary directory and clean up after themselves.

---

## Layout

```
ELM369_Termux_FileForge_v0.1.0/
├── fileforge.py              # Launcher
├── fileforge/
│   ├── __init__.py
│   ├── core.py               # Engine
│   └── cli.py                # CLI
├── templates/
│   ├── readme_basic.tpl
│   └── python_script.tpl
├── tests/
│   └── test_fileforge.py
├── docs/
└── README.md
```

---

## Version

- **v0.1.0** — Initial release. File generation, project scaffolds, ZIP + SHA-256, templates, build log, safety controls.

Future additive updates only. No baseline mutation.

---

*Project ELM369 · Digital Sovereignty Engine*
