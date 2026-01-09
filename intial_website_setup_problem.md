# Initial Website Setup Learnings

## The `certifi` Dependency Issue
During the setup of the FastAPI server, we encountered a `ModuleNotFoundError: No module named 'certifi'`, despite the package appearing to be installed.

### Symptoms
- `uvicorn` failed to start with a traceback pointing to `import certifi` in `httpcore/_ssl.py`.
- `uv pip install certifi` claimed the package was already installed.
- `uv run` commands failed with the same error.

### Root Cause
The virtual environment (`.venv`) likely entered an inconsistent state, possibly due to:
1.  Corruption in the `site-packages` directory.
2.  Conflicts between system-level packages and the virtual environment (though `uv` usually handles this well).
3.  A specific issue with the `certifi` metadata not matching the actual file structure.

### Solution
The effective solution was a "nuke and pave" approach:
1.  **Delete the virtual environment**: `rm -rf .venv`
2.  **Recreate it**: `uv venv`
3.  **Reinstall dependencies**: `uv pip install ...` (or using `pip` inside the activated venv).

### Key Takeaways
- **Virtual Environment Integrity**: When Python packages behave inexplicably (installed but not found), the virtual environment is often the culprit. Recreating it is usually faster than debugging the corruption.
- **Dependency Management**: Explicitly reinstalling dependencies (`--force-reinstall`) can sometimes fix metadata issues, but a fresh environment is more reliable.
- **Tooling**: `uv` is fast and powerful, but like all package managers, it relies on the underlying filesystem state being valid.
