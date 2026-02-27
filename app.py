import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from scipy.fft import fft, fftfreq
import time

# --- Streamlit Page Config ---
st.set_page_config(
    page_title="Market Wave Explorer",
    layout="wide",
    initial_sidebar_state="expanded",
    page_icon="📈"
)

# --- Sidebar Controls ---
st.sidebar.title("Simulation Controls")
drift = st.sidebar.slider("Drift (μ)", min_value=-0.05, max_value=0.05, value=0.01, step=0.001)
volatility = st.sidebar.slider("Volatility (σ)", min_value=0.01, max_value=0.5, value=0.1, step=0.01)
window_size = st.sidebar.slider("FFT Window Size", min_value=32, max_value=256, value=64, step=8)
sim_length = st.sidebar.slider("Simulation Length", min_value=200, max_value=2000, value=500, step=50)

# --- Main Title ---
st.markdown(
    "<h1 style='text-align: center; color: #00ffe7; margin-bottom: 0;'>Market Wave Explorer</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<h3 style='text-align: center; color: #fff; margin-top: 0;'>Visualizing Hidden Market Cycles</h3>",
    unsafe_allow_html=True
)

# --- Synthetic Price Simulation ---
def simulate_gbm(drift, volatility, length, seed=42):
    np.random.seed(seed)
    dt = 1/252
    returns = drift * dt + volatility * np.sqrt(dt) * np.random.randn(length)
    price = 100 * np.exp(np.cumsum(returns))
    return price

# --- Rolling FFT ---
def rolling_fft(log_returns, window, step=1):
    n_windows = (len(log_returns) - window) // step + 1
    freq = fftfreq(window, d=1)
    freq = freq[:window // 2]
    amplitude_matrix = []
    for i in range(n_windows):
        segment = log_returns[i*step:i*step+window]
        fft_vals = fft(segment)
        amplitude = np.abs(fft_vals[:window // 2])
        amplitude_matrix.append(amplitude)
    amplitude_matrix = np.array(amplitude_matrix)
    return amplitude_matrix, freq

# --- Generate Data ---
price = simulate_gbm(drift, volatility, sim_length)
log_returns = np.diff(np.log(price))
amplitude_matrix, freq = rolling_fft(log_returns, window_size)
time_axis = np.arange(amplitude_matrix.shape[0])

# --- Plotly Surface Animation ---
frames = []
for t in range(len(time_axis)):
    frames.append(
        go.Frame(
            data=[
                go.Surface(
                    z=amplitude_matrix[:t+1, :].T,
                    x=time_axis[:t+1],
                    y=freq,
                    colorscale='Plasma',
                    showscale=False,
                    cmin=0,
                    cmax=np.max(amplitude_matrix),
                )
            ],
            name=str(t)
        )
    )

# --- Initial Surface ---
surface = go.Surface(
    z=amplitude_matrix.T,
    x=time_axis,
    y=freq,
    colorscale='Plasma',
    showscale=True,
    cmin=0,
    cmax=np.max(amplitude_matrix),
)

layout = go.Layout(
    title="Rolling FFT Amplitude Spectrum",
    title_x=0.5,
    paper_bgcolor="black",
    plot_bgcolor="black",
    font=dict(color="#00ffe7"),
    scene=dict(
        xaxis=dict(title="Time", backgroundcolor="black", gridcolor="#222", showspikes=False, showline=True, zeroline=False, color="#fff"),
        yaxis=dict(title="Frequency", backgroundcolor="black", gridcolor="#222", showspikes=False, showline=True, zeroline=False, color="#fff"),
        zaxis=dict(title="Amplitude", backgroundcolor="black", gridcolor="#222", showspikes=False, showline=True, zeroline=False, color="#fff"),
        camera=dict(eye=dict(x=1.5, y=1.5, z=1.5)),
    ),
    updatemenus=[
        dict(
            type="buttons",
            showactive=False,
            buttons=[
                dict(
                    label="Play",
                    method="animate",
                    args=[
                        None,
                        dict(
                            frame=dict(duration=40, redraw=True),
                            fromcurrent=True,
                            mode="immediate",
                        ),
                    ],
                ),
                dict(
                    label="Pause",
                    method="animate",
                    args=[
                        [None],
                        dict(frame=dict(duration=0, redraw=False), mode="immediate"),
                    ],
                ),
            ],
            x=0.1,
            y=0,
            xanchor="left",
            yanchor="bottom",
            bgcolor="#222",
            bordercolor="#00ffe7",
            font=dict(color="#00ffe7"),
        )
    ],
)

fig = go.Figure(
    data=[surface],
    layout=layout,
    frames=frames
)

# --- Streamlit Plot ---
st.plotly_chart(fig, use_container_width=True)

# --- Price Path Visualization ---
with st.expander("Show Synthetic Price Path"):
    st.plotly_chart(
        go.Figure(
            data=[go.Scatter(
                x=np.arange(len(price)),
                y=price,
                mode="lines",
                line=dict(color="#00ffe7", width=2),
            )],
            layout=go.Layout(
                paper_bgcolor="black",
                plot_bgcolor="black",
                font=dict(color="#fff"),
                xaxis=dict(title="Time", gridcolor="#222"),
                yaxis=dict(title="Price", gridcolor="#222"),
            )
        ),
        use_container_width=True
    )

# --- Footer ---
st.markdown(
    "<div style='text-align: center; color: #888; margin-top: 2em;'>"
    "Built with Streamlit, Plotly, NumPy, Pandas, and SciPy FFT<br>"
    "Dark theme • Neon colors • Market cycles revealed"
    "</div>",
    unsafe_allow_html=True
)
