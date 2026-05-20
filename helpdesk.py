import mysql.connector
from datetime import datetime

# ==================== CONEXÃO COM O BANCO ====================
def conectar():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",          # altere se necessário
            password="102030",          # sua senha do MySQL
            database="helpdesk"
        )
        return conn
    except mysql.connector.Error as err:
        print(f"Erro de conexão: {err}")
        return None

# ==================== MENU ====================
def menu():
    while True:
        print("\n" + "="*40)
        print("        SISTEMA DE CHAMADOS - HELPDESK")
        print("="*40)
        print("1. Criar novo chamado")
        print("2. Listar chamados abertos")
        print("3. Finalizar chamado")
        print("4. Ranking dos Técnicos")
        print("5. Dashboard")
        print("6. Sair")
        print("-" * 40)
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            criar_chamado()
        elif opcao == "2":
            listar_chamados()
        elif opcao == "3":
            finalizar_chamado()
        elif opcao == "4":
            ranking_tecnicos()
        elif opcao == "5":
            dashboard()
        elif opcao == "6":
            print("Saindo do sistema... Até logo!")
            break
        else:
            print("Opção inválida!")

# ==================== FUNÇÕES ====================

def criar_chamado():
    equipamento = input("Equipamento: ")
    problema = input("Descreva o problema: ")
    
    print("\nNíveis:")
    print("1. Baixo")
    print("2. Médio")
    print("3. Alto")
    print("4. Crítico")
    nivel_op = input("Escolha o nível: ")
    niveis = ["", "Baixo", "Médio", "Alto", "Crítico"]
    nivel = niveis[int(nivel_op)] if nivel_op.isdigit() and 1 <= int(nivel_op) <= 4 else "Médio"

    # Listar técnicos
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nome FROM tecnicos")
    tecnicos = cursor.fetchall()
    
    print("\nTécnicos disponíveis:")
    for t in tecnicos:
        print(f"{t[0]}. {t[1]}")
    
    tecnico_id = int(input("ID do técnico responsável: "))
    
    sql = """INSERT INTO chamados 
             (equipamento, problema, nivel, tecnico_id) 
             VALUES (%s, %s, %s, %s)"""
    
    cursor.execute(sql, (equipamento, problema, nivel, tecnico_id))
    conn.commit()
    print("✅ Chamado criado com sucesso!")
    conn.close()

def listar_chamados():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.id, c.equipamento, c.nivel, t.nome, c.data_abertura 
        FROM chamados c 
        LEFT JOIN tecnicos t ON c.tecnico_id = t.id 
        WHERE c.status = 'Aberto'
    """)
    chamados = cursor.fetchall()
    
    print("\n--- CHAMADOS ABERTOS ---")
    for ch in chamados:
        print(f"ID: {ch[0]} | Equip: {ch[1]} | Nível: {ch[2]} | Técnico: {ch[3]} | Data: {ch[4]}")
    conn.close()

def finalizar_chamado():
    listar_chamados()
    chamado_id = input("\nDigite o ID do chamado para finalizar: ")
    
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE chamados SET status='Finalizado', data_fechamento=NOW() WHERE id = %s", (chamado_id,))
    conn.commit()
    print("✅ Chamado finalizado!")
    conn.close()

def ranking_tecnicos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT t.nome, COUNT(c.id) as quantidade 
        FROM tecnicos t 
        LEFT JOIN chamados c ON t.id = c.tecnico_id 
        GROUP BY t.id, t.nome 
        ORDER BY quantidade DESC
    """)
    ranking = cursor.fetchall()
    
    print("\n--- RANKING DOS TÉCNICOS ---")
    for pos, (nome, qtd) in enumerate(ranking, 1):
        print(f"{pos}º - {nome}: {qtd} chamados")
    conn.close()

def dashboard():
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM chamados WHERE status = 'Aberto'")
    abertos = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM chamados WHERE status = 'Finalizado'")
    finalizados = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM chamados")
    total = cursor.fetchone()[0]
    
    print("\n" + "="*30)
    print("           DASHBOARD")
    print("="*30)
    print(f"Total de chamados: {total}")
    print(f"Chamados abertos: {abertos}")
    print(f"Chamados finalizados: {finalizados}")
    print(f"Taxa de resolução: {finalizados/total*100:.1f}% " if total > 0 else "Taxa de resolução: 0%")
    print("="*30)
    conn.close()

# ==================== EXECUÇÃO ====================
if __name__ == "__main__":
    menu()