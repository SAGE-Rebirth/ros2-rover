# ROS2 + Docker + ML Stack with Monitoring

Production-ready Docker setup for ROS2 Humble with PyTorch, OpenCV, and integrated Prometheus/Grafana monitoring on Apple Silicon M4 Mac.

## ✨ What's Included

- **ROS2 Humble** - Full robotics framework with Nav2, SLAM, localization
- **ML Stack** - PyTorch 2.10, YOLOv8, OpenCV, scikit-learn
- **Web API** - ROS Bridge WebSocket for connectivity
- **Monitoring** - Prometheus + Grafana for metrics & dashboards
- **Development** - JupyterLab for interactive ML development

## 🚀 Quick Start

```bash
# Start everything
docker compose up -d

# Open Grafana dashboard
http://localhost:3000
```

**Login:** admin/admin

That's it! All services are running and monitoring is active.

## 📚 Documentation

All docs are in the `docs/` folder:

| Document | Purpose |
|----------|---------|
| [INDEX.md](docs/INDEX.md) | **Start here** - Documentation index & navigation |
| [QUICK_START.md](docs/QUICK_START.md) | Quick reference guide |
| [SETUP_GUIDE.md](docs/SETUP_GUIDE.md) | Detailed configuration |
| [GPU_SETUP_EXPLANATION.md](docs/GPU_SETUP_EXPLANATION.md) | GPU configuration & CPU fallback |
| [MONITORING_COMPLETE.md](docs/MONITORING_COMPLETE.md) | Monitoring overview |

## 🎯 Common Commands

```bash
# Services
docker compose up -d          # Start all
docker compose down           # Stop all
docker compose ps             # Status
docker compose logs -f        # Logs

# Development
docker compose exec ros2 bash # Enter container
docker compose exec ros2 ros2 pkg list    # List ROS2 packages

# Monitoring
http://localhost:3000         # Grafana dashboards
http://localhost:9090         # Prometheus metrics
```

## 🗂️ Project Structure

```
ros2_rover/
├── docs/                  # All documentation
├── docker/                # Dockerfiles
├── monitoring/            # Prometheus & Grafana config
├── workspace/             # Your ROS2 packages (persistent)
├── config/                # Configuration files (persistent)
├── docker-compose.yml     # Services orchestration
├── .env                   # Configuration
└── README.md             # This file
```

## 📋 Services & Ports

| Service | Port | URL | Purpose |
|---------|------|-----|---------|
| Grafana | 3000 | http://localhost:3000 | Dashboards |
| Prometheus | 9090 | http://localhost:9090 | Metrics |
| ROS Bridge | 9090* | ws://localhost:9090 | ROS API |
| JupyterLab | 8888 | http://localhost:8888 | ML dev |
| cAdvisor | 8080 | http://localhost:8080 | Container metrics |

*Uses host network

## 🔧 Configuration

Edit `.env` to customize:

```bash
# Memory allocation
CONTAINER_MEMORY=4G

# GPU (Apple Silicon)
TORCH_DEVICE=cpu

# Grafana
GRAFANA_ADMIN_PASSWORD=admin
```

## ✅ Status

- ✅ ROS2 Humble running
- ✅ PyTorch 2.10 available
- ✅ Prometheus collecting metrics
- ✅ Grafana dashboards active
- ✅ No external scripts needed
- ✅ Everything containerized
- ✅ Production ready

## 📖 Next Steps

1. **Review** - Read [docs/INDEX.md](docs/INDEX.md) for full navigation
2. **Develop** - Enter container: `docker compose exec ros2 bash`
3. **Monitor** - Check dashboards: http://localhost:3000
4. **Scale** - Add your ROS2 packages in `workspace/src/`

## 🤝 Support

All documentation is self-contained in the `docs/` folder with:
- Step-by-step guides
- Configuration options
- Troubleshooting
- Code examples
- Use cases

---

**Platform**: Apple Silicon M4  
**ROS Version**: Humble  
**Docker**: Latest  
**Monitoring**: Prometheus + Grafana  
**Status**: ✅ Production Ready
