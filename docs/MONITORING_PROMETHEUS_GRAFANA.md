# ROS2 + ML Stack Monitoring with Prometheus & Grafana

## 🎯 Complete Monitoring Stack (Everything in Docker)

### Services Included:

1. **Prometheus** - Metrics collection & storage
   - Port: 9090
   - URL: http://localhost:9090
   - Access: Query metrics, view targets

2. **Grafana** - Visualization & dashboards
   - Port: 3000
   - URL: http://localhost:3000
   - Default: admin/admin

3. **cAdvisor** - Docker container metrics
   - Port: 8080
   - Collects CPU, memory, disk, network from all containers

4. **Node Exporter** - Host system metrics
   - Port: 9100
   - Collects CPU, memory, disk, network from Mac host

---

## 🚀 Quick Start

### 1. Start All Services
```bash
docker compose up -d
```

### 2. Access Grafana Dashboard
```
http://localhost:3000
Username: admin
Password: admin
```

### 3. View Available Dashboards
- Go to: Dashboards → Browse
- Select: "ROS2 ML Stack Monitoring"

### 4. Access Prometheus
```
http://localhost:9090
```

---

## 📊 What Gets Monitored

### System Metrics (from Node Exporter)
- **CPU Usage** - Total CPU percentage
- **Memory** - Used/Available/Total
- **Disk** - Read/Write operations, Usage
- **Network** - RX/TX bytes

### Container Metrics (from cAdvisor)
- **ros2_core**
  - Memory usage
  - CPU usage
  - Network I/O
  - Disk I/O

- **rosbridge_server**
  - Memory usage
  - CPU usage
  - Network I/O

- **jupyter_lab**
  - Memory usage
  - CPU usage
  - Network I/O

---

## 🔍 How to Use Grafana

### View Pre-built Dashboard
1. Open http://localhost:3000
2. Go to Dashboards → Browse
3. Click "ROS2 ML Stack Monitoring"
4. View real-time metrics

### Create Custom Dashboard
1. Click "+" → Dashboard
2. Click "Add a new panel"
3. Select Prometheus as datasource
4. Write queries like:
   ```
   container_memory_usage_bytes{container_label_name="ros2_core"}
   rate(container_cpu_usage_seconds_total{container_label_name="ros2_core"}[5m])
   ```

### Set Up Alerts
1. Go to Alerting → Alert Rules
2. Create new alert (e.g., when CPU > 80%)
3. Notifications to email/webhook

---

## 📈 Useful Prometheus Queries

### CPU Usage (%)
```
100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

### Memory Usage (%)
```
(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100
```

### Container Memory (GB)
```
container_memory_usage_bytes{container_label_name="ros2_core"} / 1024 / 1024 / 1024
```

### Container CPU Rate (%)
```
rate(container_cpu_usage_seconds_total{container_label_name="ros2_core"}[5m]) * 100
```

### Network RX (bytes/sec)
```
rate(container_network_receive_bytes_total{container_label_name="ros2_core"}[5m])
```

### Network TX (bytes/sec)
```
rate(container_network_transmit_bytes_total{container_label_name="ros2_core"}[5m])
```

---

## 🔧 Configuration Files

### Prometheus (`monitoring/prometheus.yml`)
- Scrape interval: 15 seconds
- Data retention: 30 days
- Scrapes metrics from:
  - Node Exporter (host system)
  - cAdvisor (containers)

### Grafana (`monitoring/grafana/provisioning/`)
- Pre-configured Prometheus datasource
- Auto-imported dashboard on startup
- Persistent data storage

---

## 🎛️ Ports Reference

| Service | Port | URL | Purpose |
|---------|------|-----|---------|
| Grafana | 3000 | http://localhost:3000 | Dashboards & visualization |
| Prometheus | 9090 | http://localhost:9090 | Metrics queries |
| cAdvisor | 8080 | http://localhost:8080 | Container metrics API |
| Node Exporter | 9100 | http://localhost:9100 | Host system metrics |
| ROS Bridge | 9090* | ws://localhost:9090 | ROS Web API |
| JupyterLab | 8888 | http://localhost:8888 | ML development |

*ROS Bridge uses host network, so port 9090 may have different access

---

## 📋 Included Dashboard Panels

1. **System Memory Usage** - Line chart of memory over time
2. **CPU Usage** - Gauge showing current CPU %
3. **Container Memory Usage** - Stacked line chart
4. **Container CPU Usage** - Line chart with per-container breakdown
5. **Network I/O** - Combined RX/TX bytes per second

---

## 🔄 Data Persistence

All monitoring data is persisted in:
- `monitoring/prometheus_data/` - Prometheus TSDB (30 days)
- `monitoring/grafana_data/` - Grafana dashboards & settings

### Backup & Restore
```bash
# Backup
docker compose down
tar -czf monitoring-backup.tar.gz monitoring/

# Restore
tar -xzf monitoring-backup.tar.gz
docker compose up -d
```

---

## 🚨 Alerts & Notifications

### Set Up Email Alerts
1. In Grafana, go to Alerting → Notification Channels
2. Add Email channel
3. Create alert rule with email notification

### Common Alert Rules
- CPU > 80% for 5 minutes
- Memory > 90% for 5 minutes
- Container down/restarting
- High network I/O

---

## 🛠️ Troubleshooting

### Grafana not loading dashboards
```bash
# Check Grafana logs
docker logs grafana
```

### No metrics appearing
```bash
# Check Prometheus targets
http://localhost:9090/targets

# Should see:
# - node-exporter: UP
# - cadvisor: UP
```

### cAdvisor permission denied
```bash
# Already fixed in docker-compose with privileged: true
# If still issues, restart:
docker compose restart cadvisor
```

---

## 📊 Monitoring workflow

```
┌─────────────────┐
│  Host System    │
│  (Node Exporter)│
└────────┬────────┘
         │
┌────────┴────────┐
│ Prometheus      │
│ (Time Series DB)│
└────────┬────────┘
         │
┌────────┴────────┐
│ Grafana         │
│ (Dashboards)    │
└─────────────────┘
```

---

## 🎯 Next Steps

1. ✅ **Start stack**: `docker compose up -d`
2. ✅ **Open Grafana**: http://localhost:3000
3. ✅ **View dashboard**: Dashboards → ROS2 ML Stack Monitoring
4. ✅ **Create alerts**: Set up email/Slack notifications
5. ✅ **Add custom panels**: Build queries for your metrics

---

**Everything runs in Docker. No external tools needed!**

Last Updated: March 2024
Versions: Prometheus latest, Grafana latest
Status: ✅ Production Ready
