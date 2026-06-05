# 🎮 Jogo Atari 2D - Naves e Asteroides

Um jogo clássico no estilo Atari desenvolvido em **Python** com a biblioteca **Pygame**.

## 📋 Descrição

Neste jogo, você controla uma nave espacial que deve destruir asteroides que caem do topo da tela. Quanto mais asteroides você destruir, maior será sua pontuação e mais difícil o jogo fica! O objetivo é sobreviver o máximo de tempo possível.

## 🎮 Controles

| Controle            | Ação                              |
| ------------------- | --------------------------------- |
| **← Seta Esquerda** | Mover nave para esquerda          |
| **→ Seta Direita**  | Mover nave para direita           |
| **ESPAÇO**          | Disparar projétil                 |
| **R**               | Reiniciar jogo (quando Game Over) |

## 🎯 Objetivos do Jogo

- **Destruir Asteroides**: Cada asteroide destruído = +10 pontos
- **Sobreviver**: Não deixe os asteroides chegarem ao fundo da tela
- **Evitar Colisões**: Não deixe um asteroide colidir com sua nave
- **Dificuldade Progressiva**: A cada 50 pontos, os asteroides descem mais rápido!

## 📊 Mecânicas

### Sistema de Pontuação

- Cada asteroide destruído: **+10 pontos**
- Pontuação final é exibida ao final do jogo

### Dificuldade Progressiva

- A velocidade inicial dos asteroides é de `2 pixels/frame`
- A cada 50 pontos acumulados, a velocidade aumenta em `0.5 pixels/frame`
- Quanto maior a pontuação, mais rápido os asteroides caem!

### Colisões

1. **Projétil + Asteroide**: Ambos desaparecem, +10 pontos
2. **Asteroide + Nave**: Fim de jogo
3. **Asteroide + Fundo da Tela**: Fim de jogo

## 📁 Estrutura do Projeto

```
jogo-atari/
├── main.py          # Arquivo principal - loop do jogo, eventos e colisões
├── config.py        # Configurações globais (tela, cores, velocidades, FPS)
├── sprites.py       # Classes das entidades (Nave, Projetil, Asteroide)
└── README.md        # Este arquivo
```

## 🚀 Como Executar

### Requisitos

- Python 3.7+
- Pygame

### Instalação de Dependências

```bash
pip install pygame
```

### Executar o Jogo

```bash
python main.py
```

## 📝 Detalhes Técnicos

### Arquivo: `config.py`

Contém todas as constantes configuráveis:

- Tamanho da tela: 800x600
- Velocidades (nave, projétil, asteroide)
- Cores em RGB
- FPS: 60
- Taxa de spawn de asteroides
- Pontuação e progressão

### Arquivo: `sprites.py`

Implementa 3 classes principais que herdam de `pygame.sprite.Sprite`:

- **Nave**: Controlada pelo jogador, pode disparar
- **Projetil**: Sobe pela tela até sair
- **Asteroide**: Desce pela tela aleatoriamente

### Arquivo: `main.py`

Contém:

- Loop principal do jogo
- Sistema de eventos (teclado)
- Detecção de colisões (groupcollide)
- Renderização de gráficos
- Tela de Game Over e reinicialização
- Lógica de dificuldade progressiva

## 🎨 Visual

- **Fundo**: Preto
- **Nave**: Triângulo azul (#0064FF)
- **Asteroides**: Círculos vermelhos
- **Projéteis**: Retângulos amarelos
- **Textos**: Brancos, cinzas e vermelhos

## 💡 Dicas de Gameplay

1. Mantenha-se no centro da tela para ter mais tempo de reação
2. Dispare continuamente para eliminar múltiplos asteroides
3. Observe o medidor de velocidade - quanto maior, mais rápido fica!
4. Asteroides aparecem aleatoriamente, então fique atento em toda a largura da tela

## 🔄 Reinicialização

Quando o jogo termina (Game Over), você pode:

- Pressionar **R** para recomeçar com pontuação zerada
- Pressionar **X** para fechar a janela
- A janela NÃO fecha automaticamente após Game Over

## 📚 Aprendizados Utilizados

- **Programação Orientada a Objetos (POO)**: Herança com Sprites
- **Grupos de Sprites**: Gerenciamento eficiente de entidades
- **Detecção de Colisão**: `pygame.sprite.groupcollide()`
- **Renderização**: Sistema de desenho do Pygame
- **Eventos**: Captura de input do teclado
- **Geração Aleatória**: Spawn de asteroides
- **Lógica de Dificuldade**: Ajuste progressivo baseado em pontos

## 🐛 Troubleshooting

**Problema**: "ModuleNotFoundError: No module named 'pygame'"

- **Solução**: Instale o pygame com `pip install pygame`

**Problema**: A nave não se move

- **Solução**: Certifique-se de que pressionar as setas funciona (teste em outro programa)

**Problema**: Asteroides não aparecem

- **Solução**: Espere alguns segundos no início - eles têm spawn aleatório

---

**Desenvolvido em Python com Pygame** 🐍🎮

Aproveite o jogo! 🚀
