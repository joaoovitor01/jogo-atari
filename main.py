# ===========================================================================================
# ARQUIVO: main.py
# DESCRIÇÃO: Arquivo principal do jogo. Gerencia a inicialização do Pygame, o loop 
#            principal, eventos do teclado, colisões, pontuação, dificuldade progressiva,
#            tela de game over e reinicialização.
# ===========================================================================================

import pygame
import random
from config import *
from sprites import Nave, Projetil, Asteroide

# ===========================================================================================
# FUNÇÃO: inicializar_pygame()
# RESPONSABILIDADE: Configurar e inicializar o Pygame, criar a janela e o relógio.
# ===========================================================================================
def inicializar_pygame():
    """
    Inicializa o Pygame e cria a janela principal do jogo.
    
    Retorno:
        tuple: (tela, relógio) - Objeto da tela e relógio para controlar FPS
    """
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption(TITULO_JANELA)
    relógio = pygame.time.Clock()
    return tela, relógio

# ===========================================================================================
# FUNÇÃO: resetar_jogo()
# RESPONSABILIDADE: Resetar todos os valores e grupos de sprites para recomeçar o jogo.
# ===========================================================================================
def resetar_jogo():
    """
    Reseta o jogo para um estado inicial, limpando sprites e zerando pontuação.
    
    Retorno:
        dict: Dicionário com os dados reinicializados do jogo
    """
    # Criar grupos de sprites
    grupo_nave = pygame.sprite.Group()
    grupo_projetis = pygame.sprite.Group()
    grupo_asteroides = pygame.sprite.Group()
    
    # Criar a nave no centro-bottom da tela
    nave = Nave(LARGURA_TELA // 2, ALTURA_TELA - 50)
    grupo_nave.add(nave)
    
    # Inicializar variáveis de controle
    estado_jogo = {
        'nave': nave,
        'grupo_nave': grupo_nave,
        'grupo_projetis': grupo_projetis,
        'grupo_asteroides': grupo_asteroides,
        'pontuacao': 0,
        'velocidade_asteroide': VELOCIDADE_ASTEROIDE_INICIAL,
        'jogo_rodando': True,
        'contador_spawn': 0
    }
    
    return estado_jogo

# ===========================================================================================
# FUNÇÃO: gerar_asteroide()
# RESPONSABILIDADE: Criar um novo asteroide em posição aleatória no topo da tela.
# ===========================================================================================
def gerar_asteroide(grupo_asteroides, velocidade_atual):
    """
    Gera um novo asteroide com posição X aleatória no topo da tela.
    
    Argumentos:
        grupo_asteroides (pygame.sprite.Group): Grupo onde adicionar o asteroide
        velocidade_atual (float): Velocidade atual dos asteroides
    """
    x_aleatorio = random.randint(TAMANHO_ASTEROIDE, LARGURA_TELA - TAMANHO_ASTEROIDE)
    y_inicio = -TAMANHO_ASTEROIDE * 2  # Começar acima da tela
    asteroide = Asteroide(x_aleatorio, y_inicio, velocidade_atual)
    grupo_asteroides.add(asteroide)

# ===========================================================================================
# FUNÇÃO: processar_eventos()
# RESPONSABILIDADE: Captar eventos do teclado (espaço para disparar, R para reiniciar, etc).
# ===========================================================================================
def processar_eventos(nave, grupo_projetis, estado_jogo):
    """
    Processa eventos do Pygame como pressionamento de teclas.
    
    Argumentos:
        nave (Nave): Objeto da nave do jogador
        grupo_projetis (pygame.sprite.Group): Grupo de projéteis
        estado_jogo (dict): Dicionário com estado atual do jogo
    
    Retorno:
        bool: False se deve fechar o jogo, True caso contrário
    """
    for evento in pygame.event.get():
        # Fechar a janela com X
        if evento.type == pygame.QUIT:
            return False
        
        # Pressionar ESPAÇO para disparar (apenas se o jogo está rodando)
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE and estado_jogo['jogo_rodando']:
                nave.disparar(grupo_projetis)
            
            # Pressionar R para reiniciar quando game over
            if evento.key == pygame.K_r and not estado_jogo['jogo_rodando']:
                novo_estado = resetar_jogo()
                estado_jogo.update(novo_estado)
    
    return True

# ===========================================================================================
# FUNÇÃO: atualizar_jogo()
# RESPONSABILIDADE: Atualizar posições de sprites, gerar asteroides, detectar colisões
#                   e gerenciar pontuação e dificuldade.
# ===========================================================================================
def atualizar_jogo(estado_jogo):
    """
    Atualiza a lógica do jogo: movimento de sprites, geração de asteroides,
    colisões, pontuação e dificuldade progressiva.
    
    Argumentos:
        estado_jogo (dict): Dicionário com estado atual do jogo
    """
    if not estado_jogo['jogo_rodando']:
        return
    
    # ===== ATUALIZAR POSIÇÕES =====
    # Atualizar nave (movimento controlado pelo jogador)
    estado_jogo['nave'].atualizar()
    
    # Atualizar todos os projéteis
    for projetil in estado_jogo['grupo_projetis']:
        projetil.atualizar()
    
    # Atualizar todos os asteroides
    for asteroide in estado_jogo['grupo_asteroides']:
        asteroide.atualizar()
    
    # ===== GERAR NOVOS ASTEROIDES =====
    # A cada frame, há uma pequena chance de gerar um novo asteroide
    if random.random() < TAXA_SPAWN_ASTEROIDE:
        gerar_asteroide(estado_jogo['grupo_asteroides'], estado_jogo['velocidade_asteroide'])
    
    # ===== DETECTOR DE COLISÕES: Projétil + Asteroide =====
    # Se um projétil colidir com um asteroide, ambos são destruídos
    colisoes = pygame.sprite.groupcollide(estado_jogo['grupo_projetis'], 
                                          estado_jogo['grupo_asteroides'], 
                                          True, True)  # True, True = ambos são removidos
    
    # Para cada colisão (projétil + asteroide destruído), aumentar pontuação
    for colisao in colisoes:
        estado_jogo['pontuacao'] += PONTOS_POR_ASTEROIDE
        
        # ===== LÓGICA DE DIFICULDADE PROGRESSIVA =====
        # A cada 'INTERVALO_AUMENTO_DIFICULDADE' pontos, aumentar velocidade dos asteroides
        if estado_jogo['pontuacao'] % INTERVALO_AUMENTO_DIFICULDADE == 0:
            estado_jogo['velocidade_asteroide'] += INCREMENTO_VELOCIDADE_ASTEROIDE
    
    # ===== DETECTOR DE COLISÕES: Asteroide + Nave =====
    # Se um asteroide colidir com a nave, o jogo termina
    colisoes_nave = pygame.sprite.spritecollide(estado_jogo['nave'], 
                                                estado_jogo['grupo_asteroides'], 
                                                False)  # False = não remove o asteroide
    
    if colisoes_nave:
        estado_jogo['jogo_rodando'] = False  # Fim de jogo
    
    # ===== VERIFICAR SE ASTEROIDE ATINGIU O FUNDO =====
    # Se um asteroide atingir o fundo da tela, o jogo termina
    for asteroide in estado_jogo['grupo_asteroides']:
        if asteroide.fora_da_tela():
            estado_jogo['jogo_rodando'] = False  # Fim de jogo
            break

# ===========================================================================================
# FUNÇÃO: renderizar()
# RESPONSABILIDADE: Desenhar todos os sprites, pontuação e telas (jogo/game over).
# ===========================================================================================
def renderizar(tela, estado_jogo):
    """
    Renderiza a tela do jogo, incluindo sprites, pontuação e mensagens.
    
    Argumentos:
        tela (pygame.Surface): Superfície da janela para desenhar
        estado_jogo (dict): Dicionário com estado atual do jogo
    """
    # Limpar tela com fundo preto
    tela.fill(PRETO)
    
    # ===== DESENHAR SPRITES =====
    # Desenhar a nave
    estado_jogo['grupo_nave'].draw(tela)
    
    # Desenhar todos os projéteis
    estado_jogo['grupo_projetis'].draw(tela)
    
    # Desenhar todos os asteroides
    estado_jogo['grupo_asteroides'].draw(tela)
    
    # ===== DESENHAR PONTUAÇÃO (Canto Superior Esquerdo) =====
    fonte_pontuacao = pygame.font.Font(None, TAMANHO_FONTE_PEQUENA)
    texto_pontuacao = fonte_pontuacao.render(f"Pontuação: {estado_jogo['pontuacao']}", True, BRANCO)
    tela.blit(texto_pontuacao, (10, 10))
    
    # ===== DESENHAR VELOCIDADE ATUAL DOS ASTEROIDES (Info de Dificuldade) =====
    texto_velocidade = fonte_pontuacao.render(f"Velocidade: {estado_jogo['velocidade_asteroide']:.1f}", True, CINZA)
    tela.blit(texto_velocidade, (10, 50))
    
    # ===== TELA DE GAME OVER =====
    if not estado_jogo['jogo_rodando']:
        # Criar fonte grande para "GAME OVER"
        fonte_game_over = pygame.font.Font(None, TAMANHO_FONTE_GRANDE)
        texto_game_over = fonte_game_over.render("GAME OVER", True, VERMELHO)
        rect_game_over = texto_game_over.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 - 80))
        tela.blit(texto_game_over, rect_game_over)
        
        # Exibir pontuação final
        fonte_final = pygame.font.Font(None, TAMANHO_FONTE_MEDIA)
        texto_final = fonte_final.render(f"Pontuação Final: {estado_jogo['pontuacao']}", True, AMARELO)
        rect_final = texto_final.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 20))
        tela.blit(texto_final, rect_final)
        
        # Mensagem de instrução para reiniciar
        fonte_instrucao = pygame.font.Font(None, TAMANHO_FONTE_PEQUENA)
        texto_instrucao = fonte_instrucao.render("Pressione 'R' para reiniciar", True, VERDE)
        rect_instrucao = texto_instrucao.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2 + 100))
        tela.blit(texto_instrucao, rect_instrucao)
    
    # Atualizar a exibição
    pygame.display.flip()

# ===========================================================================================
# FUNÇÃO: loop_principal()
# RESPONSABILIDADE: Loop principal do jogo que coordena atualização, renderização e eventos.
# ===========================================================================================
def loop_principal():
    """
    Executa o loop principal do jogo até que o usuário feche a janela.
    """
    # Inicializar Pygame
    tela, relógio = inicializar_pygame()
    
    # Resetar estado do jogo (primeira execução)
    estado_jogo = resetar_jogo()
    
    # Flag para controlar se o programa deve continuar rodando
    executando = True
    
    # ===== LOOP PRINCIPAL =====
    while executando:
        # Processar eventos (teclado, fechar janela, etc)
        executando = processar_eventos(estado_jogo['nave'], estado_jogo['grupo_projetis'], estado_jogo)
        
        # Atualizar lógica do jogo
        atualizar_jogo(estado_jogo)
        
        # Renderizar a tela
        renderizar(tela, estado_jogo)
        
        # Controlar FPS (Quadros por Segundo)
        relógio.tick(FPS)
    
    # Encerrar Pygame
    pygame.quit()

# ===========================================================================================
# PONTO DE ENTRADA: Executar o jogo
# ===========================================================================================
if __name__ == "__main__":
    loop_principal()
