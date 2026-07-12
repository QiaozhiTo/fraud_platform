"""集中配置。所有模块从这里读，不要在业务代码里写死连接串。"""
KAFKA_BOOTSTRAP = "localhost:9092"
REDIS_HOST = "localhost"
REDIS_PORT = 6379

TOPIC_TRANSACTIONS = "transactions"
TOPIC_ALERTS = "fraud-alerts"

MODEL_PATH = "models/lgbm_fraud.txt"
FEATURE_LIST_PATH = "models/feature_list.json"
