import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import sys

newprofile = np.genfromtxt('data/new.csv', delimiter=',', names=True)
oldprofile = np.genfromtxt('data/old.csv', delimiter=',', names=True)

def plot_both():
    fig = go.Figure()
    fig = make_subplots(rows=2, cols=1, subplot_titles=("New Profile", "Old Profile"))

    new_profile_elements = newprofile.dtype.names
    new_headers = tuple(h for h in new_profile_elements if h != 'iterations' and h != "duration")

    old_profile_elements = oldprofile.dtype.names
    old_headers = tuple(h for h in old_profile_elements if h != 'iterations' and h != "duration")

    for inst in new_headers:
        fig.add_trace(go.Scatter(x=newprofile["iterations"], y=newprofile[inst], mode='lines', name=inst), row=1, col=1)

    for inst in old_headers:
        fig.add_trace(go.Scatter(x=oldprofile["iterations"], y=oldprofile[inst], mode='lines', name=inst), row=2, col=1)

    # Customize layout
    fig.update_layout(
        title="Profile value per iteration",
        xaxis_title="Repetitions",
        yaxis_title="Energy in J",
        xaxis2_title="Iterations",
        yaxis2_title="Energy in J",
        yaxis=dict(range=[-0.01, 0.03]),
        yaxis2=dict(range=[-0.01, 0.03]),
        legend_title="Legend"
    )

    fig.show()

def plot_new():
    fig = go.Figure()
    fig = make_subplots(rows=1, cols=1, subplot_titles=("New Profile"))

    new_profile_elements = newprofile.dtype.names
    new_headers = tuple(h for h in new_profile_elements if h != 'iterations' and h != "duration")

    for inst in new_headers:
        fig.add_trace(go.Scatter(x=newprofile["iterations"], y=newprofile[inst], mode='lines', name=inst), row=1, col=1)

    # Customize layout
    fig.update_layout(
        title="Profile value per iteration",
        xaxis_title="Iterations",
        yaxis_title="Energy in J",
        legend_title="Legend"
    )

    fig.show()

def plot_old():
    fig = go.Figure()
    fig = make_subplots(rows=1, cols=1, subplot_titles=("Old Profile"))

    old_profile_elements = oldprofile.dtype.names
    old_headers = tuple(h for h in old_profile_elements if h != 'iterations' and h != "duration")

    for inst in old_headers:
        fig.add_trace(go.Scatter(x=oldprofile["iterations"], y=oldprofile[inst], mode='lines', name=inst), row=1, col=1)

    # Customize layout
    fig.update_layout(
        title="Profile value per iteration",
        xaxis_title="Iterations",
        yaxis_title="Energy in J",
        legend_title="Legend"
    )

    fig.show()
    
def main(args):
    if args[0] == "new":
        plot_new()
    elif args[0] == "old":
        plot_old()
    elif args[0] == "both":
        plot_both()


if __name__ == "__main__":
    main(sys.argv[1:])