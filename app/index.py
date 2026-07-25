from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html

app = Dash(__name__)

colors = {
    "background": "#A52A2A",
    "text": "#7FDBFF",
}


def prepare_sales_data(csv_path: Path | None = None) -> pd.DataFrame:
    path = csv_path or Path(__file__).resolve().parents[1] / "sales_report.csv"
    sales_df = pd.read_csv(path)

    sales_df["Date"] = pd.to_datetime(sales_df["Date"])
    sales_df = (
        sales_df.groupby(["Date", "Region"], as_index=False)["Sales"]
        .sum()
        .sort_values("Date")
    )
    return sales_df


def build_sales_figure(sales_df: pd.DataFrame, region: str):
    if region == "all":
        plot_data = sales_df
    else:
        plot_data = sales_df[sales_df["Region"] == region][["Date", "Sales"]]

    fig = px.line(
        plot_data,
        x="Date",
        y="Sales",
        markers=True,
        title=f"{region.title()} region yearly sales",
    )

    fig.update_layout(
        xaxis_title="Days",
        yaxis_title="Sales Value",
        plot_bgcolor=colors["background"],
        paper_bgcolor=colors["background"],
        font_color=colors["text"],
        title_x=0.5,
    )
    return fig


csv_path = Path(__file__).resolve().parents[1] / "sales_report.csv"
df = prepare_sales_data(csv_path)
fig = build_sales_figure(df, "all")

sales_graph = dcc.Graph(id="sales_graph", figure=fig)

region_btns = dcc.RadioItems(
    ["north", "east", "south", "west", "all"],
    "north",
    id="region_btns",
    inline=True,
    style={
        "color": "Gold"
    }
)


@app.callback(Output(sales_graph, "figure"), Input(region_btns, "value"))
def update_graph(region):
    return build_sales_figure(df, region)


app.layout = html.Div(
    style={"backgroundColor": colors["background"]},
    children=[
        html.H1(
            children="Sales Report",
            id="header",
            style={
                "textAlign": "center",
                "color": colors["text"],
            },
        ),
        sales_graph,
        html.Div([region_btns], style={"textAlign":"center", "font-size": "150%"}),
    ],
)


if __name__ == "__main__":
    app.run(debug=True, port=8080)
