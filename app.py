# Saudi Sector Scorecard dashboard
# Run:  python app.py   then open http://127.0.0.1:8050

from pathlib import Path

import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dash_table, dcc, html

# ---------- 1. Load the data ----------
FOLDER = Path(__file__).parent / "outputs"

df = pd.read_csv(FOLDER / "financials_clean.csv")
df["sector"] = df["sector"].str.replace("_", " & ")
df["revenue_bn"] = df["revenue"] / 1e9
df["profit_bn"] = df["net_income"] / 1e9
df["margin"] = df["net_income"] / df["revenue"] * 100

score = pd.read_csv(FOLDER / "scorecard.csv")
score.columns = ["Sector", "Revenue growth %", "Net margin % (2025)",
                 "Profit swing %", "Stock return %", "Average rank"]

SECTORS = sorted(df["sector"].unique())
YEARS = sorted(df["year"].unique())
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
SECTOR_COLORS = dict(zip(SECTORS, COLORS))

# ---------- 2. Styles ----------
CARD = {"background": "white", "borderRadius": "10px", "padding": "16px 20px",
        "border": "1px solid #e7e7e7", "flex": "1", "minWidth": "200px"}
ROW = {"display": "flex", "gap": "16px", "flexWrap": "wrap", "marginBottom": "16px"}
CHART = {**CARD, "minWidth": "420px", "padding": "8px"}


def style(fig):
    fig.update_layout(template="plotly_white", height=340, font_color="#666666",
                      title_font=dict(size=16, color="#191919"), legend_title="",
                      margin=dict(l=20, r=20, t=50, b=20))
    fig.update_xaxes(title="", automargin=True)
    fig.update_yaxes(automargin=True)
    return fig


def card(title, value, note):
    return html.Div([
        html.Div(title, style={"color": "#666666", "fontSize": "14px"}),
        html.Div(value, style={"fontSize": "28px", "fontWeight": "600"}),
        html.Div(note, style={"color": "#666666", "fontSize": "13px"})
    ], style=CARD)


# ---------- 3. Page layout ----------
app = Dash(__name__, title="Saudi Sector Scorecard")

app.layout = html.Div([
    html.H1("Saudi Sector Scorecard", style={"margin": "0", "fontSize": "28px"}),
    html.P("16 listed companies, 6 sectors, 2022 to 2025. Amounts in Saudi riyals.",
           style={"color": "#666666", "marginTop": "4px"}),

    html.Div([
        html.Div([html.Label("Sector", htmlFor="sector"),
                  dcc.Dropdown(["All sectors"] + SECTORS, "All sectors", id="sector", clearable=False)],
                 style={"width": "260px"}),
        html.Div([html.Label("Year", htmlFor="year"),
                  dcc.Dropdown([int(y) for y in YEARS], int(YEARS[-1]), id="year", clearable=False)],
                 style={"width": "140px"})
    ], style=ROW),

    html.Div(id="cards", style=ROW),
    html.Div([html.Div(dcc.Graph(id="revenue"), style=CHART),
              html.Div(dcc.Graph(id="margin"), style=CHART)], style=ROW),
    html.Div(html.Div(dcc.Graph(id="companies"), style=CHART), style=ROW),

    html.Div([
        html.H2("Sector scorecard", style={"fontSize": "18px", "marginTop": "0"}),
        html.P("Average rank across the four measures. Lower is better. "
               "Profit swing is the gap between the best and worst year, as a share of average profit.",
               style={"color": "#666666", "fontSize": "14px"}),
        dash_table.DataTable(
            score.to_dict("records"), [{"name": c, "id": c} for c in score.columns],
            sort_action="native", style_table={"overflowX": "auto"},
            style_cell={"fontFamily": "Segoe UI, Arial", "padding": "8px", "textAlign": "right"},
            style_cell_conditional=[{"if": {"column_id": "Sector"}, "textAlign": "left"}],
            style_header={"fontWeight": "600", "backgroundColor": "#f9f9f9"})
    ], style=CARD)
], style={"fontFamily": "Segoe UI, Arial", "background": "#f9f9f9", "color": "#191919",
          "padding": "24px", "maxWidth": "1200px", "margin": "auto"})


# ---------- 4. Update the page when a filter changes ----------
@app.callback(
    Output("cards", "children"), Output("revenue", "figure"),
    Output("margin", "figure"), Output("companies", "figure"),
    Input("sector", "value"), Input("year", "value"))
def update(sector, year):
    data = df if sector == "All sectors" else df[df["sector"] == sector]

    # Cards
    yearly = data.groupby("year")[["revenue_bn", "profit_bn"]].sum()
    revenue = yearly.loc[year, "revenue_bn"]
    profit = yearly.loc[year, "profit_bn"]
    if year - 1 in yearly.index:
        change = (revenue / yearly.loc[year - 1, "revenue_bn"] - 1) * 100
        note = f"{change:+.1f}% vs {year - 1}"
    else:
        note = "First year in the data"
    cards = [
        card("Revenue", f"SAR {revenue:,.1f} bn", note),
        card("Net profit", f"SAR {profit:,.1f} bn", f"in {year}"),
        card("Net margin", f"{profit / revenue * 100:.1f}%", "profit kept from each riyal of sales"),
        card("Companies", str(data["company"].nunique()), sector)
    ]

    # Revenue by year
    fig1 = px.bar(yearly.reset_index(), x="year", y="revenue_bn", text_auto=".1f",
                  title=f"Revenue by year: {sector}", labels={"revenue_bn": "SAR billion", "year": "Year"})
    fig1.update_traces(marker_color="#257de0", width=0.5, textposition="outside", cliponaxis=False)
    fig1.update_xaxes(type="category")

    # Net margin by sector, or by company when one sector is selected
    group = "sector" if sector == "All sectors" else "company"
    lines = data.groupby([group, "year"])[["revenue_bn", "profit_bn"]].sum().reset_index()
    lines["margin"] = lines["profit_bn"] / lines["revenue_bn"] * 100
    colors = {"color_discrete_map": SECTOR_COLORS} if group == "sector" else {"color_discrete_sequence": COLORS}
    fig2 = px.line(lines, x="year", y="margin", color=group, markers=True,
                   title=f"Net margin by {group}", labels={"margin": "Net margin %", "year": "Year"}, **colors)
    fig2.update_traces(line_width=2, marker_size=8, hovertemplate="%{y:.1f}%")
    fig2.update_layout(hovermode="x unified")
    fig2.update_xaxes(type="category")

    # Companies in the selected year
    top = data[data["year"] == year].sort_values("revenue_bn")
    fig3 = px.bar(top, x="revenue_bn", y="company", orientation="h", text_auto=".1f",
                  hover_data={"margin": ":.1f", "sector": True},
                  title=f"Company revenue in {year} (SAR billion)",
                  labels={"revenue_bn": "Revenue (SAR bn)", "company": "", "margin": "Net margin %", "sector": "Sector"})
    fig3.update_traces(marker_color="#257de0", textposition="outside", cliponaxis=False)

    style(fig1), style(fig2), style(fig3)
    fig3.update_layout(height=120 + 28 * len(top))
    return cards, fig1, fig2, fig3


if __name__ == "__main__":
    app.run(debug=False)
