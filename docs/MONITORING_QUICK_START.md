# 🔍 GPU & Metrics Monitoring - Quick Reference

## Three Ways to Monitor Container Metrics

### 1️⃣ Live Terminal Dashboard (Recommended)
```bash
./monitor_live.sh
```
✅ Real-time updates every 2 seconds
✅ Shows all key metrics  
✅ No external dependencies
✅ Easy to read format

**Shows:**
- Container status & health
- CPU and memory usage
- Network connections  
- ROS2 topics
- PyTorch status

### 2️⃣ Python Metrics Report
```bash
python3 monitor_metrics.py
```
✅ One-time snapshot
✅ Detailed breakdown
✅ Formatted tables
✅ No dependencies

**Shows:**
- All container stats
- Disk usage
- Container details
- Active services

### 3️⃣ Web Dashboard (Beautiful UI)
```bash
pip3 install flask flask-cors
python3 dashboard.py
# Open http://localhost:5000
```
✅ Interactive web interface
✅ Real-time updates
✅ Color-coded status
✅ Responsive design

---

## 🎯 Docker Native Commands (No Scripts)

```bash
# Real-time stats (auto-refreshing)
docker stats

# Single snapshot
docker stats --no-stream

# Specific container
docker stats ros2_core

# Custom format
docker stats --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}"
```

---

## 📊 What Each Metric Means

| Metric | Meaning | Normal | Warning |
|--------|---------|--------|---------|
| **CPU %** | CPU usage | <10% | >50% |
| **Memory** | RAM used | <1GB | >3GB |
| **Mem %** | % of limit | <50% | >80% |
| **NetIO** | Network bytes | Low | High = busy |
| **BlockIO** | Disk I/O | Low | High = busy |

---

## 🚀 Quick Examples

### Monitor while running code
```bash
# Terminal 1
./monitor_live.sh

# Terminal 2
docker compose exec ros2 python3 << 'EOF'
import torch
for i in range(10):
    x = torch.randn(1000, 1000)
    y = torch.randn(1000, 1000)
    z = torch.matmul(x, y)
    print(f"Done: {i+1}")
EOF
```

### Check specific container
```bash
docker stats ros2_core
```

### Inside container
```bash
docker compose exec ros2 bash
free -h              # Memory
top -b -n 1         # Process view
ps aux              # All processes
```

---

## 💡 Files Created

| File | Purpose |
|------|---------|
| `monitor_live.sh` | Live terminal dashboard |
| `monitor_metrics.py` | Python metrics snapshot |
| `dashboard.py` | Web dashboard (needs Flask) |
| `MONITORING_GUIDE.md` | Full documentation |

---

## ✅ Start Monitoring NOW

```bash
# Easiest way - terminal dashboard
./monitor_live.sh

# Or one-time snapshot
python3 monitor_metrics.py

# Or Docker built-in
docker stats
```

All three are running - choose what you like!
