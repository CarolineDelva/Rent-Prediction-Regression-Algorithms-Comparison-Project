import requests
import pandas as pd
import time
import numpy as np
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv('api_key')


LAT_MIN, LAT_MAX = 38.8200, 38.9955
LON_MIN, LON_MAX = -77.0950, -76.9100
STEP = 0.007 

lat_points = np.arange(LAT_MIN, LAT_MAX, STEP)
lon_points = np.arange(LON_MIN, LON_MAX, STEP)
grid_points = [(round(lat, 5), round(lon, 5)) for lat in lat_points for lon in lon_points]
print(f"🌐 Generating {len(grid_points)} grid points in DC...")

place_types = {
    "restaurant": "Restaurants",
    "grocery_or_supermarket": "Grocery Stores",
    "store": "General Stores",
    "shopping_mall": "Shopping Malls",
    "bakery": "Bakeries",
    "cafe": "Cafes",
    "school": "Schools",
    "library": "Libraries",
    "university": "Universities",
    "hospital": "Hospitals",
    "pharmacy": "Pharmacies",
    "doctor": "Doctors Offices",
    "park": "Parks",
    "gym": "Gyms",
    "museum": "Museums",
    "art_gallery": "Art Galleries",
    "movie_theater": "Movie Theaters",
    "bus_station": "Bus Stations",
    "subway_station": "Subway Stations",
    "transit_station": "Transit Stations",
    "post_office": "Post Offices",
    "police": "Police Stations",
    "fire_station": "Fire Stations",
    "natural_feature": "Natural Features",
    "campground": "Campgrounds",
    "tourist_attraction": "Tourist Attractions",
    "beauty_salon": "Beauty Salons",  
    "clothing_store": "Clothing Stores",  
    "point_of_interest": "Work Offices"
}


def get_geocode_details(lat, lon):
    """Fetch State, ZIP Code, and GEOID using Google Geocoding API."""
    url = f"https://maps.googleapis.com/maps/api/geocode/json?latlng={lat},{lon}&key={API_KEY}"
    try:
        response = requests.get(url).json()
        if "results" in response and response["results"]:
            components = response["results"][0]["address_components"]
            state, zipcode, geoid = None, None, None
            for comp in components:
                if "administrative_area_level_1" in comp["types"]:
                    state = comp["short_name"]
                if "postal_code" in comp["types"]:
                    zipcode = comp["long_name"]
                if "plus_code" in response["results"][0]:
                    geoid = response["results"][0]["plus_code"]["global_code"]
            return state, zipcode, geoid
    except Exception as e:
        print(f"⚠️ Error fetching geocode for ({lat}, {lon}): {e}")
    return None, None, None

def get_dc_ward(lat, lon):
    """Fetch Ward Number from DC GIS API."""
    url = "https://maps2.dcgis.dc.gov/dcgis/rest/services/DCGIS_DATA/Administrative_Other_Boundaries_WebMercator/MapServer/31/query"
    
    params = {
        "geometry": f"{lon},{lat}", 
        "geometryType": "esriGeometryPoint", 
        "inSR": "4326",  
        "spatialRel": "esriSpatialRelIntersects",
        "outFields": "WARD",  
        "returnGeometry": "false",
        "f": "json",  
    }
    
    try:
        response = requests.get(url, params=params).json()
        if "features" in response and response["features"]:
            return response["features"][0]["attributes"].get("WARD", "Unknown")  
    except Exception as e:
        print(f"⚠️ Error fetching Ward for ({lat}, {lon}): {e}")
    
    return None


def get_nearby_places(lat, lon):
    """Fetch nearby places for each location using Google Places API."""
    places_data = {}
    for place_type, place_name in place_types.items():
        url = f"https://maps.googleapis.com/maps/api/place/nearbysearch/json?location={lat},{lon}&radius=500&type={place_type}&key={API_KEY}"
        try:
            response = requests.get(url).json()
            count = len(response.get("results", []))
            places_data[place_name] = count
        except Exception as e:
            print(f"Error fetching places for ({lat}, {lon}) - {place_name}: {e}")
            places_data[place_name] = None
        time.sleep(0.1) 
    return places_data


def get_air_quality(lat, lon):
    """Fetch Air Quality Index (AQI) data from Google Air Quality API."""
    url = f"https://airquality.googleapis.com/v1/currentConditions:lookup?key={API_KEY}&location.latitude={lat}&location.longitude={lon}"
    try:
        response = requests.get(url).json()
        if "currentConditions" in response:
            aqi = response["currentConditions"].get("aqi", None)
            category = response["currentConditions"].get("category", None)
            pollutant = response["currentConditions"].get("dominantPollutant", None)
            return aqi, category, pollutant
    except Exception as e:
        print(f"⚠️ Error fetching AQI for ({lat}, {lon}): {e}")
    return None, None, None


data = []
for idx, (lat, lon) in enumerate(grid_points[:1000]):  
    print(f"{idx+1}/{len(grid_points)} — Lat: {lat}, Lon: {lon}")

    state, zipcode, geoid = get_geocode_details(lat, lon)
    ward = get_dc_ward(lat, lon)  

    places_info = get_nearby_places(lat, lon)
    
    aqi, category, pollutant = get_air_quality(lat, lon)
    
 
    row = {
        "Latitude": lat,
        "Longitude": lon,
        "Ward": ward,
        "State": state,
        "ZIP Code": zipcode,
        "GEOID": geoid,
         "AQI": aqi,
        "AQI Category": category,
        "Dominant Pollutant": pollutant,
    }
    row.update(places_info)  #

    data.append(row)

df = pd.DataFrame(data)
df.to_csv("../data/raw/dc_query.csv", index=False)
print(f"✅ Test dataset exported to dc_test_query_fixed.csv with {len(df)} rows")
