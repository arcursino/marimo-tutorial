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

## No-install option

Run the notebooks directly in your browser using **molab**: [Open in molab](molab.marimo.io/github/arcursino/marimo-tutorial/blob/main/00_welcome.py).
*(Note: Module 1 terminal and git steps require a local setup).*
molab users can follow along on the instructor's screen for those steps.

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

