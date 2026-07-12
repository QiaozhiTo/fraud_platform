"""
周末 1 · 任务 2：离线训练 LightGBM 基线模型
=============================================
这是你的舒适区，所以只给骨架不给实现。两个约束是为后面的实时系统埋的：

约束 A —— 特征只能用"实时可得"的字段。
    离线训练时你能看到整张表，但线上评分时每笔交易只带自己的字段。
    所以第一版只用交易自带特征（TransactionAmt, ProductCD, card1-6,
    addr, P_emaildomain 等），不要做任何跨行聚合——
    跨行聚合（"这张卡过去10分钟交易了几次"）属于周末 3 的 Redis 实时特征。
    这个 training/serving skew 问题本身就是 MLE 面试高频题，你在工作里
    应该也踩过——记下你的真实案例，面试能用。

约束 B —— 保存模型时必须同时保存特征列表和顺序。
    线上服务重建特征向量时列顺序错一位，模型照样出分但全是错的，
    而且不会报错。这是实时 ML 系统最经典的静默故障。
"""
import json
import lightgbm as lgb
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, average_precision_score

import sys
sys.path.append(".")
from src.common.config import MODEL_PATH, FEATURE_LIST_PATH


def load_data(path: str = "data/train_transaction.csv") -> pd.DataFrame:
    # TODO: 读取数据。650MB 全量读入没问题，但可以练习 usecols 只读需要的列
    raise NotImplementedError


def build_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    # TODO: 选取"实时可得"特征（见约束 A），类别特征转 category dtype
    #       （LightGBM 原生支持 categorical，不需要 one-hot——为什么？
    #        想不清楚的话记下来，这是第一次 deep-dive 的问题之一）
    raise NotImplementedError


def train(X: pd.DataFrame, y: pd.Series) -> lgb.Booster:
    # TODO: 时间序切分（用 TransactionDT 排序后切，不要随机切——为什么？）
    #       处理类别不平衡（scale_pos_weight 或 is_unbalance）
    #       early stopping，评估用 PR-AUC 为主（3.5% 正样本下 ROC-AUC 会虚高）
    raise NotImplementedError


def save(model: lgb.Booster, feature_names: list[str]) -> None:
    model.save_model(MODEL_PATH)
    with open(FEATURE_LIST_PATH, "w") as f:
        json.dump(feature_names, f)
    print(f"saved -> {MODEL_PATH}, {len(feature_names)} features")


if __name__ == "__main__":
    df = load_data()
    X, y = build_features(df)
    model = train(X, y)
    save(model, list(X.columns))
