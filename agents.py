import pandas as pd
import plotly.express as px
from tools import calculate_cargo_travel_time

# Gotham Coordinates
GOTHAM = (40.7128, -74.0060)

def generate_data():

    locations = [
        ("Chicago, USA", 41.8781, -87.6298),
        ("Liverpool, UK", 53.4084, -2.9916),
        ("London, UK", 51.5074, -0.1278),
        ("Los Angeles, USA", 34.0522, -118.2437),
        ("Glasgow, UK", 55.8642, -4.2518),
        ("Hong Kong, China", 22.3193, 114.1694),
        ("Maranello (Ferrari Factory), Italy", 44.5320, 10.8640),
        ("Sant'Agata Bolognese (Lamborghini), Italy", 44.6628, 11.1262),
        ("Woking (McLaren), UK", 51.3190, -0.5560),
    ]

    data = []

    for name, lat, lon in locations:
        travel_time = calculate_cargo_travel_time(GOTHAM, (lat, lon))
        data.append({
            "Location": name,
            "Latitude": lat,
            "Longitude": lon,
            "Travel Time (hours)": travel_time
        })

    return pd.DataFrame(data)


def plot_map(df):

    fig = px.scatter_map(
        df,
        lat="Latitude",
        lon="Longitude",
        text="Location",
        color="Travel Time (hours)",
        size=[10]*len(df),
        zoom=1,
        color_continuous_scale=px.colors.sequential.Magma
    )

    fig.write_image("saved_map.png")
    fig.show()
