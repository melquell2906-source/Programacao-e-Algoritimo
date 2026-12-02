# Sistema de Campeonatos
# Alunos: Isabelle, Julia, Melyssa e Vinicius
# ideia: criar um sistema de jogos

times = []       # times do campeonao
jogadores = []   # informações dos jogadores
partidas = []    # informações dos jogos


# cadastro de times
def cadastrar_time():
    nome = input("Nome do time: ").strip()
    if nome == "":
        print("Nome vazio")
        return
    if nome in times:
        print("Time já existe")
        return
    times.append(nome)
    print("Time cadastrado :)")


# jogadores
def cadastrar_jogador():
    if len(times) == 0:
        print("Cadastre um time primeiro!!!!")
        return
    print("Times:", times)
    time = input("Time do jogador: ").strip()
    if time not in times:
        print("não existe!")
        return

    nome = input("Nome do jogador: ").strip()
    numero = input("Número: ").strip()
    posicao = input("Posição ((ex: GOL/ZAG/LAT/MEI/ATA): ").strip()

    jogador = {"time": time, "nome": nome, "numero": numero, "posicao": posicao}
    jogadores.append(jogador)
    print("Jogador registrado")


# tabela (mata mata kkk)
def criar_tabela():
    if len(times) < 2:
        print("Precisa de pelo menos 2 times!")
        return

    partidas.clear()  
    for i in range(len(times)):
        for j in range(i + 1, len(times)):
            partida = {
                "casa": times[i],
                "fora": times[j],
                "gc": None,
                "gf": None,
                "feita": False
            }
            partidas.append(partida)

    print(f"Tabela criada com {len(partidas)} partidas")


# resultado dos jogos
def registrar_resultado():
    if len(partidas) == 0:
        print("Crie a tabela primeiro!")
        return

    listar_partidas()

    numero = input("Número da partida: ").strip()
    if not numero.isdigit():
        print("Digite um número")
        return

    indice = int(numero) - 1
    if indice < 0 or indice >= len(partidas):
        print("Partida não existe!")
        return

    partida = partidas[indice]
    if partida["feita"]:
        print("Essa partida já foi registrada!")
        return

    gc = input("Gols do mandante: ").strip()
    gf = input("Gols do visitante: ").strip()
    if not gc.isdigit() or not gf.isdigit():
        print("Digite números!")
        return

    partida["gc"] = int(gc)
    partida["gf"] = int(gf)
    partida["feita"] = True
    print("Resultado registrado!")


# !partidas!
def listar_partidas():
    if len(partidas) == 0:
        print("Nenhuma partida.")
        return

    print("\n--- PARTIDAS ---")
    for i in range(len(partidas)):
        p = partidas[i]
        if p["feita"]:
            placar = f"{p['gc']} x {p['gf']}"
        else:
            placar = "- x -"
        print(f"{i+1}. {p['casa']} {placar} {p['fora']}")


def consultar_por_time():
    if len(partidas) == 0:
        print("Nenhuma partida.")
        return

    nome = input("Nome do time: ").strip()
    print(f"\n--- Partidas do {nome} ---")
    achou = False
    for i in range(len(partidas)):
        p = partidas[i]
        if p["casa"] == nome or p["fora"] == nome:
            if p["feita"]:
                placar = f"{p['gc']} x {p['gf']}"
            else:
                placar = "- x -"
            print(f"{i+1}. {p['casa']} {placar} {p['fora']}")
            achou = True
    if not achou:
        print("Nenhuma partida desse time.")


# classificação
def classificacao():
    if len(times) == 0:
        print("Nenhum time cadastrado.")
        return

    # estatística de cada time
    tabela = []
    for nome in times:
        pontos = 0
        vitorias = 0
        empates = 0
        derrotas = 0
        gp = 0
        gc = 0

        for p in partidas:
            if not p["feita"]:
                continue
            if p["casa"] == nome:
                gp += p["gc"]
                gc += p["gf"]
                if p["gc"] > p["gf"]:
                    pontos += 3
                    vitorias += 1
                elif p["gc"] == p["gf"]:
                    pontos += 1
                    empates += 1
                else:
                    derrotas += 1

            elif p["fora"] == nome:
                gp += p["gf"]
                gc += p["gc"]
                if p["gf"] > p["gc"]:
                    pontos += 3
                    vitorias += 1
                elif p["gf"] == p["gc"]:
                    pontos += 1
                    empates += 1
                else:
                    derrotas += 1

        time_info = {
            "nome": nome,
            "pontos": pontos,
            "v": vitorias,
            "e": empates,
            "d": derrotas,
            "gp": gp,
            "gc": gc,
            "sg": gp - gc
        }
        tabela.append(time_info)

    # tabela ((do melhor para o  pior))
    tabela.sort(key=lambda t: (t["pontos"], t["v"], t["sg"], t["gp"]), reverse=True)

    print(f"\n{'Pos':<4}{'Time':<15}{'P':<4}{'V':<4}{'E':<4}{'D':<4}{'GP':<4}{'GC':<4}{'SG'}")
    print("-" * 50)
    for i in range(len(tabela)):
        t = tabela[i]
        print(f"{i+1:<4}{t['nome']:<15}{t['pontos']:<4}{t['v']:<4}"
              f"{t['e']:<4}{t['d']:<4}{t['gp']:<4}{t['gc']:<4}{t['sg']}")


# menu (utilizei a IA para conseguir arrumar!!!)
def main():
    while True:
        print("\n=== SISTEMA DE CAMPEONATOS ===")
        print("1. Cadastrar time")
        print("2. Cadastrar jogador")
        print("3. Criar tabela de partidas")
        print("4. Registrar resultado")
        print("5. Consultar partidas")
        print("6. Ver classificação")
        print("0. Sair")

        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_time()
        elif opcao == "2":
            cadastrar_jogador()
        elif opcao == "3":
            criar_tabela()
        elif opcao == "4":
            registrar_resultado()
        elif opcao == "5":
            print("1. Todas")
            print("2. Por time")
            escolha = input("Escolha: ").strip()
            if escolha == "1":
                listar_partidas()
            elif escolha == "2":
                consultar_por_time()
        elif opcao == "6":
            classificacao()
        elif opcao == "0":
            print("Tchau!")
            break
        else:
            print("Opção inválida!")


main()