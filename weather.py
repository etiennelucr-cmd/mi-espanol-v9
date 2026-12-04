import json, urllib.request
import streamlit as st

@st.cache_data(ttl=900, show_spinner=False)
def paris_weather():
    url='https://api.open-meteo.com/v1/forecast?latitude=48.8566&longitude=2.3522&current=temperature_2m,weather_code&timezone=Europe%2FParis'
    try:
        with urllib.request.urlopen(url,timeout=4) as response:
            data=json.load(response)['current']
        c=data['weather_code']
        icon,label= ('☀️','Dégagé') if c==0 else ('⛅','Nuageux') if c<=3 else ('🌫️','Brouillard') if c<=48 else ('🌧️','Pluie') if c<=67 or 80<=c<=82 else ('❄️','Neige') if c<=86 else ('⛈️','Orage')
        return f'{icon} {data["temperature_2m"]:.0f} °C · {label}',data['time']
    except Exception:
        return 'Météo indisponible',None
