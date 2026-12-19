<p align="center"><img src="docs/icon.svg" width="64" alt=""></p>
<h1 align="center">巴公房子中英文住客助手</h1>

住客可以用熟悉的语言查早餐和出行信息，遇到需要人处理的事，把问题留给前台并查看回复。

[▶ 在线体验](https://hotel.citygenius.top/) · [🏠 数命平台总站](https://hub.citygenius.top/) · ▶ 演示视频：待补

## 对照赛题

| 要求 | 实现方式 | 状态 |
| --- | --- | :---: |
| 中英文问答：入住、设施、周边、交通 | 切换中英文，按入住、设施、周边、交通提问；示例须知不代表酒店实时政策。 | ✅ |
| 讲巴公房子历史，史实标出处 | 历史问答从资料卡检索，回答附出处，公开史料与示例须知分开核对。 | ✅ |
| 需要人工时一键转前台 | 从对话打开前台表单，确认后生成工单，可在后台回复；未接入第三方酒店系统。 | ✅ |

### 验收标准

| 标准 | 分值 | 实测证据 |
| --- | ---: | --- |
| 20 问答对 ≥17 问 | 35 | `python tests/test_item52.py` 内含 20 道住客样题和 ≥17 的断言，不等同现场成绩。 |
| 英文自然 | 25 | [双语问答](docs/images/step1-bilingual-qa.png)；[语料](data/bagong_hotel_corpus.json) 有 9 张事实卡，英文自然度需人工评阅。 |
| 转人工可用 | 20 | [住客提交](docs/images/step4-frontdesk-handoff.png) 和 [前台处理](docs/images/step5-admin-tickets.png) 可对照工单号。 |
| 说明完整 | 20 | [一页说明](docs/一页说明.md) 与 [出处清单](docs/出处清单.md)。 |

## 架构

![巴公房子中英文住客助手架构图](docs/architecture.png)

[下载交互图源](docs/architecture.html)（保存后用浏览器打开）

- 前端：原生 JavaScript 通过 `/api/qa/stream` 接收分段回答，住客与前台使用不同视图。
- 后端：FastAPI 处理提问、资料引用和 `/api/handoff` 工单，检索层结合分词和 TF-IDF 匹配。
- 存储：JSON 酒店语料导入 SQLite，`knowledge_base.db` 还保留会话与工单。
- 模型：OpenDesign 的 `deepseek-v4.1-flash-eco` 整理双语回答。DeepSeek 提供语音识别及合成，合成另支持 `gemini-3.8-flash-tts` 和 macOS 的 `say`。

## 房态与工单复查

输入“查看 405 房态”切换到示例楼层，点“转前台”，另一窗口打开 /hotel?lang=zh&page=tickets 即时收单；办结后回执同步更新。房型和入住状态为示例，并非酒店实时库存。独立包未注册演示重置接口。

[住客 20 问报告](docs/住客20问.md) 使用 data/hotel_eval20.json 与独立服务。offline-eval 为离线检索实测，不代表在线模型或人工评分。

## 快速开始

准备 Python 3.12。实时问答需 `OPENDESIGN_API_KEY`，在线语音用 `DEEPSEEK_TTS_API_KEY`。变量名及示例见 [.env.example](.env.example)。

```bash
bash start.sh
```

打开 [本地页面](http://127.0.0.1:3052/?mode=bagong_house)。试问 “How do I check in?”，再提交一条测试工单，到 [前台](http://127.0.0.1:3052/?mode=bagong_house&view=admin) 回复。与老街导览同时运行时，请用 `PORT` 错开端口。

## 目录结构

```text
.
├── Dockerfile
├── LICENSE
├── README.md
├── data/
│   ├── bagong_hotel_corpus.json
│   ├── buildings_rich.json
│   ├── eval20_questions.json
│   └── old_street_corpus.json
├── docker-compose.yml
├── docs/
│   ├── architecture.html
│   ├── architecture.png
│   ├── icon.svg
│   ├── images/
│   ├── 一页说明.md
│   └── 出处清单.md
├── engine/
│   ├── __init__.py
│   ├── llm_rag.py
│   ├── privacy_guard.py
│   ├── retriever.py
│   └── schema.py
├── requirements.txt
├── scripts/
│   ├── run_eval20_live.py
│   └── seed_real_sessions.py
├── server.py
├── start.bat
├── start.sh
├── tests/
│   └── test_item52.py
└── web/
    ├── app.js
    ├── assets/
    ├── index.html
    ├── photos/
    ├── styles.css
    └── vendor/
```

## 合规与红线

- **不收集住客证件信息**：不设证件字段；问答和工单创建用 `check_id_privacy` 拦截疑似证件号码，见 [拦截示例](docs/images/step3-privacy-guard.png)。不要在自由文本或语音中提供证件信息；会话保存不等同全面脱敏。

## 截图

![英文问答](docs/images/step1-bilingual-qa.png)

![历史与周边](docs/images/step2-history-walk.png)

![隐私提醒](docs/images/step3-privacy-guard.png)

![转前台](docs/images/step4-frontdesk-handoff.png)

![处理工单](docs/images/step5-admin-tickets.png)
