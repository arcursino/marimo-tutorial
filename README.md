# What If Your Notebook Ran Itself? A Hands-On marimo Tutorial

Materials for the PyCon US 2027 tutorial.

## Before the tutorial (about 10 minutes)

1. **Install uv**: https://docs.astral.sh/uv/getting-started/installation/
2. **Install git**: https://git-scm.com/downloads
3. **Clone this repo and install dependencies**:

   ```bash
   git clone [<REPO_URL>](https://github.com/arcursino/marimo-tutorial.git)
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

If you could not install anything, open the notebooks in **molab**
(marimo's free cloud notebooks) from your browser: <MOLAB_LINK>.
Note: the git and terminal steps in Module 1 need a local setup.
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

- **PyPI downloads**: aggregated from the public BigQuery dataset
  `bigquery-public-data.pypi.file_downloads`. Snapshots are saved in `data/`,
  so you do **not** need a Google account. Snapshot date: <DATE>.
- **Ames Housing**: <SOURCE_AND_LICENSE>.
