.PHONY: help up down ps logs shell build restart clean

BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[1;33m
NC := \033[0m

help:
	@echo "$(BLUE)ROS2 + Docker + ML Stack Makefile$(NC)"
	@echo ""
	@echo "$(GREEN)Usage:$(NC)"
	@echo "  make up           - Start all services"
	@echo "  make down         - Stop all services"
	@echo "  make ps           - Show running services"
	@echo "  make shell        - Enter ros2 container"
	@echo "  make logs         - Follow container logs"
	@echo "  make build        - Build Docker image"
	@echo "  make restart      - Restart all services"
	@echo "  make clean        - Remove containers and images"
	@echo "  make docs         - Open documentation"
	@echo ""
	@echo "$(GREEN)Access:$(NC)"
	@echo "  Grafana:    http://localhost:3000"
	@echo "  Prometheus: http://localhost:9090"
	@echo "  JupyterLab: http://localhost:8888"

up:
	@echo "$(BLUE)Starting services...$(NC)"
	@docker compose up -d
	@echo "$(GREEN)✓ Services started$(NC)"
	@echo "  Grafana:    http://localhost:3000"
	@echo "  Prometheus: http://localhost:9090"

down:
	@echo "$(BLUE)Stopping services...$(NC)"
	@docker compose down
	@echo "$(GREEN)✓ Services stopped$(NC)"

ps:
	@docker compose ps

logs:
	@docker compose logs -f

shell:
	@docker compose exec ros2 bash

build:
	@echo "$(BLUE)Building Docker image...$(NC)"
	@docker compose build
	@echo "$(GREEN)✓ Build complete$(NC)"

restart:
	@echo "$(BLUE)Restarting services...$(NC)"
	@docker compose restart
	@echo "$(GREEN)✓ Services restarted$(NC)"

clean:
	@echo "$(YELLOW)Removing containers and images...$(NC)"
	@docker compose down -v
	@docker rmi ros2_rover-ros2 ros2_rover-rosbridge ros2_rover-jupyter 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup complete$(NC)"

docs:
	@echo "$(BLUE)Documentation:$(NC)"
	@echo "  Start here: docs/INDEX.md"
	@echo ""
	@cat docs/INDEX.md | head -20
