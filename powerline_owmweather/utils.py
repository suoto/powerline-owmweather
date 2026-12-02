_EMOJI_ICON_TRANSLATION_TABLE = {
    "01d": ("☀️", 2),  # clear sky day
    "01n": ("🌙", 2),  # clear sky night
    "02d": ("🌤️", 2),  # few clouds day
    "02n": ("☁️", 2),  # few clouds night
    "03d": ("⛅", 2),  # scattered clouds day
    "03n": ("☁️", 2),  # scattered clouds night
    "04d": ("☁️", 2),  # broken clouds day
    "04n": ("☁️", 2),  # broken clouds night
    "09d": ("🌦️", 2),  # shower rain day
    "09n": ("🌧️", 2),  # shower rain night
    "10d": ("🌦️", 2),  # rain day
    "10n": ("🌧️", 2),  # rain night
    "11d": ("⛈️", 2),  # thunderstorm day
    "11n": ("⛈️", 2),  # thunderstorm night
    "13d": ("🌨️", 2),  # snow day
    "13n": ("🌨️", 2),  # snow night
    "50d": ("🌫️", 2),  # mist day
    "50n": ("🌫️", 2),  # mist night
}

_EMOJI_WEATHER_GROUP_ICONS = {
    #  Group 2xx: Thunderstorm (11d/n)
    200: ("⛈️", "⛈️"),  # 200 Thunderstorm thunderstorm with light rain
    201: ("⛈️", "⛈️"),  # 201 Thunderstorm thunderstorm with rain
    202: ("⛈️", "⛈️"),  # 202 Thunderstorm thunderstorm with heavy rain
    210: ("⛈️", "⛈️"),  # 210 Thunderstorm light thunderstorm
    211: ("⛈️", "⛈️"),  # 211 Thunderstorm thunderstorm
    212: ("⛈️", "⛈️"),  # 212 Thunderstorm heavy thunderstorm
    221: ("⛈️", "⛈️"),  # 221 Thunderstorm ragged thunderstorm
    230: ("⛈️", "⛈️"),  # 230 Thunderstorm thunderstorm with light drizzle
    231: ("⛈️", "⛈️"),  # 231 Thunderstorm thunderstorm with drizzle
    232: ("⛈️", "⛈️"),  # 232 Thunderstorm thunderstorm with heavy drizzle
    #  Group 3xx: Drizzle
    300: ("🌦️", "🌧️"),  # 300 Drizzle light intensity drizzle     09d
    301: ("🌦️", "🌧️"),  # 301 Drizzle drizzle     09d
    302: ("🌦️", "🌧️"),  # 302 Drizzle heavy intensity drizzle     09d
    310: ("🌦️", "🌧️"),  # 310 Drizzle light intensity drizzle rain     09d
    311: ("🌦️", "🌧️"),  # 311 Drizzle drizzle rain     09d
    312: ("🌦️", "🌧️"),  # 312 Drizzle heavy intensity drizzle rain     09d
    313: ("🌦️", "🌧️"),  # 313 Drizzle shower rain and drizzle     09d
    314: ("🌦️", "🌧️"),  # 314 Drizzle heavy shower rain and drizzle     09d
    321: ("🌦️", "🌧️"),  # 321 Drizzle shower drizzle     09d
    #  Group 5xx: Rain
    500: ("🌦️", "🌧️"),  # 500     Rain     light rain     10d
    501: ("🌧️", "🌧️"),  # 501     Rain     moderate rain     10d
    502: ("🌧️", "🌧️"),  # 502     Rain     heavy intensity rain     10d
    503: ("🌧️", "🌧️"),  # 503     Rain     very heavy rain     10d
    504: ("🌧️", "🌧️"),  # 504     Rain     extreme rain     10d
    511: ("🌨️", "🌨️"),  # 511     Rain     freezing rain     13d
    520: ("🌦️", "🌧️"),  # 520     Rain     light intensity shower rain     09d
    521: ("🌧️", "🌧️"),  # 521     Rain     shower rain     09d
    522: ("🌧️", "🌧️"),  # 522     Rain     heavy intensity shower rain     09d
    531: ("🌧️", "🌧️"),  # 531     Rain     ragged shower rain     09d
    #  Group 6xx: Snow
    600: ("🌨️", "🌨️"),  # 600 Snow light snow 13d
    601: ("🌨️", "🌨️"),  # 601 Snow Snow 13d
    602: ("❄️", "❄️"),  # 602 Snow Heavy snow     13d
    611: ("🌨️", "🌨️"),  # 611 Snow Sleet 13d
    612: ("🌨️", "🌨️"),  # 612 Snow Light shower sleet 13d
    613: ("🌨️", "🌨️"),  # 613 Snow Shower sleet 13d
    615: ("🌨️", "🌨️"),  # 615 Snow Light rain and snow 13d
    616: ("🌨️", "🌨️"),  # 616 Snow Rain and snow 13d
    620: ("🌨️", "🌨️"),  # 620 Snow Light shower snow 13d
    621: ("🌨️", "🌨️"),  # 621 Snow Shower snow 13d
    622: ("❄️", "❄️"),  # 622 Snow Heavy shower snow 13d
    #  Group 7xx: Atmosphere
    701: ("🌫️", "🌫️"),  # 701 Mist     mist     50d
    711: ("💨", "💨"),  # 711 Smoke    Smoke  50d
    721: ("🌫️", "🌫️"),  # 721 Haze     Haze      50d
    731: ("💨", "💨"),  # 731 Dust     sand/dust whirls  50d
    741: ("🌫️", "🌫️"),  # 741 Fog      fog      50d
    751: ("💨", "💨"),  # 751 sand     sand      50d
    761: ("💨", "💨"),  # 761 Dust     dust      50d
    762: ("🌋", "🌋"),  # 762 Ash      volcanic  ash   50d
    771: ("💨", "💨"),  # 771 Squall   squalls   50d
    781: ("🌪️", "🌪️"),  # 781 Tornado  tornado   50d
    #  Group 800: Clear
    800: ("☀️", "🌙"),  # 800 Clear clear sky 01d
    #  Group 80x: Clouds
    801: ("🌤️", "☁️"),  # 801 Clouds few clouds: 11-25%     02d
    802: ("⛅", "☁️"),  # 802 Clouds scattered clouds: 25-50%     03d
    803: ("🌥️", "☁️"),  # 803 Clouds broken clouds: 51-84%     04d
    804: ("☁️", "☁️"),  # 804 Clouds overcast clouds: 85-100%     04d
}

_NERD_FONT_ICON_TRANSLATION_TABLE = {
    "01d": ("\ue30d", 2),  # clear sky day
    "01n": ("\ue32b", 2),  # clear sky night
    "02d": ("\ue30c", 2),  # few clouds day
    "02n": ("\ue37b", 2),  # few clouds night
    "03d": ("\ue302", 2),  # scattered clouds day
    "03n": ("\ue32e", 2),  # scattered clouds night
    "04d": ("\ue33d", 2),  # broken clouds day
    "04n": ("\ue33d", 2),  # broken clouds night
    "09d": ("\ue318", 2),  # shower rain day
    "09n": ("\ue318", 2),  # shower rain night
    "10d": ("\ue308", 2),  # rain day
    "10n": ("\ue333", 2),  # rain night
    "11d": ("\ue30f", 2),  # thunderstorm day
    "11n": ("\ue338", 2),  # thunderstorm night
    "13d": ("\ue30a", 2),  # snow day
    "13n": ("\ue335", 2),  # snow night
    "50d": ("\ue303", 2),  # mist day
    "50n": ("\ue346", 2),  # mist night
}

_NERD_FONT_WEATHER_GROUP_ICONS = {
    #  Group 2xx: Thunderstorm (11d/n)
    200: ("\ue30e", "\ue329"),  # 200 Thunderstorm thunderstorm with light rain
    201: ("\ue30e", "\ue329"),  # 201 Thunderstorm thunderstorm with rain
    202: ("\ue30f", "\ue32a"),  # 202 Thunderstorm thunderstorm with heavy rain
    210: ("\ue305", "\ue322"),  # 210 Thunderstorm light thunderstorm
    211: ("\ue305", "\ue322"),  # 211 Thunderstorm thunderstorm
    212: ("\ue305", "\ue322"),  # 212 Thunderstorm heavy thunderstorm
    221: ("\ue305", "\ue322"),  # 221 Thunderstorm ragged thunderstorm
    230: ("\ue306", "\ue364"),  # 230 Thunderstorm thunderstorm with light drizzle
    231: ("\ue306", "\ue364"),  # 231 Thunderstorm thunderstorm with drizzle
    232: ("\ue306", "\ue364"),  # 232 Thunderstorm thunderstorm with heavy drizzle
    #  Group 3xx: Drizzle
    300: ("\ue30b", "\ue336"),  # 300 Drizzle light intensity drizzle     09d
    301: ("\ue30b", "\ue336"),  # 301 Drizzle drizzle     09d
    302: ("\ue30b", "\ue336"),  # 302 Drizzle heavy intensity drizzle     09d
    310: ("\ue30b", "\ue336"),  # 310 Drizzle light intensity drizzle rain     09d
    311: ("\ue30b", "\ue336"),  # 311 Drizzle drizzle rain     09d
    312: ("\ue30b", "\ue336"),  # 312 Drizzle heavy intensity drizzle rain     09d
    313: ("\ue30b", "\ue336"),  # 313 Drizzle shower rain and drizzle     09d
    314: ("\ue30b", "\ue336"),  # 314 Drizzle heavy shower rain and drizzle     09d
    321: ("\ue30b", "\ue336"),  # 321 Drizzle shower drizzle     09d
    #  Group 5xx: Rain
    500: ("\ue30b", "\ue336"),  # 500     Rain     light rain     10d
    501: ("\ue309", "\ue326"),  # 501     Rain     moderate rain     10d
    502: ("\ue308", "\ue333"),  # 502     Rain     heavy intensity rain     10d
    503: ("\ue308", "\ue333"),  # 503     Rain     very heavy rain     10d
    504: ("\ue307", "\ue324"),  # 504     Rain     extreme rain     10d
    511: ("\ue30a", "\ue327"),  # 511     Rain     freezing rain     13d
    520: ("\ue309", "\ue326"),  # 520     Rain     light intensity shower rain     09d
    521: ("\ue309", "\ue326"),  # 521     Rain     shower rain     09d
    522: ("\ue307", "\ue324"),  # 522     Rain     heavy intensity shower rain     09d
    531: ("\ue306", "\ue3ac"),  # 531     Rain     ragged shower rain     09d
    #  Group 6xx: Snow
    600: ("\ue30a", "\ue327"),  # 600 Snow light snow 13d
    601: ("\ue30a", "\ue327"),  # 601 Snow Snow 13d
    602: ("\ue30a", "\ue327"),  # 602 Snow Heavy snow     13d
    611: ("\ue3aa", "\ue3ac"),  # 611 Snow Sleet 13d
    612: ("\ue3aa", "\ue3ac"),  # 612 Snow Light shower sleet 13d
    613: ("\ue3aa", "\ue3ac"),  # 613 Snow Shower sleet 13d
    615: ("\ue30a", "\ue327"),  # 615 Snow Light rain and snow 13d
    616: ("\ue30a", "\ue327"),  # 616 Snow Rain and snow 13d
    620: ("\ue30a", "\ue327"),  # 620 Snow Light shower snow 13d
    621: ("\ue30a", "\ue327"),  # 621 Snow Shower snow 13d
    622: ("\ue30a", "\ue327"),  # 622 Snow Heavy shower snow 13d
    #  Group 7xx: Atmosphere
    701: ("\ue303", "\ue346"),  # 701 Mist     mist     50d
    711: ("\ue35c", "\ue35c"),  # 711 Smoke    Smoke  50d
    721: ("\ue3ae", "\ue346"),  # 721 Haze     Haze      50d
    731: ("\ue35d", "\ue35d"),  # 731 Dust     sand/dust whirls  50d
    741: ("\ue313", "\ue313"),  # 741 Fog      fog      50d
    751: ("\ue37a", "\ue37a"),  # 751 sand     sand      50d
    761: ("\ue35d", "\ue35d"),  # 761 Dust     dust      50d
    762: ("\ue3c0", "\ue3c0"),  # 762 Ash      volcanic  ash   50d
    771: ("\ue34b", "\ue34b"),  # 771 Squall   squalls   50d
    781: ("\ue351", "\ue351"),  # 781 Tornado  tornado   50d
    #  Group 800: Clear
    800: ("\ue30d", "\ue370"),  # 800 Clear clear sky 01d
    #  Group 80x: Clouds
    801: ("\ue30c", "\ue379"),  # 801 Clouds few clouds: 11-25%     02d
    802: ("\ue30c", "\ue379"),  # 802 Clouds scattered clouds: 25-50%     03d
    803: ("\ue302", "\ue37e"),  # 803 Clouds broken clouds: 51-84%     04d
    804: ("\ue312", "\ue312"),  # 804 Clouds overcast clouds: 85-100%     04d
}

_UNICODE_ICON_TRANSLATION_TABLE = {
    "01d": ("☀", 2),
    "01n": ("☾", 2),
    "02d": ("☀", 2),
    "02n": ("☾", 2),
    "03d": ("☁", 2),
    "03n": ("☁", 2),
    "04d": ("☁", 2),
    "04n": ("☁", 2),
    "09d": ("☂", 2),
    "09n": ("☂", 2),
    "10d": ("☂", 2),
    "10n": ("☂", 2),
    "11d": ("ϟ", 2),
    "11n": ("ϟ", 2),
    "13d": ("❄", 2),
    "13n": ("❄", 2),
    "50d": ("≡", 2),
    "50n": ("≡", 2),
}

# Only symbols with text presentation by default
_UNICODE_WEATHER_GROUP_ICONS = {
    200: ("ϟ", "ϟ"),
    201: ("ϟ", "ϟ"),
    202: ("ϟ", "ϟ"),
    210: ("ϟ", "ϟ"),
    211: ("ϟ", "ϟ"),
    212: ("ϟ", "ϟ"),
    221: ("ϟ", "ϟ"),
    230: ("ϟ", "ϟ"),
    231: ("ϟ", "ϟ"),
    232: ("ϟ", "ϟ"),
    300: ("☂", "☂"),
    301: ("☂", "☂"),
    302: ("☂", "☂"),
    310: ("☂", "☂"),
    311: ("☂", "☂"),
    312: ("☂", "☂"),
    313: ("☂", "☂"),
    314: ("☂", "☂"),
    321: ("☂", "☂"),
    500: ("☂", "☂"),
    501: ("☂", "☂"),
    502: ("☂", "☂"),
    503: ("☂", "☂"),
    504: ("☂", "☂"),
    511: ("❄", "❄"),
    520: ("☂", "☂"),
    521: ("☂", "☂"),
    522: ("☂", "☂"),
    531: ("☂", "☂"),
    600: ("❄", "❄"),
    601: ("❄", "❄"),
    602: ("❄", "❄"),
    611: ("❄", "❄"),
    612: ("❄", "❄"),
    613: ("❄", "❄"),
    615: ("❄", "❄"),
    616: ("❄", "❄"),
    620: ("❄", "❄"),
    621: ("❄", "❄"),
    622: ("❄", "❄"),
    701: ("≡", "≡"),
    711: ("≋", "≋"),
    721: ("≡", "≡"),
    731: ("≋", "≋"),
    741: ("≡", "≡"),
    751: ("≋", "≋"),
    761: ("≋", "≋"),
    762: ("▲", "▲"),
    771: ("≋", "≋"),
    781: ("≋", "≋"),
    800: ("☀", "☾"),
    801: ("☀", "☾"),
    802: ("☁", "☁"),
    803: ("☁", "☁"),
    804: ("☁", "☁"),
}

_ICON_SETS = {
    # name: (icon table, weather ID table, (day, night) icons by cloud cover)
    "emoji": (
        _EMOJI_ICON_TRANSLATION_TABLE,
        _EMOJI_WEATHER_GROUP_ICONS,
        (("🌤️", "☁️"), ("⛅", "☁️"), ("☁️", "☁️")),
    ),
    "unicode": (
        _UNICODE_ICON_TRANSLATION_TABLE,
        _UNICODE_WEATHER_GROUP_ICONS,
        (("☀", "☾"), ("☁", "☁"), ("☁", "☁")),
    ),
    "nerd_font": (
        _NERD_FONT_ICON_TRANSLATION_TABLE,
        _NERD_FONT_WEATHER_GROUP_ICONS,
        (("\ue30c", "\ue379"), ("\ue302", "\ue37e"), ("\ue312", "\ue312")),
    ),
}


def getConditionIcon(icon, weather_id, clouds, icon_set="emoji"):
    translation_table, group_icons, cloud_icons = _ICON_SETS[icon_set]
    daytime = icon[-1] == "d"
    try:
        # We only have 3 cloud icons, divide the cloud pct in 3 instead of
        # using the 4 indications
        if weather_id in (801, 802, 803, 804):
            if clouds < 33:
                pair = cloud_icons[0]
            elif clouds < 66:
                pair = cloud_icons[1]
            else:
                pair = cloud_icons[2]
        else:
            pair = group_icons[weather_id]
        result = pair[0] if daytime else pair[1]
        return result.strip().ljust(2)
    except KeyError:
        pass
    try:
        result, width = translation_table[icon]
        return result.ljust(width)
    except KeyError:
        return icon
