"""Astronomical calculations."""

from datetime import date, datetime
from zoneinfo import ZoneInfo

import pandas as pd
from astral import LocationInfo
#from astral.sun import sun
from astral.sun import sunrise, sunset


def sun_event(func, observer, day, tz):
    """Returns ("HH:MM", decimal time), or (None, nan) if there is no event."""
    try:
        t = func(observer, date=day, tzinfo=tz)
    except ValueError:
        return None, float("nan")
    return t.strftime("%H:%M"), t.hour + t.minute / 60


def rise_set(loc, day):
    """Returns the sunrise and sunset (text), then their decimal values."""
    tz = ZoneInfo(loc.timezone)
    sunrise_str, sunrise_f = sun_event(sunrise, loc.observer, day, tz)
    sunset_str, sunset_f = sun_event(sunset, loc.observer, day, tz)
    return {
        "sunrise": sunrise_str,
        "sunset": sunset_str,
        "sunrise_f": sunrise_f,
        "sunset_f": sunset_f,
    }


#def rise_set(loc: LocationInfo, day: date) -> dict:
#    s = sun(loc.observer, date=day, tzinfo=ZoneInfo(loc.timezone))
#    return {
#        "sunrise": s["sunrise"].strftime("%H:%M"),
#        "sunset": s["sunset"].strftime("%H:%M"),
#        "sunrise_f": decimal_hour(s["sunrise"]),
#        "sunset_f": decimal_hour(s["sunset"]),
#    }


def year_table(loc: LocationInfo, year: int) -> pd.DataFrame:
    dates = pd.date_range(date(year, 1, 1), date(year, 12, 31))
    return pd.DataFrame([{"date": d, **rise_set(loc, d.date())} for d in dates])
