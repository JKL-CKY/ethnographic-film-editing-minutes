# 民族志纪录片剪辑会议蒙太奇纪要系统

一个全栈应用，用于处理民族志纪录片剪辑会议的自动化纪要生成。

## 功能特性

- **前端**：React + TypeScript，展示粗剪时间线和田野笔记
- **说话人识别**：使用 pyannote.audio 区分剪辑师和学者
- **音频转写**：使用 OpenAI Whisper
- **智能摘要**：使用 OpenAI GPT 生成剪辑决定清单和字幕说明
- **邮件通知**：自动发送给后期团队

## 项目结构

```
auto121/
├── backend/                 # 后端服务
│   ├── main.py            # FastAPI 主入口
│   ├── requirements.txt   # Python 依赖
│   ├── .env.example       # 环境变量示例
│   ├── api/                # API 路由
│   ├── core/               # 核心业务逻辑
│   ├── models/             # 数据模型
│   └── services/          # 服务模块
└── frontend/               # 前端应用
    ├── package.json
    ├── src/
    └── public/
```

## 快速开始

### 后端启动

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### 前端启动

```bash
cd frontend
npm install
npm start
```
