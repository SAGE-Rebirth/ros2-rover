#!/usr/bin/env python3
"""
GPU and device availability checker for ROS2 + ML Docker setup on Apple Silicon
Run: python3 check_gpu.py
Or inside container: python3 /workspace/check_gpu.py
"""

import sys
import platform

def check_device_availability():
    """Check PyTorch device availability on Apple Silicon Mac"""
    
    print("=" * 70)
    print("ROS2 + ML Setup - Device Availability Check")
    print("=" * 70)
    
    # System info
    print(f"\n[SYSTEM]")
    print(f"Platform: {platform.system()}")
    print(f"Machine: {platform.machine()}")
    print(f"Python: {platform.python_version()}")
    
    # PyTorch check
    print(f"\n[PYTORCH]")
    try:
        import torch
        print(f"✓ PyTorch version: {torch.__version__}")
        print(f"✓ PyTorch location: {torch.__file__}")
        
        # CPU info
        print(f"\n[CPU]")
        print(f"✓ CPU count: {torch.cuda.device_count()}")
        
        # Metal Performance Shaders (Apple Silicon GPU)
        print(f"\n[METAL PERFORMANCE SHADERS - GPU]")
        if hasattr(torch.backends, 'mps'):
            mps_available = torch.backends.mps.is_available()
            mps_builded = torch.backends.mps.is_built()
            print(f"✓ MPS Available: {mps_available}")
            print(f"✓ MPS Built: {mps_builded}")
            
            if mps_available and mps_builded:
                print(f"✓ GPU Status: READY - Using Metal Performance Shaders")
                device = torch.device("mps")
                print(f"✓ Current device: {device}")
                
                # Test GPU computation
                print(f"\n[GPU TEST]")
                try:
                    x = torch.randn(100, 100, device="mps")
                    y = torch.randn(100, 100, device="mps")
                    z = torch.matmul(x, y)
                    print(f"✓ GPU computation test: PASSED")
                    print(f"✓ Tensor shape: {z.shape}, device: {z.device}")
                except Exception as e:
                    print(f"✗ GPU computation test failed: {e}")
            else:
                print(f"⚠ MPS not available - will use CPU")
        else:
            print(f"✗ MPS backend not found in PyTorch")
        
        # CUDA check (usually not available on Mac)
        print(f"\n[CUDA - NVIDIA GPU]")
        cuda_available = torch.cuda.is_available()
        print(f"✓ CUDA Available: {cuda_available} (expected False on Apple Silicon)")
        
    except ImportError as e:
        print(f"✗ PyTorch import failed: {e}")
        sys.exit(1)
    
    # TorchVision check
    print(f"\n[TORCHVISION]")
    try:
        import torchvision
        print(f"✓ TorchVision version: {torchvision.__version__}")
    except ImportError:
        print(f"⚠ TorchVision not available")
    
    # OpenCV check
    print(f"\n[OPENCV]")
    try:
        import cv2
        print(f"✓ OpenCV version: {cv2.__version__}")
    except ImportError:
        print(f"✗ OpenCV not available")
    
    # ROS2 check
    print(f"\n[ROS2]")
    try:
        import rclpy
        print(f"✓ ROS2 (rclpy) available")
    except ImportError:
        print(f"⚠ ROS2 not available (expected if not in ROS2 environment)")
    
    # Additional ML packages
    print(f"\n[ML PACKAGES]")
    packages = ['numpy', 'scipy', 'pandas', 'matplotlib', 'sklearn', 'ultralytics']
    for pkg in packages:
        try:
            mod = __import__(pkg if pkg != 'sklearn' else 'sklearn')
            version = getattr(mod, '__version__', 'unknown')
            print(f"✓ {pkg}: {version}")
        except ImportError:
            print(f"✗ {pkg}: not available")
    
    print(f"\n" + "=" * 70)
    print("Environment Check Complete")
    print("=" * 70)

if __name__ == "__main__":
    check_device_availability()
