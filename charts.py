"""Graphique annuel Plotly."""
from datetime import date

import pandas as pd
import plotly.graph_objects as go

CURVES = {"sunrise": "green", "sunset": "darkorange"}
Y_HOURS = [6, 8, 12, 17, 21]


def year_figure(df: pd.DataFrame, city: str, selected: date) -> go.Figure:
    fig = go.Figure()
    row = df.loc[df["date"] == pd.Timestamp(selected)].iloc[0]

    for name, color in CURVES.items():
        fig.add_trace(go.Scatter(x=df["date"], y=df[f"{name}_f"], mode="lines",
                                 name=name, line=dict(color=color)))
        fig.add_annotation(x=row["date"], y=row[f"{name}_f"], text=row[name],
                           showarrow=True, arrowhead=0, arrowcolor=color,
                           font=dict(size=14, color=color))

    fig.add_vline(x=row["date"], line_dash="dash", line_color="violet")
    fig.add_annotation(x=row["date"], y=2, text=str(selected), showarrow=False,
                       font=dict(size=14, color="violet"))

    fig.update_xaxes(tickvals=df.loc[df["date"].dt.day == 1, "date"], tickformat="    %b")
    fig.update_yaxes(range=[24, 0], tickvals=Y_HOURS,
                     ticktext=[f"{h}:00" for h in Y_HOURS])
    fig.update_layout(
        title=f"Sunrise and sunset times in {city} in {selected.year}",
        width=700, height=450, margin=dict(l=50, r=50, t=50, b=50),
        showlegend=False, plot_bgcolor="#D5DADC",
    )
    return fig
