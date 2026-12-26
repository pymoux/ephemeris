"""Streamlit interface."""

from datetime import date

import streamlit as st
from geopy.exc import GeopyError

from geo import get_location
from ephemeris import year_table
from charts import year_figure


def select_location():
    _, col_input, col_info, _ = st.columns([1, 1, 2, 1])
    with col_input:
        city = st.text_input("City", value="Lentilly")
    try:
        loc = get_location(city) if city.strip() else None
    except GeopyError as err:
        st.error(f"Geocoding unavailable: {err}")
        st.stop()
    if loc is None:
        st.warning("City not found.")
        st.stop()
    with col_info:
        st.write("City: ", loc.name)
        st.write("Timezone: ", loc.timezone)
        st.write(f"Coordinates: ({loc.latitude}, {loc.longitude})")
    return city, loc


def show_map(loc):
    _, col, _ = st.columns([1, 3, 1])
    with col:
        st.map([{"latitude": loc.latitude, "longitude": loc.longitude}],
               zoom=4, width=400, height=300, use_container_width=False)


def select_date() -> date:
    today = date.today()
    _, col_year, col_date, _ = st.columns([1, 1, 2, 1])
    with col_year:
        year = st.selectbox("Year", range(today.year - 2, today.year + 3), index=2)
    with col_date:
        # 28 at most: avoid February 29 outside of a leap year
        default = today.replace(year=year, day=min(today.day, 28) if today.month == 2 else today.day)
        return st.date_input("Date", value=default, min_value=date(year, 1, 1),
                             max_value=date(year, 12, 31), key=f"date_{year}")


def main():
    st.title("Sunrise & sunset time")
    st.divider()
    city, loc = select_location()
    show_map(loc)
    selected = select_date()
    try:
        df = year_table(loc, selected.year)
    except ValueError as err:  # polar day or night
        st.warning(f"No sunrise/sunset on certain days at this latitude: {err}")
        st.stop()
    st.plotly_chart(year_figure(df, city, selected))


if __name__ == "__main__":
    main()
