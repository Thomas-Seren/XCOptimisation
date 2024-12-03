import folium

# Define the competition area
competition_area = {
    'start': (45.5236, -122.6750),
    'finish': (45.5236, -122.6750),
    'turnpoints': [(45.5236, -122.6750), (45.5236, -122.6750), (45.5236, -122.6750)]
}

# Define the paraglider's flight path
flight_path = [
    (45.5236, -122.6750),
    (45.5236, -122.6750),
    (45.5236, -122.6750),
    (45.5236, -122.6750)
]

# Create a Folium map
m = folium.Map(location=[45.5236, -122.6750], zoom_start=10)

# Add the competition area to the map
folium.Polygon([competition_area['start'], competition_area['finish'], competition_area['turnpoints'][0], competition_area['turnpoints'][1], competition_area['turnpoints'][2]], color='blue').add_to(m)

# Add the paraglider's flight path to the map
folium.PolyLine(flight_path, color='red').add_to(m)

# Save the map to an HTML file
m.save('paraglider_route.html')
