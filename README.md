# What If Your Notebook Ran Itself? A Hands-On marimo Tutorial

Materials for the PyCon US 2027 tutorial.

## Before the tutorial (about 10 minutes)

1. **Install uv**: https://docs.astral.sh/uv/getting-started/installation/
2. **Install git**: https://git-scm.com/downloads
3. **Clone this repo and install dependencies**:

   ```bash
   git clone https://github.com/arcursino/marimo-tutorial.git
   cd marimo-tutorial
   uv sync
   ```

4. **Check that everything works**:

   ```bash
   uv run marimo edit 00_welcome.py
   ```

   A browser tab opens with the welcome notebook. Move the slider.
   If the numbers update, you are ready.

## No-install options

If you cannot install anything locally, you have three ways to run the notebooks in your browser:

1. **molab (requires a molab account):** [Open in molab](https://molab.marimo.io/github/arcursino/marimo-tutorial/blob/main/00_welcome.py) to run the notebook on marimo's cloud servers.
2. **WebAssembly playground (no account needed):** [Open in marimo.app](https://marimo.app) to run Python directly in your browser via WebAssembly.
3. **GitHub Codespaces (free GitHub account):** Click **Code -> Codespaces -> Create codespace on main** at the top of this repository, then run `uv run marimo edit 00_welcome.py` in the terminal.

*(Note: The `git` and terminal steps in Module 1 require a terminal. **GitHub Codespaces** provides the closest experience to a local setup, while molab and WebAssembly users can follow those steps on the instructor's screen.)*

## Repository layout

| Path | What it is |
| --- | --- |
| `00_welcome.py` | Setup check and reactivity demo |
| `starter_notebook.ipynb` | A classic Jupyter notebook we convert in Module 1 |
| `01_basics.py`, `02_ui.py`, `03_app.py` | Hands-on modules (coming soon) |
| `checkpoints/` | Finished version of each module, so you can jump ahead |
| `data/` | Local dataset snapshots (no internet needed during the tutorial) |
| `data/queries/` | BigQuery SQL used to create the PyPI snapshots |

## Module 1 commands

```bash
uv run marimo convert starter_notebook.ipynb -o converted_notebook.py
uv run marimo edit converted_notebook.py
git diff
uv run python converted_notebook.py
```

## Data

* **PyPI downloads**: Aggregated from `bigquery-public-data.pypi.file_downloads` (local files in `data/`). Snapshot date: `2026-12-15`.
* **Ames Housing**: Dean De Cock's Ames, Iowa dataset (OpenML / Kaggle, CC0 / Public Domain).

