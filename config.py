# ===========================================================================================
# ARQUIVO: config.py
# DESCRIÇÃO: Arquivo de configurações globais do jogo. Contém constantes de tamanho de tela,
#            cores em RGB, velocidades, FPS e outros valores que precisam ser ajustáveis.
# ===========================================================================================

# ===== CONFIGURAÇÕES DE TELA =====
LARGURA_TELA = 800
ALTURA_TELA = 600
TITULO_JANELA = "Jogo Atari - Naves e Asteroides"
FPS = 60

# ===== CORES (Formato RGB) =====
PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERMELHO = (255, 0, 0)
AZUL = (0, 100, 255)
CINZA = (128, 128, 128)
AMARELO = (255, 255, 0)
VERDE = (0, 255, 0)

# ===== CONFIGURAÇÕES DA NAVE =====
VELOCIDADE_NAVE = 5  # Pixels por frame de movimento
TAMANHO_NAVE_LARGURA = 50
TAMANHO_NAVE_ALTURA = 40

# ===== CONFIGURAÇÕES DO PROJÉTIL =====
VELOCIDADE_PROJETIL = 7  # Pixels por frame (movimento para cima)
TAMANHO_PROJETIL_LARGURA = 5
TAMANHO_PROJETIL_ALTURA = 15

# ===== CONFIGURAÇÕES DO ASTEROIDE =====
VELOCIDADE_ASTEROIDE_INICIAL = 2  # Pixels por frame (movimento para baixo)
TAMANHO_ASTEROIDE = 30  # Raio aproximado do asteroide
TAXA_SPAWN_ASTEROIDE = 0.02  # Probabilidade (0-1) de um asteroide surgir a cada frame

# ===== CONFIGURAÇÕES DE PONTUAÇÃO E DIFICULDADE =====
PONTOS_POR_ASTEROIDE = 10  # Pontos ganhos ao destruir um asteroide
INTERVALO_AUMENTO_DIFICULDADE = 50  # A cada 50 pontos, aumenta a dificuldade
INCREMENTO_VELOCIDADE_ASTEROIDE = 0.5  # Quanto a velocidade aumenta a cada intervalo

# ===== CONFIGURAÇÕES DE FONTE =====
TAMANHO_FONTE_PEQUENA = 24
TAMANHO_FONTE_MEDIA = 36
TAMANHO_FONTE_GRANDE = 72
COR_FONTE = BRANCO
