import pandas as pd
import pyodbc

conn = pyodbc.connect(
"DRIVER={ODBC Driver 17 for SQL Server};"
"SERVER=DESKTOP-KEERTHA\\SQLEXPRESS;"
"DATABASE=NeoStats_viswas_DB;"
"Trusted_Connection=yes;"
)

print("Connected to SQL Server")

query = "SELECT * FROM server_logs_raw"

df = pd.read_sql(query, conn)

print("Raw data loaded")
print(df.head())

print("Columns in dataset:")
print(df.columns)

print("Running data quality checks...")

df = df.drop_duplicates(subset=['server_id','log_timestamp'])

df.loc[df['cpu_utilization'] > 100, 'cpu_utilization'] = 100
df.loc[df['cpu_utilization'] < 0, 'cpu_utilization'] = 0

df.loc[df['memory_usage'] > 100, 'memory_usage'] = 100
df.loc[df['memory_usage'] < 0, 'memory_usage'] = 0

df.loc[df['network_in'] < 0, 'network_in'] = 0
df.loc[df['network_out'] < 0, 'network_out'] = 0

df['log_timestamp'] = pd.to_datetime(df['log_timestamp'], errors='coerce')
df = df.dropna(subset=['log_timestamp'])

print("Data quality checks completed")


df['admin_email'] = df['admin_email'].str.replace(r'.+@', '***@', regex=True)

df['admin_phone'] = df['admin_phone'].str.replace(r'\d(?=\d{2})', '*', regex=True)

df['ip_address'] = df['ip_address'].apply(
    lambda x: x.split('.')[0] + '.***.***.***'
)

print("PII fields masked")


df['cpu_status'] = df['cpu_utilization'].apply(
lambda x: 'Critical' if x > 80 else ('Warning' if x > 60 else 'Normal')
)

df['memory_status'] = df['memory_usage'].apply(
lambda x: 'Critical' if x > 80 else ('Warning' if x > 60 else 'Normal')
)

def calculate_health(row):

    if row['cpu_utilization'] > 80 or row['memory_usage'] > 80:
        return 'Unhealthy'

    elif row['cpu_utilization'] > 60 or row['memory_usage'] > 60:
        return 'Moderate'

    else:
        return 'Healthy'

df['server_health'] = df.apply(calculate_health, axis=1)

print("Transformation logic applied")

metrics_df = df[[
'server_id',
'hostname',
'server_location',
'os_type',

'cpu_utilization',
'memory_usage',
'disk_io',

'network_in',
'network_out',

'uptime',
'downtime',

'cpu_status',
'memory_status',
'server_health',

'admin_email',
'admin_phone',
'ip_address',

'log_timestamp'
]]

cursor = conn.cursor()

cursor.execute("TRUNCATE TABLE server_metrics")

for index, row in metrics_df.iterrows():

    cursor.execute("""
INSERT INTO server_metrics
(
server_id,
hostname,
server_location,
os_type,
cpu_utilization,
memory_usage,
disk_io,
network_in,
network_out,
uptime,
downtime,
cpu_status,
memory_status,
server_health,
admin_email,
admin_phone,
ip_address,
log_timestamp
)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""",
row['server_id'],
row['hostname'],
row['server_location'],
row['os_type'],

row['cpu_utilization'],
row['memory_usage'],
row['disk_io'],

row['network_in'],
row['network_out'],

row['uptime'],
row['downtime'],

row['cpu_status'],
row['memory_status'],
row['server_health'],

row['admin_email'],
row['admin_phone'],
row['ip_address'],

row['log_timestamp']
)

conn.commit()

print("Data successfully inserted into server_metrics")

conn.close()

print("Transformation pipeline completed")