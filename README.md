# python_package_template

A clean, modern Python package template using the PEP 517/518 build standard and the recommended `src/` layout. This
template gives you a minimal yet complete starting point for building, testing, documenting, and publishing Python
packages.

## Overview

This repository includes:

- `pyproject.toml`-based build configuration (no legacy `setup.py` required).
- Isolated source layout under `src/` for clean imports and tooling.
- `pytest`-ready test scaffold under `tests/`.
- Sphinx documentation scaffold under `docs/`.
- Standard metadata files: `LICENSE`, `.gitignore`, `README.md`.

## Directory Layout (abridged)

• `.gitignore` — common Python ignores (venv, build artifacts, caches)  
• `LICENSE` — default MIT, replace if needed  
• `README.md` — you are reading it  
• `pyproject.toml` — build + project metadata  
• `src/my_package_name/` — package code (`__init__.py`, `core.py`)  
• `tests/` — tests (`__init__.py`, `test_core.py`)  
• `docs/` — Sphinx docs (`Makefile`, `make.bat`, `source/…`)

## Quick Start

1) Create a virtual environment: `python -m venv venv` then activate it (`source venv/bin/activate` on macOS/Linux,
   `venv\Scripts\activate` on Windows).
2) Install in editable/development mode: `pip install -e .[dev]`
3) Run tests: `pytest -v`
4) Build docs: `cd docs && make html` then open `docs/_build/html/index.html` in your browser.

## Example Usage

Import from your package once you’ve implemented functions/classes:

- `from my_package_name.core import main_function`
- `result = main_function("Hello world")`
- `print(result)`

(Replace `main_function` with whatever you actually expose.)

## Configuration Notes

- **Build system**: configured in `pyproject.toml`. Set `name`, `version`, `authors`, `dependencies`, and optional
  `optional-dependencies.dev` for dev tooling.
- **Package name**: rename the directory `src/my_package_name` and update imports accordingly.
- **Testing**: tests live in `tests/`. Use meaningful names like `test_feature_x.py`.
- **Documentation**: edit `docs/source/index.rst` and `docs/source/conf.py` to match your project.
- **Versioning**: follow semantic versioning (e.g., `0.1.0`, `0.2.0`, …).

## Customization Checklist

- [ ] Rename `my_package_name` to your real package name (directory + imports).
- [ ] Update `pyproject.toml` metadata (name, description, classifiers, URLs).
- [ ] Add runtime deps to `[project] dependencies` and dev tools to `[project.optional-dependencies.dev]`.
- [ ] Write meaningful tests under `tests/` and ensure `pytest` passes.
- [ ] Configure docs (Sphinx), then build once to verify.
- [ ] Initialize a repo (`git init`), commit, and push to your remote.
- [ ] (Optional) Add CI (GitHub Actions) to run tests and build docs on each push.

## Publishing to PyPI (optional)

When you are ready to publish:

1) Ensure `pyproject.toml` is correct (name is unique on PyPI).
2) Build: `python -m build` (installs `build` if missing).
3) Upload: `twine upload dist/*` (installs `twine` if missing).
4) Users can install with `pip install your-real-package`.

## Contributing

- Open issues for bugs, questions, or feature requests.
- Use feature branches and submit pull requests.
- Keep PRs small and focused; include tests and documentation updates.

## License

This project is released under the MIT License. See `LICENSE` for details.

## Project Metadata (template)

- **Name**: `python_package_template` (change in `pyproject.toml`)
- **Version**: `0.1.0`
- **Author**: Eiichi YAMAMOTO / yeiichi.com
- **Python**: 3.9+ recommended
- **Status**: Template / Alpha

