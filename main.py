import csv
import os
from fastapi import FastAPI, HTTPException, Query

app = FastAPI()


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH_METRICS = os.path.join(BASE_DIR, "analytics_metrics.csv")

@app.get("/daily_stats")
def get_daily_stats(date: str = Query(..., description="Fecha en formato YYYY-MM-DD")):
    """
    Consultar las métricas agregadas por fecha desde el archivo CSV. 
    """
    total_users = 0
    total_searches = 0
    total_purchases = 0
    total_purchased_amount = 0
    found = False

    # Verificar si el archivo existe antes de intentar abrirlo
    if not os.path.exists(PATH_METRICS):
        raise HTTPException(
            status_code=500, 
            detail="Archivo de métricas no encontrado. Por favor, ejecuta el pipeline primero."
        )

    try:
    
        with open(PATH_METRICS, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["date"] == date:
                    found = True
                    total_users += 1
                    total_searches += int(row.get("total_searches", 0))
                    total_purchases += int(row.get("total_purchases", 0))
                    total_purchased_amount += float(row.get("total_purchased_amount", 0))

        if not found:
            raise HTTPException(
                status_code=404, 
                detail=f"No se encontraron datos para la fecha: {date}"
            )

        return {
            "date": date,
            "total_users": total_users,
            "total_searches": total_searches,
            "total_purchases": total_purchases,
            "total_purchased_amount": total_purchased_amount
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar los datos: {str(e)}")

# Para ejecutar: uvicorn main:app --reload