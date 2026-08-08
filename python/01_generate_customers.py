import pandas as pd
from faker import Faker
import random

fake = Faker("es_CO")

CIUDADES = ["Bogota", "Medellin", "Cali",
            "Barranquilla", "Cartagena","Bucaramanga",
            "Pereira", "Manizales", "Ibague",
            "Santa Marta"]

Clientes = []

for i in range(1, 3001):
    nombre = fake.name()
    ciudad = random.choice(CIUDADES)
    monto_promedio = round(random.uniform(50000, 2000000), -3)
    fecha_apertura = fake.date_between(start_date="-5y", end_date="-30d")
    segmento_riesgo = random.choices(["Bajo", "Medio", "Alto"],
                                     weights=[0.75, 0.20, 0.05])[0]

    Clientes.append({
        "customer_id": i,
        "customer_name": nombre,
        "home_city": ciudad,
        "account_open_date": fecha_apertura,
        "avg_transaction_amount": monto_promedio,
        "risk_segment": segmento_riesgo
    })

df_clientes = pd.DataFrame(Clientes)
print(df_clientes)

df_clientes.to_csv("C:/Users/Antonio/Documents/15_ANALISIS_DD/01_Projects/bankguard-analytics/data/customers.csv", index=False)
print("Archivo guardado exitosamente")

