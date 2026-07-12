"""
周末 1 · 任务 3：FastAPI 在线评分服务（本周末的新知识核心）
=============================================================
FastAPI 的心智模型，30 秒版：
  - 一个 app 对象 + 若干带装饰器的函数 = 一个 HTTP 服务
  - 函数参数上的类型注解（Pydantic 模型）就是自动的请求校验 + 文档
  - 启动: uvicorn src.serving.app:app --reload
  - 自动文档: http://localhost:8000/docs  ← FastAPI 最好用的功能，
    你可以直接在浏览器里点按钮发测试请求，不用 curl

完成标准：
  1. GET  /health  返回 {"status": "ok", "model_loaded": true}
  2. POST /score   接收一笔交易 JSON，返回欺诈概率 + 延迟毫秒数
  3. 在 /docs 里发 3 笔不同的交易，观察分数变化是否符合直觉
"""
import json
import time

import lightgbm as lgb
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

import sys
sys.path.append(".")
from src.common.config import MODEL_PATH, FEATURE_LIST_PATH

app = FastAPI(title="Fraud Scoring Service")

# ---- 模型加载 ----------------------------------------------------------
# 教学点 1：模型在模块导入时加载一次、常驻内存，而不是每个请求加载。
# （听起来显然，但"每请求加载模型"是真实世界里常见的性能事故。
#   面试可引申：模型热更新怎么做？—— 周末 4 我们会加 /reload 端点）
model = lgb.Booster(model_file=MODEL_PATH)
with open(FEATURE_LIST_PATH) as f:
    FEATURES: list[str] = json.load(f)


# ---- 请求/响应 Schema ---------------------------------------------------
# 教学点 2：Pydantic 模型 = 类型校验 + 反序列化 + API 文档，三合一。
# 字段与 train.py 里选的特征对应。先写 3-5 个核心字段跑通，再补全。
class Transaction(BaseModel):
    TransactionAmt: float = Field(gt=0, description="交易金额")
    ProductCD: str
    card1: int
    # TODO: 补齐你在 build_features() 里选的其余字段
    # 提示: 可选字段写成  addr1: float | None = None
    #       —— 线上数据总有缺失，LightGBM 能原生处理 NaN（又一个 deep-dive 点）


class ScoreResponse(BaseModel):
    fraud_probability: float
    latency_ms: float
    model_version: str = "v1"


# ---- 端点 ---------------------------------------------------------------
@app.get("/health")
def health():
    # TODO: 返回服务与模型状态。这个端点看似 trivial，
    # 但它是 k8s liveness probe / 负载均衡摘除节点的依据——值得在 README 里提一句
    raise NotImplementedError


@app.post("/score", response_model=ScoreResponse)
def score(txn: Transaction):
    t0 = time.perf_counter()
    # TODO:
    # 1. txn.model_dump() 转 dict，按 FEATURES 的顺序组装成单行 DataFrame
    #    （顺序！参见 train.py 约束 B——建议直接
    #      pd.DataFrame([row])[FEATURES] 强制对齐）
    # 2. model.predict() 得到概率
    # 3. 计算延迟并返回 ScoreResponse
    raise NotImplementedError
