from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

app = Dash(__name__)

colors = {
    "background": "#111111",
    "text": "#7FDBFF",
}

csv_path = Path(__file__).resolve().parents[1] / "sales_report.csv"
df = pd.read_csv(csv_path)

df["Date"] = pd.to_datetime(df["Date"])
df = df.groupby("Date", as_index=False)["Sales"].sum().sort_values("Date")

df_last_week = df.tail(7)

fig = px.line(
    df_last_week,
    x="Date",
    y="Sales",
    markers=True,
    title="last week daily sales report",
)

fig.update_layout(
    xaxis_title="Days",
    yaxis_title="Sales Value",
    plot_bgcolor=colors["background"],
    paper_bgcolor=colors["background"],
    font_color=colors["text"],
    title_x=0.5,
)

app.layout = html.Div(
    style={"backgroundColor": colors["background"]},
    children=[
        html.H1(
            children="Last Week Daily Sales Report",
            style={
                "textAlign": "center",
                "color": colors["text"],
            },
        ),
        dcc.Graph(id="daily-sales-graph", figure=fig),
    ],
)

if __name__ == "__main__":
    app.run(debug=True)