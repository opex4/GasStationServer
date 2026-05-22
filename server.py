from fastapi import FastAPI, Query
import uvicorn
import time
import math

app = FastAPI()

STATIONS = [
    {"id": 1, "name": "Лукойл №1", "fuelPrice": 50.5, "distance": 2.5, "availableFuels": ["АИ-95", "АИ-92", "ДТ"]},
    {"id": 2, "name": "Роснефть №2", "fuelPrice": 49.8, "distance": 5.0, "availableFuels": ["АИ-95", "АИ-92", "ДТ", "Газ"]},
    {"id": 3, "name": "Газпромнефть №3", "fuelPrice": 51.2, "distance": 1.0, "availableFuels": ["АИ-95", "АИ-98", "ДТ"]}
]

@app.get("/stations/filter")
async def get_station_ids(fuel_type: str):
    time.sleep(1.5)
    ids = [s["id"] for s in STATIONS if any(fuel_type.lower() in f.lower() for f in s["availableFuels"])]
    return {"stationIds": ids}

@app.get("/stations/best")
async def get_best_station(ids: str, fuel_amount: float, consumption: float):
    time.sleep(1.0)
    id_list = [int(x) for x in ids.split(",")]
    candidates = [s for s in STATIONS if s["id"] in id_list]
    
    if not candidates:
        return {"error": "Нет подходящих заправок"}
    
    best = None
    min_cost = float("inf")
    
    for station in candidates:
        fuel_cost = station["fuelPrice"] * fuel_amount
        trip_fuel = (station["distance"] * consumption) / 100
        trip_cost = trip_fuel * station["fuelPrice"]
        total = fuel_cost + trip_cost
        
        if total < min_cost:
            min_cost = total
            best = station
    
    return {
        "name": best["name"],
        "pricePerLiter": best["fuelPrice"],
        "distance": best["distance"],
        "tripCost": round(min_cost - (best["fuelPrice"] * fuel_amount), 2),
        "totalCost": round(min_cost, 2)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)