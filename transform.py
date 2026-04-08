import json
import re
import csv
from datetime import datetime
from collections import defaultdict
import logging
import os

# --- CONFIGURACIÓN DE RUTAS DINÁMICAS ---
# Detecta la carpeta actual del script
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Define las rutas uniendo la base con los nombres de archivo
PATH_INPUT = os.path.join(BASE_DIR, "events_december_2025.json")
PATH_OUTPUT = os.path.join(BASE_DIR, "analytics_metrics.csv")
PATH_LOGS = os.path.join(BASE_DIR, "etl_process.log")


logging.basicConfig(
    filename=PATH_LOGS,
    filemode='w',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)


def valid_time(timestamp):
    """Validar que el timestamp cumpla con el formato"""
    try:
        # datetime.fromisoformat maneja el estándar ISO8601
        datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        return True
    except (ValueError, TypeError, AttributeError):
        return False

def valid_phone(phone):
    """Validar un formato básico de teléfono."""
    if not phone:
        return False
    return bool(re.match(r'^\+?[1-9]\d{1,14}$', str(phone)))


def clean_event(raw_event):
    """
    Aplicar las reglas de validación y normalización.
    """
    # Rechazar si user_id falta o está vacío
    user_id = raw_event.get("user_id")
    if not user_id or str(user_id).strip() == "":
        return None

    # Validar timestamp ISO8601
    timestamp = raw_event.get("timestamp")
    if not valid_time(timestamp):
        return None

    # Normalizar evento y validar que sea 'search' o 'purchase_complete'
    event_type = str(raw_event.get("event", "")).lower()
    if event_type not in ["search", "purchase_complete"]:
        return None

    properties = raw_event.get("properties", {})
    cleaned_properties = {}
    
    # Asegurar campos exclusivos por tipo de evento
    if event_type == "purchase_complete":
        # Validar teléfono solo para compras
        phone = properties.get("phone")
        if not valid_phone(phone):
            return None
            
        cleaned_properties = {
            "amount": properties.get("amount", 0),
            "phone": phone,
            "payment_method": str(properties.get("payment_method", "unknown")).lower()
        }
    elif event_type == "search":
        cleaned_properties = {
            "origin": str(properties.get("origin", "")).lower(),
            "destination": str(properties.get("destination", "")).lower(),
            "date": properties.get("date")
        }

    return {
        "event": event_type,
        "user_id": str(user_id),
        "timestamp": timestamp,
        "properties": cleaned_properties
    }

# --- GENERACIÓN DE MÉTRICAS ANALÍTICAS ---

def generate_daily_metrics(valid_events, output_file=PATH_OUTPUT):
    """
    Genera la Master Table: date, user_id, searches, purchases, total_purchased_amount.
    """

    metrics = defaultdict(lambda: defaultdict(lambda: {
        "searches": 0, 
        "purchases": 0, 
        "total_purchased_amount": 0
    }))

    for event in valid_events:
        date_str = event["timestamp"][:10] # Formato YYYY-MM-DD
        user_id = event["user_id"]
        
        if event["event"] == "search":
            metrics[date_str][user_id]["searches"] += 1
        elif event["event"] == "purchase_complete":
            metrics[date_str][user_id]["purchases"] += 1
            amount = event.get("properties", {}).get("amount", 0)
            metrics[date_str][user_id]["total_purchased_amount"] += amount

    # Escribir a CSV
    headers = ["date", "user_id", "searches", "purchases", "total_purchased_amount"]
    with open(output_file, mode='w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        for date, users in metrics.items():
            for user_id, stats in users.items():
                row = {"date": date, "user_id": user_id}
                row.update(stats)
                writer.writerow(row)
    
    return output_file

# --- EJECUCIÓN DEL PIPELINE ---

if __name__ == "__main__":

    
    try:
        logging.info("Iniciando proceso ETL...")

        with open(PATH_INPUT, 'r') as f:
            raw_data = json.load(f)
        logging.info("Archivo JSON cargado exitosamente.")
        # Procesar y filtrar eventos
        valid_events = []
        for e in raw_data:
            cleaned = clean_event(e)
            if cleaned is not None:
                valid_events.append(cleaned)
        
        # Generar CSV final
        csv_path = generate_daily_metrics(valid_events)
        logging.info("La creacion de la Master Table fue creada correcta.")
        
        logging.info("--- Pipeline Exitoso ---")
        logging.info(f"Eventos válidos: {len(valid_events)}")
        logging.info(f"Archivo generado: {csv_path}")

    except FileNotFoundError:
        logging.info(f"Error: No se encontró el archivo '{PATH_INPUT}'.")
    except json.JSONDecodeError:
        logging.info(f"Error: El archivo '{PATH_INPUT}' no tiene un formato JSON válido.")