from pymongo import MongoClient
from config import Config

client = MongoClient(Config.MONGO_URI)
db = client.get_database()

datasets_col = db["datasets"]          # Dataset metadata
history_col = db["download_history"]   # User download history
