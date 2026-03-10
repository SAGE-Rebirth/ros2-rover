# 📚 Documentation Index

Quick links to all documentation for your ROS2 + ML + Docker + Monitoring setup.

## 🚀 Getting Started

**Start here if you're new:**

1. **[README.md](README.md)** - Overview of the entire project
2. **[Quick Start Guide](docs/QUICK_START.md)** - Get running in 5 minutes
3. **[Installation Complete](docs/INSTALLATION_COMPLETE.md)** - Setup verification

## 📖 Core Documentation

### Setup & Configuration
- **[Setup Guide](docs/SETUP_GUIDE.md)** - Detailed configuration options
- **[Setup Completion](docs/SETUP_COMPLETION.md)** - Verification checklist

### GPU & Performance
- **[GPU Setup Explanation](docs/GPU_SETUP_EXPLANATION.md)** - GPU configuration, why CPU-only in Docker, solutions

### Monitoring & Metrics
- **[Monitoring Complete](docs/MONITORING_COMPLETE.md)** - Production monitoring setup with Prometheus & Grafana
- **[Prometheus & Grafana Guide](docs/MONITORING_PROMETHEUS_GRAFANA.md)** - Detailed monitoring configuration
- **[Monitoring Quick Start](docs/MONITORING_QUICK_START.md)** - Quick reference for monitoring tools
- **[Monitoring Guide](docs/MONITORING_GUIDE.md)** - Advanced monitoring scenarios

## 🗂️ Project Structure

```
ros2_rover/
├── docs/                      # All documentation
│   ├── README.md
│   ├── QUICK_START.md
│   ├── SETUP_GUIDE.md
│   ├── INSTALLATION_COMPLETE.md
│   ├── GPU_SETUP_EXPLANATION.md
│   └── MONITORING_*.md
│
├── docker/                    # Docker images
│   └── ros2/
│       └── Dockerfile        # ROS2 + PyTorch + ML stack
│
├── monitoring/               # Prometheus & Grafana config
│   ├── prometheus.yml        # Prometheus configuration
│   ├── prometheus_data/      # Prometheus database (auto-created)
│   ├── grafana_data/         # Grafana settings (auto-created)
│   └── grafana/
│       └── provisioning/
│           ├── datasources/  # Prometheus datasource config
│           └── dashboards/   # Pre-built dashboards
│
├── workspace/                # Your ROS2 packages (persistent)
│   └── src/                  # ROS2 source code
│
├── config/                   # Configuration files (persistent)
│
├── docker-compose.yml        # Main orchestration file
├── .env                      # Environment variables (sensitive)
├── .env.example              # Template for .env
├── .dockerignore             # Build optimization
├── Makefile                  # Convenient commands
└── README.md                 # Project overview

```

## 🎯 Common Tasks

### Run the Stack
```bash
# Start all services
docker compose up -d

# Stop all services
docker compose down

# View status
docker compose ps

# View logs
docker compose logs -f
```

### Access Services
```bash
# Grafana Dashboards
http://localhost:3000        # admin/admin

# Prometheus Metrics
http://localhost:9090

# ROS2 WebSocket API
ws://localhost:9090

# JupyterLab (optional)
http://localhost:8888
```

### Develop in ROS2
```bash
# Enter container
docker compose exec ros2 bash

# Create package
cd /workspace
ros2 pkg create --build-type ament_python my_pkg

# Build
colcon build

# Run nodes
source install/setup.bash
ros2 run my_pkg my_node
```

### Monitor Live
```bash
# Grafana dashboards auto-update every 10 seconds
# No scripts needed - everything is containerized!
http://localhost:3000
```

## 📋 Quick Reference

### Services
- **ros2_core** - ROS2 Humble + PyTorch + ML stack (host network)
- **rosbridge_server** - WebSocket API for web connectivity
- **jupyter_lab** (optional) - Interactive ML development
- **prometheus** - Metrics collection (monitoring network)
- **grafana** - Visualization & dashboards (monitoring network)
- **cadvisor** - Container metrics exporter (monitoring network)
- **node-exporter** - Host system metrics (monitoring network)

### Important Files
- `docker-compose.yml` - Defines all services
- `docker/ros2/Dockerfile` - Custom ROS2 image
- `.env` - Configuration (credentials, memory, etc.)
- `monitoring/prometheus.yml` - Prometheus scrape config
- `monitoring/grafana/provisioning/` - Grafana auto-config

## 🔑 Key Credentials

| Service | URL | User | Password |
|---------|-----|------|----------|
| Grafana | localhost:3000 | admin | admin |

Change in `.env` file if needed.

## 🆘 Troubleshooting

### Services won't start
```bash
docker compose logs
```

### Out of memory
```bash
# Edit .env
CONTAINER_MEMORY=6G

# Restart
docker compose down && docker compose up -d
```

### Grafana has no data
```bash
# Check Prometheus targets
http://localhost:9090/targets

# All should be GREEN/UP
```

## ✅ Checklist

Before starting development:
- [ ] `docker compose up -d` works
- [ ] `docker compose ps` shows all services green
- [ ] `http://localhost:3000` opens Grafana
- [ ] Dashboard shows metrics updating
- [ ] `docker compose exec ros2 bash` enters container
- [ ] ROS2 commands work: `ros2 pkg list`

## 📞 Support

Each documentation file contains:
- Detailed explanations
- Configuration options
- Troubleshooting guides
- Code examples
- Common use cases

Start with README.md for overview, then navigate to specific docs as needed.

---

**Status**: ✅ Production Ready
**Last Updated**: March 2024
**All Documentation**: In `docs/` folder
**Project**: ROS2 + Docker + ML + Monitoring
