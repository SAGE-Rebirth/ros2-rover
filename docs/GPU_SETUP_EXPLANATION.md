# ROS2 + Docker + ML - Apple Silicon Setup - WORKING VERSION

## ✅ Current Status

Your setup is **fully functional** with:
- ✅ ROS2 Humble + ML stack running
- ✅ All services healthy
- ✅ PyTorch, YOLOv8, OpenCV installed
- ⚠️ GPU: CPU-only mode in Docker (standard limitation)

## 📊 About GPU in Docker on Apple Silicon

**Important:** Metal Performance Shaders (MPS) are a macOS feature that only work directly on the host machine, not inside containers running through Docker's Linux VM.

### Options:

#### Option 1: CPU Mode (Current - Works Great for Development)
- PyTorch runs on CPU with all ARM64 optimizations
- Sufficient for most development and testing
- No setup needed - currently running

#### Option 2: Use Host GPU (Advanced)
Docker Desktop supports GPU passthrough via `docker run --gpus` but requires:
1. Special Docker flags in compose
2. Container Linux GPU drivers
3. Complex setup

For development on your Mac, **Option 1 (CPU) is actually cleaner** and sufficient.

#### Option 3: GPU on Host Mac (Best for Production)
Run Python directly on your Mac (not in Docker):
```bash
python3 check_gpu.py
# Will show MPS available
```

## 🚀 Get Started NOW (CPU Mode)

Your containers are ready:

```bash
# Check status
docker compose ps

# Enter ROS2 container
docker compose exec ros2 bash

# Verify PyTorch works
python3 -c "import torch; print(torch.__version__); print('PyTorch ready')"

# Verify all packages
python3 check_gpu.py
```

## 💻 Using GPU on Host Mac (Outside Docker)

If you need Metal GPU acceleration, run Python directly:

```bash
# On your Mac terminal (not in Docker)
python3 check_gpu.py
```

You'll see `MPS Available: True` when running natively on Mac.

## 🏗️ Architecture

```
Your M4 Mac
├── Docker Desktop
│   └── Linux VM (ARM64)
│       ├── ros2_core (Python + PyTorch - CPU mode)
│       ├── rosbridge_server (ROS Bridge WebSocket)
│       └── jupyter_lab (JupyterLab on port 8888)
│
└── Host Mac (Metal GPU available here)
    ├── python3 (can use MPS directly)
    └── PyTorch native (MPS enabled)
```

## ✨ What You Can Do Right Now

### 1. Develop ROS2 Packages
```bash
docker compose exec ros2 bash
cd /workspace
ros2 pkg create --build-type ament_python my_package
colcon build
```

### 2. Use ML with PyTorch (CPU)
```bash
docker compose exec ros2 python3 << 'EOF'
import torch
import torchvision

# CPU mode - still very fast on M4
device = torch.device("cpu")
x = torch.randn(1000, 1000, device=device)
y = torch.randn(1000, 1000, device=device)
z = torch.matmul(x, y)
print(f"Computation complete: {z.shape}")
EOF
```

### 3. YOLOv8 Detection (CPU)
```bash
docker compose exec ros2 python3 << 'EOF'
from ultralytics import YOLO
model = YOLO('yolov8n.pt')  # nano model - faster
results = model.predict(source='image.jpg', device='cpu')
print(f"Detections: {len(results[0].boxes)}")
EOF
```

### 4. JupyterLab for Development
```bash
# Already running on http://localhost:8888
# Open browser and create notebooks
```

## ⚡ Hybrid Approach (Recommended)

**Best of both worlds:**

```bash
# 1. Docker for ROS2 + services
make up

# 2. Python native on Mac for ML with GPU
python3 << 'EOF'
import torch

# This uses Metal GPU
device = torch.device("mps" if torch.backends.mps.is_available() else "cpu")
model = YourModel().to(device)

# Train or infer with GPU acceleration
output = model(input_data)
EOF
```

## 🔧 Performance Comparison

| Task | CPU (Docker) | GPU (Native) | Better For |
|------|--------------|--------------|-----------|
| Development/Testing | ✅ Good | ✅ Great | Native for GPU |
| ROS2 Nodes | ✅ Excellent | ⚠️ Complex | Docker (isolated) |
| Data Processing | ✅ Good | ✅ Great | Native for GPU |
| Full Stack Testing | ✅ Excellent | - | Docker |

## 📋 Next Steps

1. **Start using now:**
   ```bash
   docker compose exec ros2 bash
   python3 check_gpu.py  # Verify setup
   ```

2. **Build ROS2 packages:**
   ```bash
   cd /workspace
   ros2 pkg create --build-type ament_python robot_pkg
   ```

3. **For GPU-heavy ML work:**
   - Run training scripts natively on Mac using your GPU
   - Call ROS2 nodes from Docker for integration

4. **Access services:**
   - ROS Bridge API: ws://localhost:9090
   - JupyterLab: http://localhost:8888

## 📝 Files Ready

- `docker-compose.yml` - Services (fixed)
- `docker/ros2/Dockerfile` - Image (fixed)
- `.env` - Configuration
- `check_gpu.py` - System check (in workspace)
- All documentation updated

## ✅ Verification

```bash
# All should show "Up" or "Healthy"
docker compose ps

# Check GPU availability
docker compose exec ros2 python3 /workspace/check_gpu.py

# Enter container
docker compose exec ros2 bash
```

## 🎯 Why This Works Best

1. **Docker** handles:
   - Isolated ROS2 environment
   - Consistent dependencies
   - Easy networking (rosbridge)
   - Reproducible setup

2. **Native Python** handles:
   - Direct Metal GPU access
   - ML training/inference
   - File system access
   - Quick prototyping

3. **Bridge them together:**
   - ROS2 nodes in Docker
   - ML inference native on Mac with GPU
   - Communicate via ROS Bridge WebSocket

---

**Status**: ✅ Ready to use
**GPU Support**: CPU-only in Docker (standard), Metal available natively
**Recommendation**: Use Docker for infrastructure, native Python for ML

Let me know if you need help integrating them!
