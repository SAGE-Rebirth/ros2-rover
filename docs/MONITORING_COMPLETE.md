# 🎯 Complete Monitoring Setup - No External Tools

## ✅ What You Now Have

**Everything Containerized** - No scripts, no external dependencies, no headaches!

```
┌──────────────────────────────────────────────────────┐
│         Docker Compose Monitoring Stack              │
├──────────────────────────────────────────────────────┤
│                                                      │
│  ROS2 Services:                                     │
│  ├─ ros2_core (ROS2 + PyTorch + ML stack)          │
│  ├─ rosbridge_server (WebSocket API)                │
│  └─ jupyter_lab (ML development)                    │
│                                                      │
│  Monitoring (Prometheus + Grafana):                 │
│  ├─ prometheus:9090 (Metrics database)              │
│  ├─ grafana:3000 (Dashboards & visualization)       │
│  ├─ cadvisor:8080 (Container metrics)               │
│  └─ node-exporter:9100 (System metrics)             │
│                                                      │
└──────────────────────────────────────────────────────┘
```

---

## 🚀 Getting Started

### 1. Start Everything
```bash
docker compose up -d
```

All services start automatically:
- ROS2 infrastructure ✅
- Prometheus metrics collection ✅
- Grafana dashboards ✅
- Container monitoring ✅
- System monitoring ✅

### 2. Open Grafana Dashboard
```
http://localhost:3000
```

**Login Credentials:**
- Username: `admin`
- Password: `admin`

### 3. View Monitoring Dashboard
1. Click **Dashboards** (left menu)
2. Select **"ROS2 ML Stack Monitoring"**
3. Watch real-time metrics streaming in

### 4. Access Prometheus (Optional)
```
http://localhost:9090
```

Query metrics directly or debug data collection

---

## 📊 What Gets Monitored Automatically

### System Metrics (Host Mac)
✅ CPU usage (%)
✅ Memory usage (%, GB)
✅ Disk usage (read/write)
✅ Network traffic (RX/TX bytes)

### Container Metrics (All Services)
✅ ros2_core
  - Memory consumption
  - CPU usage
  - Network I/O
  - Uptime

✅ rosbridge_server
  - Memory consumption
  - CPU usage
  - Network I/O

✅ jupyter_lab (if running)
  - Memory consumption
  - CPU usage
  - Network I/O

---

## 🎛️ Service Ports

| Service | Port | Access | Purpose |
|---------|------|--------|---------|
| **Grafana** | 3000 | http://localhost:3000 | Dashboards |
| **Prometheus** | 9090 | http://localhost:9090 | Metrics queries |
| **cAdvisor** | 8080 | http://localhost:8080 | Container metrics |
| **Node Exporter** | 9100 | localhost:9100 | System metrics |
| **ROS Bridge** | 9090* | ws://localhost:9090 | ROS API |
| **JupyterLab** | 8888 | http://localhost:8888 | ML dev |

---

## 📈 Pre-built Dashboard Includes

Your dashboard automatically shows:

1. **System Memory Usage** - Real-time memory graph
2. **CPU Usage** - Current CPU percentage gauge
3. **Container Memory Usage** - Memory per container
4. **Container CPU Usage** - CPU per container
5. **Network I/O** - Network traffic per container

All update every 10 seconds automatically!

---

## 🔍 Query Metrics Directly in Prometheus

### CPU Usage (%)
```
100 - (avg by (instance) (irate(node_cpu_seconds_total{mode="idle"}[5m])) * 100)
```

### Memory Usage (%)
```
(1 - (node_memory_MemAvailable_bytes / node_memory_MemTotal_bytes)) * 100
```

### ros2_core Memory (GB)
```
container_memory_usage_bytes{container_label_name="ros2_core"} / 1024 / 1024 / 1024
```

### ros2_core CPU Rate (%)
```
rate(container_cpu_usage_seconds_total{container_label_name="ros2_core"}[5m]) * 100
```

### Network RX/TX (bytes/sec)
```
rate(container_network_receive_bytes_total{container_label_name="ros2_core"}[5m])
rate(container_network_transmit_bytes_total{container_label_name="ros2_core"}[5m])
```

---

## 🎨 Create Custom Dashboards

### In Grafana:
1. Click **"+"** → **"Dashboard"**
2. Click **"Add new panel"**
3. Select **"Prometheus"** as datasource
4. Paste any query above
5. Customize title, legend, thresholds
6. **Save**

---

## 🚨 Set Up Alerts

### Create Alert When CPU > 80%:

1. Go to **Alerting** → **Alert Rules**
2. Click **"New Alert Rule"**
3. Set condition:
   ```
   when: CPU > 80%
   for: 5 minutes
   ```
4. Add notification channel (email/Slack)
5. **Save**

Now you get alerts automatically!

---

## 💾 Data Persistence

All monitoring data stored in:
- `monitoring/prometheus_data/` (30 days history)
- `monitoring/grafana_data/` (dashboards, settings)

If containers restart, all data is preserved!

---

## 🔧 Customization

### Change Prometheus Scrape Interval
Edit `monitoring/prometheus.yml`:
```yaml
global:
  scrape_interval: 15s    # Change this
```

### Change Data Retention
Edit `monitoring/prometheus.yml`:
```yaml
command:
  - '--storage.tsdb.retention.time=30d'   # Change this
```

### Add Custom Metrics
Edit `monitoring/prometheus.yml` and add new scrape jobs

---

## 🛠️ Troubleshooting

### Grafana won't load
```bash
# Check logs
docker logs grafana

# Restart
docker compose restart grafana
```

### No metrics in dashboard
```bash
# Check Prometheus targets
http://localhost:9090/targets
# Should all be GREEN/UP

# Check cAdvisor
http://localhost:8080/metrics
```

### High memory in containers
```bash
# Increase memory in .env
CONTAINER_MEMORY=6G

# Restart
docker compose down
docker compose up -d
```

---

## 📋 File Structure

```
monitoring/
├── prometheus.yml              # Prometheus config
├── prometheus_data/            # Prometheus database
├── grafana_data/              # Grafana settings
└── grafana/
    └── provisioning/
        ├── datasources/
        │   └── prometheus.yml  # Auto-configure Prometheus
        └── dashboards/
            ├── dashboards.yml  # Dashboard provider
            └── ros2-dashboard.json  # Pre-built dashboard
```

---

## 🎯 Common Workflows

### Monitor while running ML training:
1. Open http://localhost:3000
2. Watch memory & CPU in real-time
3. See if PyTorch is saturating CPU
4. Identify bottlenecks

### Detect memory leaks:
1. Look at "Container Memory Usage" panel
2. If steadily increasing → memory leak
3. Create alert for threshold

### Track resource trends:
1. Select 24hr or 7-day time range
2. Analyze patterns
3. Plan capacity scaling

---

## ✨ Why This is Better

✅ **No external tools** - Everything in Docker
✅ **No Python scripts** - No dependencies to manage
✅ **No bash scripting** - No complexity
✅ **Industry standard** - Prometheus + Grafana = production grade
✅ **Persistent** - Data survives container restarts
✅ **Scalable** - Can add more exporters easily
✅ **Professional** - Beautiful, shareable dashboards
✅ **Alerting** - Built-in alerting & notifications
✅ **Query language** - Powerful PromQL for advanced analysis

---

## 🚀 Next Steps

1. ✅ Start stack: `docker compose up -d`
2. ✅ Open Grafana: http://localhost:3000
3. ✅ View dashboard: ROS2 ML Stack Monitoring
4. ✅ Run workloads and watch metrics update live
5. ✅ Create alerts for your thresholds
6. ✅ Add custom panels for your metrics

---

## 📚 Additional Resources

- **Prometheus Docs**: https://prometheus.io/docs/
- **Grafana Docs**: https://grafana.com/docs/grafana/latest/
- **cAdvisor**: https://github.com/google/cadvisor
- **Node Exporter**: https://github.com/prometheus/node_exporter

---

**Status**: ✅ Production Ready
**Everything Inside Containers**: ✅ Yes
**External Dependencies**: ✅ Zero
**Hassle Factor**: ✅ None!

Last Updated: March 2024
