# Jetson AGX Orin 服务器配置记录

**日期**: 2024年12月1日  
**设备**: NVIDIA Jetson AGX Orin Developer Kit (64GB)

---

## 1. 硬件配置信息

| 配置项 | 信息 |
|--------|------|
| **型号** | Jetson AGX Orin 64GB |
| **内存** | 61GB 统一内存 (CPU/GPU共享) |
| **GPU** | Ampere架构, 2048 CUDA核心 |
| **AI算力** | 275 TOPS |
| **JetPack** | 5.1.2 (R35.4.1) |
| **CUDA** | 11.4 |
| **存储** | 57GB (eMMC) |

---

## 2. Conda 环境安装

由于是 ARM64 (aarch64) 架构，安装 Miniconda ARM64 版本：

```bash
# 下载 Miniconda ARM64 版本
wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-aarch64.sh -O miniconda.sh

# 安装到 ~/miniconda3
bash miniconda.sh -b -p ~/miniconda3

# 初始化 conda
~/miniconda3/bin/conda init bash

# 重新加载配置
source ~/.bashrc

# 验证安装
conda --version  # conda 25.9.1
```

**安装路径**: `/home/stt/miniconda3`

---

## 3. nvidia-smi 不可用说明

Jetson 是嵌入式平台，GPU 集成在 SoC 中，**不支持 nvidia-smi 命令**。

### 替代工具

| 工具 | 说明 |
|------|------|
| `tegrastats` | 原生命令行工具，显示 CPU/GPU/内存使用情况 |
| `jtop` | 图形化监控工具（需安装 jetson-stats） |

### 安装 jtop

```bash
# 安装系统级 pip3
sudo apt update && sudo apt install -y python3-pip

# 安装 jetson-stats
sudo pip3 install -U jetson-stats

# 重启服务（或重新登录）
sudo systemctl restart jtop

# 运行
jtop
```

### tegrastats 输出示例

```
RAM 9102/62802MB  CPU [5%@729,...] GR3D_FREQ 99%@[0] CPU@51°C GPU@49°C
```

- `GR3D_FREQ`: GPU 使用率
- `RAM`: 内存使用
- `CPU@`: CPU 温度
- `GPU@`: GPU 温度

---

## 4. Ollama 安装与配置

### 安装步骤

```bash
# 安装 curl（如果没有）
sudo apt install -y curl

# 安装 Ollama
curl -fsSL https://ollama.com/install.sh | sh
```

**安装路径**: `/usr/local/bin/ollama`

### 运行模型

```bash
# 下载并运行模型
ollama run qwen3:4b

# 查看已下载的模型
ollama list

# 查看运行中的模型
ollama ps
```

### 确认 GPU 推理

```bash
$ ollama ps
NAME        ID              SIZE      PROCESSOR    CONTEXT    UNTIL              
qwen3:4B    359d7dd4bcda    3.6 GB    100% GPU     4096       4 minutes from now
```

- **PROCESSOR 显示 100% GPU** 表示模型完全加载到 GPU

---

## 5. 推理速度测试

### 测试结果

| 指标 | 结果 |
|------|------|
| **输入处理** | ~461 tok/s |
| **输出生成** | ~36 tok/s |
| **测试模型** | qwen3:4b |

### 与 RTX 4090 对比

| 对比项 | RTX 4090 | Jetson AGX Orin |
|--------|----------|-----------------|
| **CUDA核心** | 16,384 | 2,048 |
| **内存带宽** | ~1,008 GB/s | ~204 GB/s |
| **推理速度** | 100-150 tok/s | 20-36 tok/s |
| **功耗** | 450W | 15-60W |

**结论**: Jetson 速度约为 4090 的 1/3 ~ 1/4，但功耗仅为 1/8，适合 24 小时运行。

### 性能优化命令

```bash
# 查看当前电源模式
sudo nvpmodel -q

# 切换到最大性能模式 (MAXN)
sudo nvpmodel -m 0

# 最大化所有时钟频率
sudo jetson_clocks

# 确认设置
sudo jetson_clocks --show
```

---

## 6. 推荐模型（根据 64GB 内存）

| 模型 | 大小 | 推荐度 |
|------|------|--------|
| `qwen3:4b` | ~2.5GB | ⭐⭐⭐ 推荐，速度快 |
| `qwen2.5:7b` | ~4GB | ⭐⭐⭐ 中文能力强 |
| `llama3.1:8b` | ~5GB | ⭐⭐ 英文对话 |
| `qwen2.5:14b` | ~8GB | ⭐⭐ 更强能力 |
| `qwen2.5:32b` | ~18GB | ⭐ 高质量输出 |

---

## 7. 常用命令速查

```bash
# 系统监控
tegrastats                    # 查看系统状态
jtop                          # 图形化监控

# Conda 环境
conda env list                # 查看环境
conda create -n myenv python=3.10  # 创建环境
conda activate myenv          # 激活环境

# Ollama
ollama list                   # 已下载模型
ollama ps                     # 运行中模型
ollama run <model>            # 运行模型
ollama rm <model>             # 删除模型

# 电源管理
sudo nvpmodel -q              # 查看电源模式
sudo nvpmodel -m 0            # 最大性能模式
sudo jetson_clocks            # 最大化频率
```

---

## 8. 目录结构

```
/home/stt/
├── miniconda3/               # Conda 安装目录
├── .ollama/                  # Ollama 模型存储
└── tianhaoyang/              # 文档目录
    └── jetson_setup_notes.md # 本文档
```

---

*时间: 2025年12月1日*

