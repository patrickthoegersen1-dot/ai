# Green AI Gardener 🌱

Green AI Gardener er et professionelt AI-system til overvågning og pasning af planter og grøntsager i et smart hjem. Version 1 fokuserer på plantedatabase, simulerede sensorer, automatisk vandingslogik, en regelbaseret AI-planteassistent og MQTT/Home Assistant-klargøring.

## Funktioner i version 1

- Gem planter med navn, type, placering, vandbehov, lysbehov, måltemperatur, minimum jordfugtighed, vandingsinterval, sidste vanding, sidste gødning og sundhedsstatus.
- Simuler jordfugtighed, temperatur og lys, så systemet kan testes uden fysisk hardware.
- Evaluer vandingsbehov og start en simuleret pumpe, når jordfugtigheden er under plantens grænse.
- Gem automatiske vandingshændelser i databasen.
- Giv AI-råd om planteproblemer ud fra symptomer og sensorværdier.
- Publicer sensorværdier og Home Assistant discovery-konfiguration via MQTT.

## Projektstruktur

```text
green_ai_gardener/
├── app/                # FastAPI, konfiguration og database
├── plants/             # Plante-Pydantic-modeller og CRUD-service
├── sensors/            # Simulatorer for fugt, temperatur og lys
├── watering/           # Pumpe-controller og vandingsbeslutninger
├── ai/                 # Planteanalyse og anbefalinger
├── home_assistant/     # MQTT/Home Assistant integration
├── dashboard/          # Plads til fremtidigt dashboard
└── tests/              # Pytest-testpakke
```

## Kom godt i gang

### Lokalt med Python 3.12

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn green_ai_gardener.app.main:app --reload
```

API'et kører på <http://127.0.0.1:8000>, og OpenAPI-dokumentation findes på <http://127.0.0.1:8000/docs>.

### Med Docker Compose

```bash
docker compose up --build
```

Dette starter FastAPI og en Mosquitto MQTT-broker.

## Eksempel: opret en tomatplante

```bash
curl -X POST http://127.0.0.1:8000/plants \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Tomat",
    "plant_type": "Grøntsag",
    "location": "Drivhus",
    "water_need": "Middel",
    "light_need": "Højt",
    "target_temperature_c": 22,
    "moisture_minimum_percent": 40,
    "watering_interval_days": 2,
    "health_status": "sund"
  }'
```

## Faseoversigt

1. **Projektstruktur:** Python-pakker, Dockerfile, Compose og MQTT-konfiguration er oprettet.
2. **Database:** SQLAlchemy-modeller gemmer planter og vandingshændelser i SQLite som standard.
3. **Plantemodel:** Pydantic-modeller validerer API-input og -output.
4. **Sensor-simulator:** Fugt, temperatur og lys kan læses uden hardware.
5. **Vandingslogik:** Lav jordfugtighed udløser advarsel, simuleret pumpe og databasehændelse.
6. **Test:** Pytest dækker planteoprettelse, sensorer, vandingsbeslutninger og AI-råd.

## Næste trin

- Udskift simulatorer med rigtige MQTT-sensorer.
- Tilføj brugerstyring og flere haver/rum.
- Byg dashboard i `dashboard/`.
- Tilføj PostgreSQL-service og migrations med Alembic.
- Udvid AI-assistenten med planteprofiler og historiske sensortrends.
