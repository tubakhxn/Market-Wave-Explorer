## Creator/Dev: tubakhxn

# Market Wave Explorer

Market Wave Explorer is a Streamlit app for simulating synthetic stock prices using geometric Brownian motion and visualizing hidden market cycles with rolling Fast Fourier Transform (FFT).

## Project Overview
- **Simulates synthetic stock price paths**
- **Computes rolling FFT on log returns**
- **Visualizes amplitude spectrum in a 3D animated surface plot**
- **Dark theme with neon colors**

## Files Included
- `app.py`: Main Streamlit application
- `README.md`: Project documentation

## How to Fork and Run
1. **Fork** this repository to your own GitHub account.
2. **Clone** your fork locally:
   ```
   git clone <your-fork-url>
   ```
3. **Install dependencies**:
   ```
   pip install streamlit numpy pandas plotly scipy
   ```
4. **Run the app**:
   ```
   streamlit run app.py
   ```

## Features
- Sidebar controls for simulation parameters
- 3D animated FFT visualization
- Synthetic price path plot

---
Made with ❤️ by tubakhxn
