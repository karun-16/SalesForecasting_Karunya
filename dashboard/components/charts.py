import plotly.express as px

def get_base_layout(title):
    return dict(
        title=dict(
            text=title,
            font=dict(size=16, color="#0F172A", family="Inter", weight="bold")
        ),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=40, r=20, t=50, b=40),
        font_color="#475569",
        hovermode='x unified',
        hoverlabel=dict(
            bgcolor="#FFFFFF",
            font_color="#0F172A",
            bordercolor="#E2E8F0",
            font_family="Inter"
        )
    )

def update_axes(fig):
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor="#F1F5F9", zeroline=False, color="#94A3B8")
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor="#F1F5F9", zeroline=False, color="#94A3B8")
    return fig

def plot_line_chart(df, x_col, y_col, title, color=None):
    fig = px.line(df, x=x_col, y=y_col, color=color, title=title, color_discrete_sequence=["#2563EB", "#6366F1", "#10B981"])
    fig.update_layout(**get_base_layout(title))
    fig.update_traces(line_width=3)
    return update_axes(fig)

def plot_area_chart(df, x_col, y_col, title):
    fig = px.area(df, x=x_col, y=y_col, title=title, color_discrete_sequence=["#2563EB"])
    fig.update_layout(**get_base_layout(title))
    fig.update_traces(line_color="#2563EB", fillcolor='rgba(37, 99, 235, 0.1)')
    return update_axes(fig)

def plot_scatter_chart(df, x_col, y_col, color_col, title, size_col=None):
    fig = px.scatter(df, x=x_col, y=y_col, color=color_col, size=size_col, title=title,
                     color_discrete_sequence=["#2563EB", "#6366F1", "#10B981", "#F59E0B", "#EF4444"])
    fig.update_layout(**get_base_layout(title))
    return update_axes(fig)

def plot_bar_chart(df, x_col, y_col, title, color_col=None, orientation='v'):
    fig = px.bar(df, x=x_col, y=y_col, color=color_col, title=title, orientation=orientation, color_discrete_sequence=["#2563EB", "#6366F1"])
    fig.update_layout(**get_base_layout(title))
    fig.update_xaxes(showgrid=(orientation=='h'), gridwidth=1, gridcolor="#F1F5F9", color="#94A3B8")
    fig.update_yaxes(showgrid=(orientation=='v'), gridwidth=1, gridcolor="#F1F5F9", color="#94A3B8")
    if orientation == 'v':
        fig.update_traces(marker_line_width=0)
    return fig
