CREATE TABLE server_metrics (
server_id VARCHAR(50),
hostname VARCHAR(100),
server_location VARCHAR(100),
os_type VARCHAR(100),

cpu_utilization FLOAT,
memory_usage FLOAT,
disk_io FLOAT,

network_in FLOAT,
network_out FLOAT,

uptime FLOAT,
downtime FLOAT,

cpu_status VARCHAR(20),
memory_status VARCHAR(20),
server_health VARCHAR(20),

admin_email VARCHAR(150),
admin_phone VARCHAR(50),
ip_address VARCHAR(50),

log_timestamp DATETIME
);
