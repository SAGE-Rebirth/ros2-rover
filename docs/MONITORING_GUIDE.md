# 📊 Docker Container Metrics & Monitoring Guide

Complete guide for monitoring GPU, CPU, memory usage and live metrics while containers are running.

## 🚀 Quick Start - 3 Options

### Option 1: Live Terminal Dashboard (Recommended)
```bash
./monitor_live.sh
```
Shows real-time updates every 2 seconds with:
- Container status and resource usage
- Network connections
- ROS2 information
- PyTorch/ML status
- System information

**Perfect for:** Development, quick checks

### Option 2: Python Metrics Report
```bash
python3 monitor_metrics.py
```
One-time snapshot showing:
- Container resource usage
- Python memory usage
- Docker disk usage
- Top running processes
- Better formatted tables

**Perfect for:** Detailed analysis, scripts

### Option 3: Web Dashboard
```bash
# Install dependencies (first time only)
pip3 install flask flask-cors

# Start dashboard
python3 dashboard.py

# Open browser: http://localhost:5000
```
Real-time web interface with:
- Live metrics visualization
- Interactive charts
- Color-coded status
- Responsive design

**Perfect for:** Monitoring, presentations

---

## 📋 What Each Tool Shows

### CPU Metrics
- **Usage %**: Percentage of CPU cores in use
- Range: 0-400% (4 cores × 100%)
- Lower is better

### Memory Metrics
- **Memory Used**: Current RAM consumption (e.g., "256MB")
- **Memory %**: Percentage of container limit
- Shows `used/limit` format

### Network I/O
- **NetIO**: Network bytes in/out
- Format: `sent/received`
- Shows data transfer rate

### Disk Usage
- **Block I/O**: Disk read/write bytes
- Format: `read/written`
- Shows disk I/O activity

---

## 🔍 Detailed Metrics Explanation

### For ros2_core Container
```
CPU: 2-5%        # Usually low at idle
Memory: 600-800MB # PyTorch + ROS2 stack
State: healthy    # Running well
```

### For rosbridge_server
```
CPU: 0-1%        # Minimal - only processes WebSocket
Memory: 200-300MB # Just ROS Bridge middleware
State: running    # Always ready
```

### For jupyter_lab
```
CPU: 0-2%        # Low unless running code
Memory: 300-500MB # JupyterLab + dependencies
State: healthy    # Running on port 8888
```

---

## 🎯 Docker Stats Command Reference

### Built-in Docker monitoring (no script needed):

```bash
# Real-time stats (auto-updating)
docker stats

# Single snapshot
docker stats --no-stream

# Specific container
docker stats ros2_core

# Format: specific columns
docker stats --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}"
```

---

## 💻 Monitor Specific Container

```bash
# Watch ros2_core only
docker stats ros2_core

# Watch with custom format
docker stats --format "table {{.Container}}\t{{.MemUsage}}\t{{.MemPerc}}\t{{.CPUPerc}}" ros2_core
```

---

## 📊 Inside Container Monitoring

### Check GPU availability
```bash
docker compose exec ros2 python3 check_gpu.py
```

### Monitor inside container
```bash
docker compose exec ros2 bash
watch -n 1 free -h           # Memory every 1 second
watch -n 1 'top -b -n 1'     # CPU every 1 second
```

### PyTorch memory
```bash
docker compose exec ros2 python3 << 'EOF'
import psutil
import torch

# Get process info
p = psutil.Process()
print(f"Python Memory: {p.memory_info().rss / 1024 / 1024:.1f} MB")
print(f"PyTorch Version: {torch.__version__}")
print(f"Available CPUs: {torch.multiprocessing.cpu_count()}")

# Get system info
print(f"Total Memory: {psutil.virtual_memory().total / 1024 / 1024 / 1024:.1f} GB")
print(f"Available: {psutil.virtual_memory().available / 1024 / 1024 / 1024:.1f} GB")
EOF
```

---

## 🔬 Advanced Monitoring

### Log resource usage over time
```bash
# Log stats every 5 seconds for 60 seconds
for i in {1..12}; do
  echo "=== $(date '+%H:%M:%S') ===" >> metrics.log
  docker stats --no-stream >> metrics.log
  sleep 5
done

cat metrics.log
```

### Monitor during workload
```bash
# Terminal 1: Start monitoring
./monitor_live.sh

# Terminal 2: Run a workload
docker compose exec ros2 python3 << 'EOF'
import torch
import time

device = torch.device("cpu")
for i in range(10):
    x = torch.randn(10000, 10000, device=device)
    y = torch.randn(10000, 10000, device=device)
    z = torch.matmul(x, y)
    print(f"Iteration {i+1}: Complete")
    time.sleep(1)
EOF
```

### Check Docker system resources
```bash
# Disk usage
docker system df

# Detailed breakdown
docker system df --verbose

# Network info
docker network inspect ros2_network

# Container inspect
docker inspect ros2_core
```

---

## 🎯 Performance Benchmarks

### Idle (no workload)
```
ros2_core:       CPU 0.5%, Memory 650MB
rosbridge:       CPU 0.1%, Memory 250MB
jupyter_lab:     CPU 0.2%, Memory 400MB
Total:           CPU 0.8%, Memory 1.3GB
```

### Running PyTorch workload
```
ros2_core:       CPU 15-25%, Memory 900MB
rosbridge:       CPU 0.1%, Memory 250MB
jupyter_lab:     CPU 2-5%, Memory 500MB
Total:           CPU 18-30%, Memory 1.65GB
```

### Running complex ML model
```
ros2_core:       CPU 40-60%, Memory 1.2GB
rosbridge:       CPU 0.1%, Memory 250MB
jupyter_lab:     CPU 5-10%, Memory 600MB
Total:           CPU 45-70%, Memory 2.05GB
```

---

## 🚨 Warning Signs

| Metric | Normal | Warning | Critical |
|--------|--------|---------|----------|
| **CPU %** | <10% | 30-50% | >80% |
| **Memory** | <1GB | 2-3GB | >3.5GB |
| **Disk** | <50GB | 75-80GB | >90GB |
| **Network** | <1MB/s | 10-50MB/s | >100MB/s |

### If CPU is high:
```bash
# Check what's running
docker compose exec ros2 top -b -n 1

# Check processes
docker compose exec ros2 ps aux

# Kill resource hogs
docker compose restart ros2  # Full restart
```

### If memory is high:
```bash
# Check memory details
docker compose exec ros2 free -h

# Increase container memory
# Edit .env: CONTAINER_MEMORY=6G
docker compose down && docker compose up -d
```

### If disk is full:
```bash
# Clean up Docker
docker system prune -a --volumes

# See what's taking space
docker system df --verbose
```

---

## 📝 Monitoring Script Recipes

### Monitor and log to file
```bash
#!/bin/bash
LOG_FILE="container_metrics_$(date +%Y%m%d_%H%M%S).log"

while true; do
    {
        echo "=== $(date '+%Y-%m-%d %H:%M:%S') ==="
        docker stats --no-stream
        echo ""
    } >> $LOG_FILE
    sleep 5
done
```

### Alert on high usage
```bash
#!/bin/bash
while true; do
    CPU=$(docker stats --no-stream ros2_core --format "{{.CPUPerc}}" | tr -d '%')
    if (( $(echo "$CPU > 50" | bc -l) )); then
        echo "⚠️  High CPU usage: $CPU%"
    fi
    sleep 10
done
```

### Export metrics as CSV
```bash
#!/bin/bash
echo "timestamp,container,cpu,memory,mem_percent" > metrics.csv

for i in {1..60}; do
    docker stats --no-stream --format "{{.Container}},{{.CPUPerc}},{{.MemUsage}},{{.MemPerc}}" >> metrics.csv
    sleep 1
done
```

---

## 🔗 Integration with Monitoring Tools

### With Prometheus
```bash
# Add to docker-compose.yml
prometheus:
  image: prom/prometheus
  ports:
    - "9090:9090"
  volumes:
    - ./prometheus.yml:/etc/prometheus/prometheus.yml
```

### With Grafana
```bash
# Add to docker-compose.yml
grafana:
  image: grafana/grafana
  ports:
    - "3000:3000"
  environment:
    - GF_SECURITY_ADMIN_PASSWORD=admin
```

---

## 💾 Files & Tools

| File | Purpose | Usage |
|------|---------|-------|
| `monitor_live.sh` | Real-time terminal dashboard | `./monitor_live.sh` |
| `monitor_metrics.py` | One-time metrics snapshot | `python3 monitor_metrics.py` |
| `dashboard.py` | Web-based monitoring | `python3 dashboard.py` |
| `check_gpu.py` | GPU/device verification | `python3 check_gpu.py` |

---

## 🎓 Examples

### Monitor ros2_core while building package
```bash
# Terminal 1
./monitor_live.sh

# Terminal 2
docker compose exec ros2 bash -c "cd /workspace && colcon build"
```

### Monitor jupyter_lab while training model
```bash
# Terminal 1
docker stats jupyter_lab

# Terminal 2
docker compose exec jupyter_lab python3 train_model.py
```

### Monitor all containers during stress test
```bash
# Terminal 1
docker stats

# Terminal 2
docker compose exec ros2 python3 << 'EOF'
import torch
import time

print("Starting stress test...")
for i in range(30):
    x = torch.randn(5000, 5000)
    y = torch.randn(5000, 5000)
    z = torch.matmul(x, y)
    print(f"Batch {i+1}/30")
    time.sleep(0.5)
print("Done!")
EOF
```

---

## 🔧 Troubleshooting

### Metrics not showing
```bash
# Check if containers are running
docker compose ps

# Check Docker daemon
docker ps

# Restart containers
docker compose restart
```

### High memory not decreasing
```bash
# Force memory cleanup
docker compose down

# Check for volume issues
docker system df

# Clean up
docker system prune -a
```

### Slow dashboard
```bash
# Use lightweight option instead
./monitor_live.sh  # Faster than web dashboard

# Or check Docker daemon performance
docker system events
```

---

## ✅ Summary

**Quick monitoring:**
```bash
./monitor_live.sh              # Live dashboard
python3 monitor_metrics.py     # Snapshot
docker stats                   # Docker native
```

**Web monitoring:**
```bash
python3 dashboard.py           # http://localhost:5000
```

**Inside container:**
```bash
docker compose exec ros2 bash
free -h                        # Memory
top -b -n 1                    # Processes
ps aux                         # All processes
```

---

**Last Updated**: March 2024
**Tools**: Bash, Python, Docker
**Status**: ✅ Ready to use
