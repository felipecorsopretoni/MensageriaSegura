# main.py
from banco.conexao import obter_conexao
from modelos.usuarios import Usuario
from modelos.mensagem import Mensagem
from bson.objectid import ObjectId
from bson.binary import Binary
from datetime import datetime
from criptografia.simetrica import cifrar, decifrar

def criar_usuarios_iniciais(db):
    users = db.get_collection("Users")
    if users.count_documents({}) == 0:
        exemplo = [
            {"username": "alice", "password": "alice123"},
            {"username": "bob", "password": "bob123"},
            {"username": "carol", "password": "carol123"},
            {"username": "dave", "password": "dave123"}
        ]
        users.insert_many(exemplo)
        print("Usuários iniciais criados: alice, bob, carol, dave")

def login_simples(db):
    users = db.get_collection("Users")
    username = input("Usuário: ").strip()
    password = input("Senha: ").strip()
    doc = users.find_one({"username": username, "password": password})
    if doc:
        return Usuario(username=doc["username"], password=doc["password"])
    return None

def enviar_mensagem(db, remetente):
    messages = db.get_collection("Messages")
    destinatario = input("Enviar para (@username): ").strip()
    texto = input("Mensagem (mín. 50 caracteres): ").strip()
    if destinatario == remetente.username:
        print("Não é possível enviar mensagem para si mesmo.")
        return
    if destinatario == "":
        print("Destinatário inválido.")
        return
    if destinatario not in [user["username"] for user in db.get_collection("Users").find({}, {"username": 1})]:
        print("Usuário destinatário não existe.")
        return
    if len(texto) < 50:
        print("Mensagem muito curta (mínimo 50 caracteres).")
        return
    # Algoritmo fixo: AES-GCM
    algoritmo = "aes-gcm"

    senha = input("Informe a chave (senha) para cifrar: ").strip()
    try:
        salt, nonce, ct = cifrar(texto, senha, algoritmo)
    except Exception as e:
        print("Falha ao cifrar a mensagem.")
        return

    doc = {
        "from": remetente.username,
        "to": destinatario,
        "status": "unread",
        "created_at": datetime.utcnow(),
        "read_at": None,
        "algo": algoritmo,
        "salt": Binary(salt),
        "nonce": Binary(nonce) if nonce else None,
        "ciphertext": Binary(ct),
    }
    messages.insert_one(doc)
    print("Mensagem cifrada e enviada com sucesso.")

def verificar_mensagens_recebidas(db, usuario):
    messages = db.get_collection("Messages")
    cursor = messages.find({"to": usuario.username, "status": "unread"}).sort("created_at", -1)
    encontrou = False
    for msg in cursor:
        encontrou = True
        dt = msg.get("created_at")
        quando = dt.strftime("%Y-%m-%d %H:%M:%S") if isinstance(dt, datetime) else str(dt)
        print(f"ID: {msg.get('_id')} | De: {msg.get('from')} | Quando: {quando}")
        print("-" * 40)
    if not encontrou:
        print("Nenhuma mensagem nova (não lida).")

def ler_mensagem(db, usuario):
    messages = db.get_collection("Messages")
    msg_id = input("Digite o ID da mensagem que deseja ler: ").strip()
    try:
        msg = messages.find_one({
            "_id": ObjectId(msg_id),
            "$or": [{"to": usuario.username}, {"from": usuario.username}],
        })
        if not msg:
            print("Mensagem não encontrada ou você não tem permissão para lê-la.")
            return

        algoritmo = msg.get("algo")
        salt = bytes(msg.get("salt", b""))
        nonce_value = msg.get("nonce")
        nonce = bytes(nonce_value) if nonce_value is not None else b""
        ct = bytes(msg.get("ciphertext", b""))

        while True:
            senha = input("Informe a chave (senha) para decifrar: ").strip()
            try:
                texto = decifrar(salt, nonce, ct, senha, algoritmo)
                cabecalho = (
                    f"De: {msg['from']} Para: {msg['to']}" if msg.get('from') == usuario.username else f"De: {msg['from']}"
                )
                print(f"\n{cabecalho}\nTexto: {texto}\n")
                # Se o usuário é o destinatário, marcar como lida
                if msg.get("to") == usuario.username:
                    messages.update_one(
                        {"_id": ObjectId(msg_id)},
                        {"$set": {"status": "read", "read_at": datetime.utcnow()}}
                    )
                break
            except Exception:
                print("Chave incorreta ou erro ao decifrar.")
                tentar = input("A chave está correta? Deseja tentar novamente? (s/n): ").strip().lower()
                if tentar != "s":
                    break
    except Exception:
        print("ID inválido.")

def ver_mensagens_enviadas(db, usuario):
    messages = db.get_collection("Messages")
    cursor = messages.find({"from": usuario.username}).sort("created_at", -1)
    encontrou = False
    for msg in cursor:
        encontrou = True
        print(f"ID: {msg.get('_id')} | Para: {msg.get('to')} | Status: {msg.get('status')}")
        # Não exibimos o conteúdo aqui, pois está cifrado
        print("-" * 40)
    if not encontrou:
        print("Você ainda não enviou nenhuma mensagem.")
    else:
        ler = input("Deseja ler alguma dessas mensagens? (s/n): ").strip().lower()
        if ler == "s":
            ler_mensagem(db, usuario)


def verificar_mensagens_antigas(db, usuario):
    messages = db.get_collection("Messages")
    cursor = messages.find({"to": usuario.username, "status": "read"}).sort("created_at", -1)
    encontrou = False
    for msg in cursor:
        encontrou = True
        dt = msg.get("created_at")
        quando = dt.strftime("%Y-%m-%d %H:%M:%S") if isinstance(dt, datetime) else str(dt)
        print(f"ID: {msg.get('_id')} | De: {msg.get('from')} | Quando: {quando} | Lida")
        print("-" * 40)
    if not encontrou:
        print("Nenhuma mensagem antiga (lida).")
    else:
        ler = input("Deseja ler alguma dessas mensagens? (s/n): ").strip().lower()
        if ler == "s":
            ler_mensagem(db, usuario)

def menu(db, usuario):
    while True:
        print("\n=== MENU PRINCIPAL ===")
        print("1 - Enviar mensagem")
        print("2 - Mostrar novas mensagens (não lidas)")
        print("3 - Ler uma mensagem")
        print("4 - Mostrar mensagens antigas (lidas)")
        print("5 - Ver mensagens enviadas")
        print("6 - Logout")
        print("0 - Sair do sistema")

        try:
            opcao = int(input("Escolha: "))
        except ValueError:
            print("Digite um número válido!")
            continue

        if opcao == 1:
            enviar_mensagem(db, usuario)
        elif opcao == 2:
            verificar_mensagens_recebidas(db, usuario)
        elif opcao == 3:
            ler_mensagem(db, usuario)
        elif opcao == 4:
            verificar_mensagens_antigas(db, usuario)
        elif opcao == 5:
            ver_mensagens_enviadas(db, usuario)
        elif opcao == 6:
            print("Fazendo logout...\n")
            return
        elif opcao == 0:
            print("Saindo do sistema...")
            exit(0)
        else:
            print("Opção inválida!")

def main():
    db = obter_conexao()
    criar_usuarios_iniciais(db)

    while True:
        print("\n=== SISTEMA DE MENSAGENS ===")
        usuario = login_simples(db)
        if not usuario:
            print("Login falhou. Tente novamente.\n")
            continue
        print(f"Bem-vindo(a), {usuario.username}!")
        menu(db, usuario)

if __name__ == "__main__":
    main()
