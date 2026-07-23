# 神农百草云 - 智能中药材识别服务平台

基于 Flask + YOLOv9 的中药材智能识别与学习平台，支持图像识别、知识学习、论坛交流等功能。

## 项目简介

本项目是针对中医药领域的智能识别服务平台，旨在通过计算机视觉技术帮助用户快速识别中药材。系统采用 YOLOv9 深度学习模型进行图像识别，结合 Flask 后端框架构建完整的 Web 服务平台。

## 功能特性

### 1. 图像识别模块
- **图片识别**：用户上传中药材图片，系统调用 YOLOv9 模型进行识别，返回药材名称、识别置信度及标注结果
- **实时识别**：支持摄像头实时捕获图像进行识别（前端实现）

### 2. 学习模块
- **药材知识库**：提供中药材的性状特征、性味归经、功效主治等详细知识的系统学习
- **图片资料库**：配套的药材图片库辅助学习

### 3. 练习模块
- **题库练习**：内置题库支持模拟考试和自测功能
- **图片识别练习**：通过图片识别练习巩固知识

### 4. 交流论坛
- **问答讨论**：用户可发布问题、回答他人问题，形成学习社区
- **知识分享**：支持用户间的知识交流与经验分享

## 技术栈

| 层次 | 技术 |
|------|------|
| 后端框架 | Flask 3.1 |
| 数据库 | MySQL + SQLAlchemy |
| 图像识别 | YOLOv9 (PyTorch) |
| 用户认证 | JWT + Session |
| 前端 | HTML/CSS + Jinja2 模板引擎 |

## 项目结构

```
├── app.py                      # 应用入口
├── config.py                   # 配置文件（数据库连接等）
├── database.py                 # 数据库初始化
├── models_users.py             # 数据模型（User、Question、Answer）
├── decorators.py               # 装饰器（登录验证等）
├── requirements.txt            # 项目依赖
│
├── routers/                    # 路由模块
│   ├── login.py                # 登录注册
│   ├── loginforms.py           # 登录表单
│   ├── registerforms.py        # 注册表单
│   ├── Dashboard.py            # 仪表盘、各页面路由
│   ├── imagerecognition.py     # 图像识别接口
│   ├── discussion.py           # 论坛问答
│   ├── discuss_forms.py        # 问答表单
│   └── search_medi.py          # 药材搜索
│
├── migrations/                 # 数据库迁移脚本
│   ├── env.py
│   └── versions/               # 各版本迁移文件
│
├── yolov9_main/                # YOLOv9 模型相关
│   ├── models/                 # 模型定义
│   ├── utils/                  # 工具函数
│   ├── data/                   # 数据集配置
│   ├── dataset/                # 训练数据标注
│   ├── train.py                # 训练脚本
│   ├── detect.py               # 检测脚本
│   └── val.py                  # 验证脚本
│
├── runs/                       # 训练输出
│   ├── train/                  # 训练权重和日志
│   └── test/                   # 测试结果
│
├── qianduan.py / qianduan2.py  # 前端辅助脚本
├── SimHei.ttf                  # 中文字体（用于结果标注）
└── .gitignore                  # Git 忽略规则
```

## 快速开始

### 环境要求
- Python 3.9+
- MySQL 8.0+
- PyTorch（GPU 可选，推荐）

### 安装步骤

1. 克隆仓库
```bash
git clone https://github.com/pai1113/shennong-bencaoyun.git
cd shennong-bencaoyun
```

2. 创建虚拟环境
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 配置数据库
   - 创建 MySQL 数据库（默认库名：`tcm_db`）
   - 修改 `config.py` 中的数据库连接信息

5. 初始化数据库
```bash
flask db upgrade
```

6. 运行应用
```bash
python app.py
```

访问 `http://localhost:5000` 即可进入系统。

## YOLOv9 模型训练

### 数据集准备
- 收集多种中药材图像（不同角度、光照条件、背景）
- 使用 LabelImg 等工具标注图像
- 进行数据增强（裁剪、旋转、翻转等）

### 训练命令
```bash
cd yolov9_main
python train.py --data data.yaml --cfg models/detect/yolov9-c.yaml --weights '' --batch-size 16 --epochs 100
```

### 模型评估
训练完成后可在 `runs/train/` 目录下查看评估结果，包括 PR 曲线、F1 曲线、混淆矩阵等。

## 部署方案

### 本地部署
将模型和软件打包为可执行文件，支持 Windows、MacOS 等操作系统。

### 云端部署
将模型部署在云端服务器，用户通过网络访问，降低本地设备负担。

## 参赛信息

本项目报名参加 **中国大学生计算机设计大赛** 和 **中国大学生服务外包创新创业大赛**。

## 许可证

本项目仅供学习研究使用。