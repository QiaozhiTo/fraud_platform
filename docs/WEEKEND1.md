# 周末 1：环境 + 模型服务（Phase 0 & 1）

目标：周末结束时，一个能 curl 调用的欺诈评分 HTTP 服务在本地跑起来。
预计 6–8 小时。任务 2 是你的舒适区可以快进，把时间留给任务 3。

---

## 任务 0 · 环境（约 1 小时）

- [ ] 安装 Docker Desktop（如果没有）
- [ ] 项目根目录跑 `docker compose up -d`，然后 `docker compose ps` 确认 kafka、redis 都是 running
- [ ] 验证 Redis：`docker exec -it redis redis-cli ping` → 应返回 `PONG`
- [ ] 顺手玩 5 分钟 redis-cli：`SET card:1234:txn_count 3`、`GET ...`、`TTL ...`、
      `EXPIRE card:1234:txn_count 600` —— 周末 3 的特征缓存就是这几个命令的组合
- [ ] 验证 Kafka：
      `docker exec -it kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --list`
      （现在为空是正常的；本周末不深入 Kafka，起着就行）
- [ ] Python 环境：`python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt`
- [ ] `git init` + 首次 commit（这个 repo 就是要放上简历的，commit 历史从第一天就干净点）

## 任务 1 · 数据（约 0.5 小时）

- [ ] 按 `data/README.md` 下载 IEEE-CIS 的 train_transaction.csv
- [ ] 快速 EDA：正样本比例、金额分布、哪些列缺失率高——不用做完整 notebook，
      你要的只是对字段的手感，为选特征服务

## 任务 2 · 训练基线模型（约 2 小时，舒适区）

- [ ] 完成 `src/training/train.py` 的三个 TODO
- [ ] **务必读文件头部的约束 A / 约束 B**——它们不是给模型精度服务的，
      是给周末 3 的实时系统埋的伏笔
- [ ] 跑通后 `models/` 下应有 lgbm_fraud.txt 和 feature_list.json
- [ ] 记录 PR-AUC / ROC-AUC 到 README（数字不用漂亮，基线而已）

## 任务 3 · FastAPI 服务（约 3–4 小时，本周末的新知识）

学习顺序（不要一上来读完整教程，用多少学多少）：
1. FastAPI 官方 First Steps + Request Body 两节（30 分钟足够）
2. 读 `src/serving/app.py` 的骨架和注释
3. 实现 /health（10 分钟热身）
4. 实现 /score（核心，1–2 小时）
5. `uvicorn src.serving.app:app --reload` 起服务，在 http://localhost:8000/docs
   里手动发请求测试

- [ ] /health 和 /score 都通过 /docs 测试
- [ ] 用一笔正常交易和一笔"可疑"交易（比如极大金额）对比分数，符合直觉
- [ ] 观察 latency_ms 大概是多少，记下来（这是你简历上 P99 数字的第一个数据点）
- [ ] commit

## 收尾 · 自测 deep-dive（20 分钟，别跳过）

做完后回来找我，我会当面试官问你这些问题的展开版。先自己想：

1. 为什么 LightGBM 处理类别特征不需要 one-hot？树模型是怎么分裂 categorical 的？
2. 为什么训练/验证要按时间切而不是随机切？随机切会让线上指标发生什么？
3. 训练时的特征和线上评分时的特征来源不同（training/serving skew），
   你的设计里是怎么防止两边不一致的？还有什么没防住的？
4. 你的 /score 现在是同步阻塞的。QPS 高了之后瓶颈在哪？
   （不用现在解决，周末 4 压测时见分晓——但要有假设）

答不顺的地方就是本周真正的学习内容。卡住随时来问。

---
下周末预告（不用预习）：Kafka 核心概念 + 合成交易生成器。
你唯一可以提前想的问题：为什么欺诈检测不能满足于"每天跑一次批处理"？
你工作里的 daily PySpark pipeline 漏掉了什么样的欺诈模式？
