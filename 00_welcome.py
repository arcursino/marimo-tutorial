import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd

    return mo, pd


@app.cell
def _(mo):
    mo.md("""
    # Welcome! 👋
    If you can see this page, your setup works.
    **Move the controls below** and watch everything update by itself.
    """)


@app.cell
def _(pd):
    df = pd.read_csv("data/pypi_30d.csv.gz", parse_dates=["date"])
    return (df,)


@app.cell
def _(df, mo):
    package = mo.ui.dropdown(
        options=sorted(df["package"].unique()),
        value="marimo",
        label="Package",
    )
    days = mo.ui.slider(start=7, stop=30, step=1, value=30, label="Last N days")
    mo.hstack([package, days], justify="start")
    return days, package


@app.cell
def _(days, df, package, pd):
    _cutoff = df["date"].max() - pd.Timedelta(days=days.value)
    filtered = df[(df["package"] == package.value) & (df["date"] > _cutoff)]
    daily = filtered.groupby("date", as_index=False)["downloads"].sum()
    return daily, filtered


@app.cell
def _(daily, days, filtered, mo, package):
    _top_country = (
        filtered.groupby("country")["downloads"].sum().idxmax()
        if not filtered.empty
        else "n/a"
    )
    mo.md(f"""
    ## {package.value}: last {days.value} days
    - **Total downloads:** {daily["downloads"].sum():,}
    - **Daily average:** {daily["downloads"].mean():,.0f}
    - **Top country:** {_top_country}
    """)


@app.cell
def _(daily, mo):
    mo.ui.table(daily.sort_values("date", ascending=False))


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
