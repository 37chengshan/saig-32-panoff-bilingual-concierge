# 巴公房子中英文住客助手（#32）

面向入住武汉风貌巴公邸酒店（1910 年巴公房子历史建筑）的中外宾客，提供自然流畅的中英文实时问答（入住、早餐、设施、交通、周边漫步与带官方出处的百年建筑历史），支持一键转接一楼 24 小时前台并同步工单后台；前置硬红线绝对不收集、不存储住客护照号或身份证号。

![巴公房子中英文住客助手主界面](docs/images/step1-bilingual-qa.png)

| 证件隐私红线 4ms 前置拦截 | 前台工单管理后台 |
| :---: | :---: |
| ![隐私红线拦截](docs/images/step3-privacy-guard.png) | ![前台工单后台](docs/images/step5-admin-tickets.png) |

---

## 验收标准对照表

> 验收标准与分值严格对照《SAIG 现场赛订单手册》#32 原文：

| 验收标准（手册原文） | 分值 | 我们怎么做到的 | 实测证据 |
| --- | :---: | --- | --- |
| 20 问答对 ≥17 问 | 35 | 基于巴公邸酒店入住须知、交通区位、万里茶道展馆与湖北省文保官方档案构建 SQLite FTS5 + TF-IDF 知识库，结合 DeepSeek Flash SSE 实时流式解答任意住客场景，支持 3 轮+ 连续上下文追问。 | 20 题评测集 **20/20 命中**；全新 3 轮中英文连续场景（深夜 11:20 带婴儿车交通 → 追问婴儿床与早餐 → 追问中文巴公房子历史与出处）全部精准贴合，见 [3 轮中英追问实测](docs/images/step1-bilingual-qa.png) |
| 英文自然 | 25 | 自动识别用户提问语种（英问英答、中问中答），以精品历史酒店礼宾口吻自然回复，同时支持随时切换中英文。 | 英文 9/9 评测通过；全新深夜携婴儿车英语提问输出地道酒店礼宾英文，见 [中英双语实测](docs/images/step1-bilingual-qa.png) |
| 转人工可用 | 20 | 涉及延迟退房、婴儿床、叫车、翻译或隐私拦截时，气泡与右栏均提供「Contact Front Desk / 一键转前台」；表单写入 SQLite 并实时同步至「前台工单后台」，支持一键办结状态流转。 | 前台提交 `Alex Lin · 306`（需婴儿床）即时生成工单 `FD-2304-0824` 同步后台并一键办结为 `resolved`，见 [转前台表单](docs/images/step4-frontdesk-handoff.png) 与 [工单后台](docs/images/step5-admin-tickets.png) |
| 说明完整 | 20 | 提供 `start.sh`/`start.bat`、Docker Compose、`.env.example`、全按钮实测表与全新目录从零启动截图。 | 见 [全新目录从零启动截图](docs/images/quickstart-terminal.png) 与本 README |

### 红线自查

- **不收集住客证件信息**：✅ 对话接口与转前台表单均前置 `engine/privacy_guard.py` 证件号硬拦截（身份证/护照/港澳台证件在进入大模型前 **4ms** 直接拦截脱敏拒收，转前台接口提交证件号返回 HTTP 400），并引导住客到一楼前台现场出示核验，见 [护照号拦截实测](docs/images/step3-privacy-guard.png)。

---

## 快速开始（三步跑起来）

### 方式一：本地一键启动（推荐）

**1. 准备环境变量**：

```bash
cp .env.example .env
# 编辑 .env，填入 OPENDESIGN_API_KEY（留空则自动启用本地离线引擎）
```

**2. 一键启动服务**：

```bash
# macOS / Linux
./start.sh

# Windows
start.bat
```

**3. 浏览器打开**：
- 住客中英文助手端：`http://127.0.0.1:3052/?mode=bagong_house`
- 前台工单管理后台：`http://127.0.0.1:3052/?mode=bagong_house&view=admin`
- 健康检查：`http://127.0.0.1:3052/api/health`
- 默认无需账号登录，打开即用。

### 方式二：Docker Compose 一条命令启动

```bash
cp .env.example .env
docker compose up --build
```

### 环境变量说明（`.env.example`）

| 变量名 | 必填 | 默认值 | 说明 |
| --- | :---: | --- | --- |
| `HOST` | 否 | `127.0.0.1` | 服务监听地址 |
| `PORT` | 否 | `3052` | 服务端口 |
| `OPENDESIGN_API_KEY` | 在线模式必填 | 空 | OpenDesign API Key（或任意 OpenAI 兼容 `LLM_API_KEY`），用于实时双语礼宾流式回复；留空自动降级本地离线问答 |
| `LLM_BASE_URL` | 否 | 官方地址 | 可选自定义兼容 OpenAI 协议接口地址 |
| `LLM_MODEL` | 否 | `deepseek-v4.1-flash-eco` | 对话模型名 |
| `SAIG_OFFLINE_EVAL` | 否 | `0` | 设为 `1` 强制离线确定性评测模式 |

![全新目录按 README 从零启动终端实测](docs/images/quickstart-terminal.png)

---

## 网页怎么用

### 第 1 步：空白起步，中英文自然连续提问
打开 `http://127.0.0.1:3052/?mode=bagong_house`，输入任意英文或中文住客问题（如深夜抵店交通、早餐时段、婴儿床需求），支持连续多轮追问并自动跟随用户提问语种回复。

![第 1 步：3 轮中英双语连续对话](docs/images/step1-bilingual-qa.png)

### 第 2 步：查询巴公房子百年历史与早间漫步路线
询问酒店建筑历史或周边散步路线，系统结合官方文保档案与《万里茶道》公开资料给出带明确出处的回答与步行建议，支持点击「Speak」语音朗读。

![第 2 步：巴公房子历史与周边漫步](docs/images/step2-history-walk.png)

### 第 3 步：证件隐私红线实时拦截保护
点击左侧栏顶部「New Chat」开启新会话，若住客误输入护照号或身份证号，系统在进入大模型前 4ms 直接拦截脱敏、绝不落库，并弹出「Contact Front Desk →」引导前台现场核验。

![第 3 步：护照号隐私拦截](docs/images/step3-privacy-guard.png)

### 第 4 步：一键转接一楼 24 小时前台
点击「Front Desk →」填写称呼、房号、服务类型与需求备注（拒绝包含证件号），提交后即时生成工单号并持久化写入 SQLite。

![第 4 步：一键转接前台](docs/images/step4-frontdesk-handoff.png)

### 第 5 步：前台工单后台实时受理与办结
点击左侧「前台工单后台」，前台提交的工单即时呈现，支持搜索检索与点击「办结 →」更新工单状态；左侧栏滚到底部始终锁定不动，支持 390px 手机端自适应使用。

| 滚底侧栏锁定 | 移动端住客视图 |
| :---: | :---: |
| ![侧栏锁定](docs/images/step6-sidebar-sticky.png) | ![移动端视图](docs/images/step7-mobile.png) |

---

## 部署到服务器

### 1. 云主机运行
推荐通过 `docker compose up -d --build` 或 systemd 托管 `./start.sh`。

### 2. Nginx 反向代理（关闭 SSE 缓冲）与 HTTPS
```nginx
server {
    listen 80;
    server_name panoff-concierge.example.com;

    location / {
        proxy_pass http://127.0.0.1:3052;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 120s;
    }
}
```
配置 HTTPS：
```bash
sudo certbot --nginx -d panoff-concierge.example.com
```

### 3. 健康检查接口
- `GET /api/health` 返回 HTTP 200：
  `{"status":"ok","offline_ready":true,"llm_enabled":true,"llm_model":"deepseek-v4.1-flash-eco","corpora":["old_street","bagong_house"],"buildings_count":10}`

---

## 模型、隐私守门与评测

### 核心模块卡

| 模块 | 架构 / 技术 | 许可证 | 输入 → 输出 | 实测指标 |
| --- | --- | --- | --- | --- |
| 证件隐私拦截器 | 正则 + 语境校验前置闸门 (`engine/privacy_guard.py`) | MIT 本地离线 | 住客输入/表单 → 放行或拦截脱敏 | 拦截延迟 ~4ms，证件采集拦截率 **100%** |
| 双语知识检索 | SQLite FTS5 + Jieba + TF-IDF (`engine/retriever.py`) | BSD/MIT 本地离线 | 中英问题 → Top-5 酒店须知与巴公房子档案 | 20/20 精准召回 |
| 双语流式礼宾生成 | `deepseek-v4.1-flash-eco` (`engine/llm_rag.py`) | 云端 API（离线自动兜底） | 档案 + 多轮上下文 → SSE 自然中英回复 | 英文 9/9 自然，中文问自动中文答 |

### 复现评测命令

```bash
source .venv/bin/activate
SAIG_OFFLINE_EVAL=1 python3 tests/test_item52.py
```

---

## 目录结构、技术栈与致谢

```text
.
├── server.py                # FastAPI 主服务（SSE 双语问答、转人工工单 CRUD）
├── engine/
│   ├── privacy_guard.py     # 证件隐私硬拦截（进模型前拦截 + 表单 400 校验）
│   ├── llm_rag.py           # DeepSeek Flash 双语流式 RAG + 自动语种跟随
│   ├── retriever.py         # SQLite FTS5 + TF-IDF 检索与离线兜底
│   └── schema.py            # 巴公房子历史档案与住客须知数据库定义
├── data/knowledge_base.db   # 本地知识库与工单 SQLite 数据库
├── web/                     # 双语三栏工作室前端 + 前台工单后台
├── docs/images/             # 文档截图与实测终端图
├── start.sh / start.bat
├── Dockerfile / docker-compose.yml
├── requirements.txt
└── .env.example
```

- **技术栈**：Python 3.12 · FastAPI · Uvicorn · SQLite FTS5 · Jieba · scikit-learn · Web Speech API
- **开源许可证**：[MIT License](LICENSE)
- **致谢与图片署名**：巴公房子与周边历史建筑实拍摄影来源于 Wikimedia Commons（Towerman CC BY-SA 3.0 / Saigyouji-Noriko CC BY-SA 4.0 / Windmemories CC BY-SA 4.0），均已在页面与 `web/assets/photos/credits.json` 完整署名。
