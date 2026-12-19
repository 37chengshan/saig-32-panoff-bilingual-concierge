<p align="center"><img src="docs/icon.svg" width="64" alt=""></p>
<h1 align="center">巴公房子中英文住客助手</h1>

[住客服务](https://hotel.citygenius.top/) · [数命平台总站](https://hub.citygenius.top/) · [演示视频（有效至 2026-12-26）](https://c.wss.ink/f/x3t0dv7586p) · [系统架构图](docs/architecture.png)

住客可以用熟悉的语言查早餐和出行信息，遇到需要人处理的事，把问题留给前台并查看回复。

[项目说明](docs/项目说明.md) · [住客 20 问](docs/住客20问.md) · [资料出处](docs/出处清单.md)

## 多人同时访问

近期对话和前台工单对其他访问者可见。请新建对话，只填写虚构信息，按工单号查看回复；不要同时修改同一条工单，提交后若未见回执请先刷新核对。

![巴公房子中英文住客助手架构图](docs/architecture.png)

[交互架构图（下载后打开）](docs/architecture.html)

## 中英文住客问答

住客可以用中文或英文询问入住、退房、早餐、设施、交通和周边景点。系统按提问语言回复，也可以手动切换语言。酒店服务和房态使用示例信息，实际安排以酒店前台为准。

询问巴公房子的建造年代、建筑特色或保护情况时，回答会附上[史料出处](docs/出处清单.md)。[住客 20 问](docs/住客20问.md)记录了中英文问题和本地检索结果。

## 转接前台

例如，输入“查看 405 房态”，在示例楼层选择房间，再点“转前台”提交延迟退房请求。前台按工单号查找、回复并办结，住客可以在对话里查看处理结果。

问答和工单会拦截疑似证件号码。请勿在文字或语音中提供真实姓名、证件号码和联系方式，实名登记请到店办理。

## 项目结构

[网页](web/) 提供住客和前台两种视图。[FastAPI 服务](server.py) 接收提问和工单，[问答引擎](engine/) 检索酒店资料，使用 OpenDesign 的 `deepseek-v4.1-flash-eco` 组织双语回答。SQLite 保存会话和工单，并发写入时可能需要短暂等待。

## 本地运行

使用 Python 3.12。在[环境变量示例](.env.example)中查看在线问答与语音配置，然后在仓库根目录运行：

```bash
bash start.sh
```

打开[住客页](http://127.0.0.1:3052/hotel?lang=zh)，另开一个窗口进入[前台工单](http://127.0.0.1:3052/hotel?lang=zh&page=tickets)。

在 Python 3.12 环境中安装开发工具后，可运行离线测试和代码检查：

```bash
python -m pip install -r requirements-dev.txt
python -m pytest
ruff check .
```

## 截图

![英文问答](docs/images/step1-bilingual-qa.png)

![历史与周边](docs/images/step2-history-walk.png)

![隐私提醒](docs/images/step3-privacy-guard.png)

![转前台](docs/images/step4-frontdesk-handoff.png)

![处理工单](docs/images/step5-admin-tickets.png)
