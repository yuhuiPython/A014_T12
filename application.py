#http://127.0.0.1:8050/

import pandas as pd
import  seaborn as sns
import os 
dir_path = os.path.dirname(os.path.realpath(__file__))
os.chdir(dir_path)

data2 = pd.read_csv('A014_TASK12_ind.csv')

import plotly as py
import plotly.graph_objs as go

#py.offline.init_notebook_mode()   # for offline mode use

from plotly.subplots import make_subplots

import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output, State

################# Line Chart ##############################
chart1 = make_subplots(rows=1,cols=2,horizontal_spacing = 0.2)
color = sns.hls_palette(len(data2.Catalyst_Description.unique()), l=.4, s=.8).as_hex()

n=0
for s in data2.Catalyst_Description.unique():
    df_temp = data2.copy()
    df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
    trace1 = go.Scatter(
        x=df_temp['Time on Stream (h)'],
        y=df_temp['MeOH Flow Rate [mol/(h*gCat)]'],
        mode='markers+lines',
        line=dict(shape='spline',width=2, color=color[n]),
        marker=dict(color=color[n],size=8,line=dict(width=2,
                                    color='Black')),
        name=' {}'.format(s),
        legendgroup=s,
        showlegend=False

    )
    chart1.add_trace(trace1, row=1, col=1)
    n = n+1

n=0
for s in data2.Catalyst_Description.unique():
    df_temp = data2.copy()
    df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
    trace1 = go.Scatter(
        x=df_temp['Time on Stream (h)'],
        y=df_temp['CO2 Conversion (%)'],
        mode='markers+lines',
        line=dict(shape='spline',width=2, color=color[n]),
        marker=dict(color=color[n],size=8,line=dict(width=2,
                                    color='Black')),
        name=' {}'.format(s),
        legendgroup=s
    )
    chart1.add_trace(trace1, row=1, col=2)
    n = n+1

# Update xaxis properties
chart1.update_xaxes(title_text='Time on Stream (h)',row=1, col=1)
chart1.update_xaxes(title_text='Time on Stream (h)',row=1, col=2)

# Update yaxis properties
chart1.update_yaxes(title_text='MeOH Flow Rate [mol/(h*gCat)]', row=1, col=1)
chart1.update_yaxes(title_text='CO2 Conversion (%)', row=1, col=2)

# Update title and height
chart1.update_layout(title_text=data2['RunName'][0],height=600, width=1000)

#################### Creating App Object ############################               
import dash_auth

# Keep this out of source code repository - save in a file or a database
VALID_USERNAME_PASSWORD_PAIRS = {
    'A014 Project': 'q4EKGprqhyT3'
}
#external_stylesheets = ['bWLwgP.css']
external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css']

#app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
server = app.server
auth = dash_auth.BasicAuth(
    app,
    VALID_USERNAME_PASSWORD_PAIRS
)
####################### Setting Graphs as HTML Children ##############             
graph1 = dcc.Graph(
        id='graph1',
        figure=chart1,
        #className="eight columns"
    )

############### Creating Widgets For Each Graph #########################    
multi_select_line_chart = dcc.Dropdown(
        id="multi_select_line_chart",
        options=[{"value":label, "label":label} for label in data2.Catalyst_Description.unique()],
        value=data2.Catalyst_Description.unique(),
        className="twelve columns",
        multi=True,
    )

dropdown1_scatter_chart = dcc.Dropdown(
        id="dropdown1_scatter_chart",
        options=[{"value":label, "label":label} for label in data2.columns],
        value='Time on Stream (h)',
        className="six columns",
        clearable = False
    )

dropdown2_scatter_chart = dcc.Dropdown(
        id="dropdown2_scatter_chart",
        options=[{"value":label, "label":label} for label in data2.columns],
        value='MeOH Flow Rate [mol/(h*gCat)]',
        className="six columns",
        clearable = False
    )

dropdown3_scatter_chart = dcc.Dropdown(
        id="dropdown3_scatter_chart",
        options=[{"value":label, "label":label} for label in data2.columns],
        value='CO2 Conversion (%)',
        className="six columns",
        clearable = False
    )

checkbox_1 = dcc.Checklist(
                            id='checkbox_1',
                            options=['3D Plot'],
                            value=[],
                            className="six columns",
                                )  


######################### Laying out Charts & Widgets to Create App Layout ##########
header1 = html.Div(children=[html.Img(src=app.get_asset_url('Logo.png'),className="four columns"),
html.H3(children="A014 Catalysis Result", className="four columns")])

row1 = html.Div(children=[multi_select_line_chart], className="six columns")
header2 = html.H4(children="X-Axis Value", className="eight columns")
row2_but = html.Div([html.Button("Download", id="btn-download-txt",
    style={'font-size': '12px', 'width': '140px', 'display': 'inline-block', 'margin-bottom': '10px', 'margin-right': '5px', 'height':'37px', 'verticalAlign': 'top'}
    ),dcc.Download(id="download-text")], className="six columns")
row2 = html.Div(children=[dropdown1_scatter_chart,checkbox_1,row2_but], className="eight columns")
header3 = html.H4(children="Y-Axis Value (left & right)", className="eight columns")
row3 = html.Div(children=[dropdown2_scatter_chart,dropdown3_scatter_chart], className="eight columns")
row4 = html.Div(children=[graph1], className="eight columns")

layout = html.Div(children=[header1, row1, header2, row2,header3,row3,row4], style={"text-align": "center", "justifyContent":"center"})



############### Setting App Layout ########################################
app.layout = layout

################## Creating Callbacks for Each Widget ############################
@app.callback(Output('graph1', 'figure'), 
    [Input('multi_select_line_chart', 'value'),Input('dropdown1_scatter_chart', 'value'), 
    Input('dropdown2_scatter_chart', 'value'),Input('dropdown3_scatter_chart', 'value'),
    Input('checkbox_1', 'value')])
def update_line(sel,drop1,drop2,drop3,check1):
    #chart1 = make_subplots(rows=1,cols=2,horizontal_spacing = 0.2)
    color = sns.hls_palette(len(sel), l=.4, s=.8).as_hex()
    if check1 == []:
        chart1 = make_subplots(rows=1,cols=2,horizontal_spacing = 0.2,
        specs=[[{'type': 'Scatter'}, {'type': 'Scatter'}]])
        n=0
        for s in sel:
            df_temp = data2.copy()
            df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
            trace1 = go.Scatter(
                x=df_temp[drop1],
                y=df_temp[drop2],
                mode='markers+lines',
                line=dict(shape='spline',width=2, color=color[n]),
                marker=dict(color=color[n],size=8,line=dict(width=2,
                                            color='Black')),
                name=' {}'.format(s),
                legendgroup=s,
                showlegend=False
            )
            chart1.add_trace(trace1, row=1, col=1,)
            n = n+1
        n=0
        for s in sel:
            df_temp = data2.copy()
            df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
            trace2 = go.Scatter(
                x=df_temp[drop1],
                y=df_temp[drop3],
                mode='markers+lines',
                line=dict(shape='spline',width=2, color=color[n]),
                marker=dict(color=color[n],size=8,line=dict(width=2,
                                            color='Black')),
                name=' {}'.format(s),
                legendgroup=s
            )
            chart1.add_trace(trace2, row=1, col=2,)
            n = n+1    
        # Update xaxis properties
        chart1.update_xaxes(title_text=drop1,row=1, col=1,)
        chart1.update_xaxes(title_text=drop1,row=1, col=2,)
        # Update yaxis properties
        chart1.update_yaxes(title_text=drop2, row=1, col=1,)
        chart1.update_yaxes(title_text=drop3, row=1, col=2,)
        # Update title and height
        chart1.update_layout(title_text=data2['RunName'][0],height=600, width=1000,)
    else:
        chart1 = make_subplots(rows=1,cols=2,horizontal_spacing = 0.01,
            specs=[[{'type': 'Scatter3d'}, {'type': 'Scatter3d'}]])
        n = 0
        for s in sel:
            
            df_temp = data2.copy()
            df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
            trace1 = go.Scatter3d(
                x=df_temp[drop1],
                y=df_temp["Reactor"],
                z=df_temp[drop2],
                mode='markers+lines',
                line=dict(width=3),
                marker=dict(color=color[n],size=4,line=dict(width=3,
                                            color='Black')),
                name=' {}'.format(s),
                legendgroup=s,
                showlegend=False
            )
            chart1.add_trace(trace1, row=1, col=1,)
            n = n+1
        chart1.update_scenes(xaxis_autorange="reversed", row=1, col=1)
        chart1.update_scenes(yaxis_autorange="reversed", row=1, col=1)
    
        n = 0
        for s in sel:
            
            df_temp = data2.copy()
            df_temp = df_temp.loc[df_temp['Catalyst_Description'] == s]
            trace1 = go.Scatter3d(
                x=df_temp[drop1],
                y=df_temp["Reactor"],
                z=df_temp[drop3],
            mode='markers+lines',
            line=dict(width=3),
            marker=dict(color=color[n],size=4,line=dict(width=3,
                                        color='Black')),
            name=' {}'.format(s),
            legendgroup=s
            )
            chart1.add_trace(trace1, row=1, col=2,)
            n = n+1
        chart1.update_scenes(xaxis_autorange="reversed", row=1, col=2)
        chart1.update_scenes(yaxis_autorange="reversed", row=1, col=2)
        chart1.update_layout(
        title='something', 
        autosize=True,
        width=500, 
        height=500,
        #margin=dict(l=65, r=50, b=65, t=90),
        scene=dict(
            xaxis_title=drop1,
            yaxis_title="Reactor",
            zaxis_title=drop2,
            ),
        scene2=dict(
            xaxis_title=drop1,
            yaxis_title="Reactor",
            zaxis_title=drop3
        ),
        )
        # Update title and height

        chart1.update_layout(title_text=data2['RunName'][0],height=600, width=1000)
        #chart1.show()
        
    return chart1

@app.callback(
    Output("download-text", "data"),
    Input("btn-download-txt", "n_clicks"),
    [State('multi_select_line_chart', 'value'),State('dropdown1_scatter_chart', 'value'), State('dropdown2_scatter_chart', 'value'),State('dropdown3_scatter_chart', 'value')],
    prevent_initial_call=True,
)
def func(n_clicks,sel,drop1,drop2,drop3):   
    new_export = data2.copy()
    new_export_str = []
    new_export_str.append(drop1)
    new_export_str.append(drop2)
    new_export_str.append(drop3)
    new_export_str.append('Catalyst_Description')
    new_exp = new_export[new_export_str]
    new_exp = new_exp.loc[new_exp['Catalyst_Description'].isin(list(sel))]
    #new_exp = new_exp.sort_values('C_AdditionalComments',ascending = True)
    new_exp = new_exp.sort_values(['Catalyst_Description',drop1],ascending = [True, True])
    #new_exp = new_exp.sort_values(['C_AdditionalComments','Time on Stream (h)' ],ascending = [True, True])
    return dcc.send_data_frame(new_exp.to_csv, "Out.csv",index=False)
    #return new_exp.to_csv("/Users/erwinlam/Downloads/Dash/Out.csv",index=False) 



################## Running App #####################################

if __name__ == "__main__":
    app.run_server(debug=False)



