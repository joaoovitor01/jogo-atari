# ===========================================================================================
# ARQUIVO: sprites.py
# DESCRIÇÃO: Contém as classes que representam os objetos do jogo usando herança de
#            pygame.sprite.Sprite. Inclui: Nave (jogador), Projetil (tiro) e Asteroide.
# ===========================================================================================

import pygame
import random
from config import *

# ===========================================================================================
# CLASSE: Nave (Nave do Jogador)
# RESPONSABILIDADE: Gerenciar a nave que é controlada pelo jogador, incluindo movimento
#                   (esquerda/direita), limitação de bordas e disparos de projéteis.
# ===========================================================================================
class Nave(pygame.sprite.Sprite):
    def __init__(self, x, y):
        """
        Inicializa a nave do jogador.
        
        Argumentos:
            x (int): Posição X inicial da nave
            y (int): Posição Y inicial da nave
        """
        super().__init__()
        
        # Criar uma superfície retangular para representar a nave (será desenhada como um triângulo)
        self.image = pygame.Surface((TAMANHO_NAVE_LARGURA, TAMANHO_NAVE_ALTURA), pygame.SRCALPHA)
        pygame.draw.polygon(self.image, AZUL, [(25, 0), (0, 40), (50, 40)])  # Triângulo azul
        
        # Define o retângulo de colisão da nave
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        
        # Velocidade e direção
        self.velocidade_x = 0
    
    def atualizar(self):
        """
        Atualiza a posição da nave baseado em entrada do teclado.
        Limita a nave para não sair das bordas da tela.
        """
        # Captar entrada do teclado
        teclas = pygame.key.get_pressed()
        
        # Movimento para esquerda (seta esquerda)
        if teclas[pygame.K_LEFT]:
            self.velocidade_x = -VELOCIDADE_NAVE
        # Movimento para direita (seta direita)
        elif teclas[pygame.K_RIGHT]:
            self.velocidade_x = VELOCIDADE_NAVE
        # Sem movimento se nenhuma tecla for pressionada
        else:
            self.velocidade_x = 0
        
        # Aplicar velocidade à posição
        self.rect.x += self.velocidade_x
        
        # Limitar a nave às bordas da tela (não deixar sair para os lados)
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > LARGURA_TELA:
            self.rect.right = LARGURA_TELA
    
    def disparar(self, grupo_projetis):
        """
        Cria um novo projétil na posição da nave e o adiciona ao grupo de projéteis.
        
        Argumentos:
            grupo_projetis (pygame.sprite.Group): Grupo onde o projétil será adicionado
        """
        projetil = Projetil(self.rect.centerx, self.rect.top)
        grupo_projetis.add(projetil)

# ===========================================================================================
# CLASSE: Projetil (Tiro/Projétil)
# RESPONSABILIDADE: Gerenciar os projéteis disparados pela nave, incluindo movimento para
#                   cima e destruição automática ao sair da tela.
# ===========================================================================================
class Projetil(pygame.sprite.Sprite):
    def __init__(self, x, y):
        """
        Inicializa um projétil.
        
        Argumentos:
            x (int): Posição X inicial do projétil
            y (int): Posição Y inicial do projétil
        """
        super().__init__()
        
        # Criar uma superfície retangular para representar o projétil (pequeno retângulo branco)
        self.image = pygame.Surface((TAMANHO_PROJETIL_LARGURA, TAMANHO_PROJETIL_ALTURA))
        self.image.fill(AMARELO)  # Cor amarela para o projétil
        
        # Define o retângulo de colisão
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.bottom = y
        
        # Velocidade de movimento (negativa = para cima)
        self.velocidade_y = -VELOCIDADE_PROJETIL
    
    def atualizar(self):
        """
        Atualiza a posição do projétil movendo-o para cima.
        Remove o projétil se ele sair do topo da tela.
        """
        # Mover o projétil para cima
        self.rect.y += self.velocidade_y
        
        # Se o projétil saiu do topo da tela, remove-o (mata-o)
        if self.rect.bottom < 0:
            self.kill()

# ===========================================================================================
# CLASSE: Asteroide
# RESPONSABILIDADE: Gerenciar os asteroides que descem pela tela, incluindo movimento para
#                   baixo, destruição automática ao sair da tela e colisões.
# ===========================================================================================
class Asteroide(pygame.sprite.Sprite):
    def __init__(self, x, y, velocidade):
        """
        Inicializa um asteroide.
        
        Argumentos:
            x (int): Posição X inicial do asteroide
            y (int): Posição Y inicial do asteroide
            velocidade (float): Velocidade de descida do asteroide
        """
        super().__init__()
        
        # Criar uma superfície circular para representar o asteroide (vermelho)
        self.image = pygame.Surface((TAMANHO_ASTEROIDE * 2, TAMANHO_ASTEROIDE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, VERMELHO, (TAMANHO_ASTEROIDE, TAMANHO_ASTEROIDE), TAMANHO_ASTEROIDE)
        
        # Define o retângulo de colisão
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.top = y
        
        # Velocidade de descida (positiva = para baixo)
        self.velocidade_y = velocidade
    
    def atualizar(self):
        """
        Atualiza a posição do asteroide movendo-o para baixo.
        """
        # Mover o asteroide para baixo
        self.rect.y += self.velocidade_y
    
    def fora_da_tela(self):
        """
        Verifica se o asteroide saiu pelo fundo da tela.
        
        Retorno:
            bool: True se o asteroide está abaixo da tela, False caso contrário
        """
        return self.rect.top > ALTURA_TELA
