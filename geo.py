"""City geocoding and time zone."""

import streamlit as st
from astral import LocationInfo
from geopy.geocoders import Nominatim
from timezonefinder import TimezoneFinder


@st.cache_data(show_spinner=False)

def get_location(city: str) -> LocationInfo | None:
    
    """Return geocoded city, or None if undetermined."""
    geolocator = Nominatim(user_agent="geo_app", timeout=10)
    geolocator = Nominatim(user_agent="ephemeris (xlouis1001@gmail.com)", timeout=10)
    location = geolocator.geocode(city)
    
    if location is None:
        return None
    tz = TimezoneFinder().timezone_at(lng=location.longitude, lat=location.latitude)
    # name = adresse complète renvoyée par Nominatim
    return LocationInfo(location.address, "", tz, location.latitude, location.longitude)
