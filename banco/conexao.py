# banco/conexao.py
from pymongo import MongoClient

# URI do MongoDB
MONGO_URI = "mongodb+srv://felipepretoni_db_user:felipe2006@mensageriasegura.dnwrkfp.mongodb.net/"

def obter_conexao():
    cliente = MongoClient(MONGO_URI)
    db = cliente.get_database("MensageriaSegura")
    return db
