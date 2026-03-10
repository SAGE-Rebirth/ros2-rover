# ROS2 + Docker + ML Setup - Apple Silicon (M1/M2/M3/M4) Quick Start

## Prerequisites

- Docker Desktop for Mac with Apple Silicon support (M1/M2/M3/M4)
- At least 20GB free disk space (base images + ML stack)
- 8GB+ RAM recommended (configure in .env: `CONTAINER_MEMORY`)
- macOS 12.0 or later

## ⚡ GPU Acceleration (Metal Performance Shaders)

This setup **automatically detects and uses GPU** on Apple Silicon Macs via Metal Performance Shaders (MPS).

### GPU Configuration

Edit `.env` to control GPU behavior:

```env
# Enable/disable GPU (mps = Metal, cpu = CPU only)
TORCH_DEVICE=mps

# Fallback for MPS-unsupported operations
PYTORCH_ENABLE_MPS_FALLBACK=1

# Adjust memory based on your Mac
CONTAINER_MEMORY=4G
```

### Check GPU Status

```bash
# Host machine
./check_status.sh
python3 check_gpu.py

# Inside container
docker compose exec ros2 python3 check_gpu.py

# Or manually in Python
docker compose exec ros2 python3 << 'EOF'
import torch
print(f"MPS Available: {torch.backends.mps.is_available()}")
print(f"Current Device: {torch.device('mps' if torch.backends.mps.is_available() else 'cpu')}")
EOF
```

## Project Structure

```
.
├── docker/
│   └── ros2/
│       └── Dockerfile              # ARM64 optimized for Apple Silicon
├── docker-compose.yml              # Services: ros2, rosbridge, foxglove, jupyter
├── .env                            # Configuration (GPU, memory, ROS settings)
├── .env.example                    # Template
├── .dockerignore                   # Build optimization
├── check_status.sh                 # Service & GPU status checker
├── check_gpu.py                    # Detailed GPU availability check
├── workspace/
│   └── src/                        # Your ROS2 packages
├── config/                         # Configuration files
└── QUICK_START.md                  # This file
```

## Getting Started

### 1. Clone/Setup Configuration

```bash
# Copy default environment (if not already done)
cp .env.example .env

# Optional: Adjust settings for your Mac
# - CONTAINER_MEMORY: 4G (default), 6G, or 8G
# - TORCH_DEVICE: mps (GPU), cpu (CPU only)
nano .env
```

### 2. Build Docker Image

First build takes 5-10 minutes (PyTorch download is large).

```bash
docker compose build
```

**Note**: Image is built for ARM64 architecture (Apple Silicon native). Docker Desktop handles this automatically.

### 3. Start All Services

```bash
docker compose up -d
```

Verify services are running:

```bash
docker compose ps
# Expected output:
# ros2_core       Up (healthy)
# rosbridge_server  Up
# foxglove        Up
```

### 4. Enter the ROS2 Container

```bash
docker compose exec ros2 bash
```

Inside container, you have:

- ✅ ROS2 Humble environment with full robot stack
- ✅ Navigation (Nav2), SLAM, localization
- ✅ OpenCV + Vision packages
- ✅ PyTorch + YOLOv8 (GPU-accelerated via Metal)
- ✅ JupyterLab for interactive development

### 5. Verify GPU in Container

```bash
# Inside container bash
python3 check_gpu.py

# Or from outside
docker compose exec ros2 python3 check_gpu.py
```

Expected output:
```
Metal Performance Shaders - GPU
✓ MPS Available: True
✓ MPS Built: True
✓ GPU Status: READY - Using Metal Performance Shaders
✓ GPU computation test: PASSED
```

## Usage Examples

### ROS2 Workspace

```bash
# Inside container
cd /workspace
ros2 pkg create --build-type ament_python my_robot_pkg
colcon build
source install/setup.bash
```

### ML Development with GPU

```python
import torch

# Automatically uses Metal GPU if available
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")

# Create tensors on GPU
x = torch.randn(1000, 1000, device=device)
y = torch.randn(1000, 1000, device=device)

# Computation is GPU-accelerated
z = torch.matmul(x, y)
print(f"Result device: {z.device}")  # Should show MPS
```

### YOLOv8 Detection (GPU-Accelerated)

```bash
# Inside container
python3 << 'EOF'
from ultralytics import YOLO
import torch

model = YOLO('yolov8n.pt')
device = "mps" if torch.backends.mps.is_available() else "cpu"

# Run inference on GPU
results = model.predict('image.jpg', device=device)
EOF
```

### JupyterLab (Optional)

Start Jupyter server:

```bash
# Inside container
jupyter lab --ip=0.0.0.0 --allow-root

# Or start as separate service
docker compose up jupyter -d
```

Access at: http://localhost:8888

## Access Points

- **ROS Bridge WebSocket**: ws://localhost:9090 (for web apps)
- **Foxglove Studio**: http://localhost:8080 (visualization)
- **JupyterLab**: http://localhost:8888 (optional, interactive development)

## Useful Commands

### Check Service Status & GPU

```bash
./check_status.sh
```

### View Container Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f ros2
docker compose logs -f rosbridge
docker compose logs -f foxglove
```

### Stop/Remove Services

```bash
# Stop (keep images)
docker compose down

# Stop and remove images
docker compose down --rmi all

# Remove all volumes (careful!)
docker compose down -v
```

### Rebuild Image (after Dockerfile changes)

```bash
docker compose build --no-cache
```

### Resource Management

```bash
# Check disk usage
docker system df

# Free space (removes unused images/containers)
docker system prune -a

# Monitor memory/CPU (inside container)
docker stats
```

## Environment Configuration

### Memory Adjustment

For heavy ML workloads on Mac with 16GB+ RAM:

```bash
# In .env
CONTAINER_MEMORY=6G
```

Then rebuild:

```bash
docker compose down
docker compose up -d
```

### GPU Fallback

If you encounter MPS-unsupported operations, the system will fall back to CPU:

```bash
# In .env (already enabled by default)
PYTORCH_ENABLE_MPS_FALLBACK=1

# To disable fallback and error out instead
PYTORCH_ENABLE_MPS_FALLBACK=0
```

### ROS2 Domain ID

For multi-robot setups, adjust ROS_DOMAIN_ID to isolate networks:

```bash
# In .env (0-232 valid)
ROS_DOMAIN_ID=1  # Robot 1
ROS_DOMAIN_ID=2  # Robot 2
```

## Troubleshooting

### Container exits immediately

```bash
docker compose logs ros2
```

Check error messages in logs.

### GPU not detected

```bash
# Inside container
python3 check_gpu.py

# Expected for M-series Mac:
# ✓ MPS Available: True
```

If MPS shows False, check:
1. Docker Desktop GPU support is enabled (Settings → Resources → GPU)
2. PyTorch is version 2.0+
3. macOS is 12.0 or later

### ROS2 networking issues

All services use host network mode. Verify:

```bash
docker compose exec ros2 env | grep ROS
# Should show ROS_DOMAIN_ID=0 and RMW_IMPLEMENTATION
```

### Out of memory errors

Increase in .env:

```bash
CONTAINER_MEMORY=6G  # or higher
```

### Slow performance on GPU

1. Check if MPS is actually enabled:
   ```bash
   docker compose exec ros2 python3 check_gpu.py | grep "MPS Available"
   ```

2. Verify PyTorch version:
   ```bash
   docker compose exec ros2 python3 -c "import torch; print(torch.__version__)"
   # Should be 2.0 or higher
   ```

3. Some operations may not be optimized for MPS yet. Check fallback is enabled:
   ```bash
   docker compose exec ros2 echo $PYTORCH_ENABLE_MPS_FALLBACK
   # Should be 1
   ```

## Performance Tips

1. **GPU Computation**: Batch operations together to maximize GPU utilization
2. **Memory**: Reduce batch size if out-of-memory errors occur
3. **Data Loading**: Use `num_workers=0` in DataLoader on Mac
4. **Model Size**: Consider using quantized models (YOLOv8n, YOLOv8s) for M1/M2

## What's Installed

### System (ARM64)
- Build tools (build-essential, git)
- ROS2 Humble (all core packages)

### Robotics Stack
- Nav2 (navigation + autonomous movement)
- SLAM Toolbox (mapping & localization)
- Robot Localization (sensor fusion)
- CV Bridge + Vision OpenCV

### ML/Data Science (GPU-Optimized)
- PyTorch 2.0+ with Metal support
- TorchVision, TorchAudio
- YOLOv8 (object detection)
- NumPy, SciPy, Pandas
- OpenCV, Pillow
- Scikit-learn
- JupyterLab

## Next Steps

1. Create ROS2 packages in `workspace/src/`
2. Add ML models/datasets to `workspace/`
3. Configure robot settings in `config/`
4. Test GPU with: `python3 check_gpu.py`
5. Build & deploy your robotics + ML pipeline

## Support & Debugging

For detailed environment info:
```bash
# On host Mac
./check_status.sh

# Inside container
python3 check_gpu.py
```

## Notes

- **Architecture**: All images are built for ARM64 (native Apple Silicon)
- **GPU**: Automatically uses Metal Performance Shaders when available
- **Network**: Host network mode enables direct ROS2 communication
- **Volume Mounts**: Workspace persists on host machine
- **Health Checks**: Services include health checks for monitoring

---

**Last Updated**: 2024
**Compatible With**: M1, M2, M3, M4 Macs
**Docker**: 20.10+
**ROS**: Humble
**PyTorch**: 2.0+
