# ROS2 Humble base image (auto-detects ARM64 on Apple Silicon)
FROM ros:humble

ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# System dependencies - optimized for ARM64
RUN apt-get update && apt-get install -y \
    python3-pip \
    python3-colcon-common-extensions \
    git \
    build-essential \
    curl \
    wget \
    ros-humble-rosbridge-server \
    ros-humble-navigation2 \
    ros-humble-nav2-bringup \
    ros-humble-slam-toolbox \
    ros-humble-robot-localization \
    ros-humble-cv-bridge \
    ros-humble-vision-opencv \
    ros-humble-image-transport \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip to latest
RUN python3 -m pip install --upgrade pip setuptools wheel

# ML stack - PyTorch with MPS support will work when container runs on Apple Silicon Mac
# PyTorch automatically detects Metal Performance Shaders (MPS) at runtime
RUN pip3 install --no-cache-dir \
    numpy \
    scipy \
    pandas \
    matplotlib \
    opencv-python \
    torch \
    torchvision \
    torchaudio \
    ultralytics \
    jupyterlab \
    jupyter-client \
    ipython

# Optional: Additional ML/robotics packages
RUN pip3 install --no-cache-dir \
    scikit-learn \
    pillow \
    requests \
    tqdm \
    pyyaml

WORKDIR /workspace

# Configure ROS2 in bashrc
RUN echo "source /opt/ros/humble/setup.bash" >> ~/.bashrc && \
    echo "# GPU acceleration hints for Apple Silicon" >> ~/.bashrc && \
    echo "export TORCH_DEVICE=mps" >> ~/.bashrc && \
    echo "export PYTHONUNBUFFERED=1" >> ~/.bashrc

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python3 -c "import torch; print('PyTorch OK')"
