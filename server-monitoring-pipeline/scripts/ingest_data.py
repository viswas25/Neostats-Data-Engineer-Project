import pandas as pd
import pyodbc

df = pd.read_csv(r"C:\Users\KeerthanaAthyam\Downloads\server-monitoring-pipeline\data\Sample_Data_Ingestion.csv")

df.columns = df.columns.str.strip().str.lower()
df.columns = df.columns.str.replace(" ", "_")
df.columns = df.columns.str.replace("(", "")
df.columns = df.columns.str.replace(")", "")
df.columns = df.columns.str.replace("%", "")
df.columns = df.columns.str.replace("/", "_")
df.columns = df.columns.str.rstrip('_')
df['log_timestamp'] = pd.to_datetime(df['log_timestamp'], dayfirst=True, errors='coerce')
print(df.columns)

conn = pyodbc.connect(
"DRIVER={ODBC Driver 17 for SQL Server};"
"SERVER=DESKTOP-KEERTHA\\SQLEXPRESS;"
"DATABASE=NeoStats_viswas_DB;"
"Trusted_Connection=yes;"
)

cursor = conn.cursor()

for index, row in df.iterrows():
    cursor.execute("""
    INSERT INTO server_logs_raw
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """,
    row['server_id'],
    row['hostname'],
    row['ip_address'],
    row['os_type'],
    row['server_location'],
    row['cpu_utilization'],
    row['memory_usage'],
    row['disk_io'],
    row['network_traffic_in_mb_s'],
    row['network_traffic_out_mb_s'],
    row['uptime_hours'],
    row['downtime_hours'],
    row['admin_name'],
    row['admin_email'],
    row['admin_phone'],
    row['log_timestamp']
    )

conn.commit()
conn.close()

print("Data loaded successfully")