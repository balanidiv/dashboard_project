import os
import dash
import dash_core_components as dcc
import dash_html_components as html
import pandas as pd
import plotly.graph_objs as go
import plotly.figure_factory as ff

df = pd.read_csv('shopify_orders.csv')
table = ff.create_table(df)

app = dash.Dash(__name__)
server = app.server
ao = sum(df['Subtotal'])*.125
rest = sum(df['Subtotal'])*3.5

print(ao,rest)

app.layout = html.Div([
    html.H2('Water Consumption'),
    dcc.Graph(figure=go.Figure(data=[go.Bar(
                x=['AO', 'In Ground'],
                y=[6261.75,175329],
                name='AO VS Rest',
                ),
        ],
        layout=go.Layout(
            title='Water Consumption of Aggressively Organic vs In Ground (Based on the number of systems sold)',
            showlegend=True,
            legend=go.Legend(
                x=0,
                y=1.0
            ),
            margin=go.Margin(l=30, r=0, t=50, b=40)
        )
    ),
    style={'height': 600},
    id='my-graph'
)])

app.css.append_css({"external_url": "https://codepen.io/chriddyp/pen/bWLwgP.css"})



if __name__ == '__main__':
    app.run_server(debug=True)