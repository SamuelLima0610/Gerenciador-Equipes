# ⚽ Separador Justo de Times de Futebol

Um algoritmo inteligente que separa jogadores em times de forma justa, considerando suas notas e posições no futebol.

## 🎯 Características

- **3 Estratégias de Separação**: Escolha a que melhor se adequa ao seu caso
- **Ponderação de Posições**: Cada posição tem um peso diferente baseado em sua importância
- **Análise de Balanceamento**: Verifica o nível de justiça da separação
- **Distribuição Inteligente**: Garante times equilibrados em força

## 📊 Pesos das Posições

```python
{
    "Goleiro": 2.0,        # Crucial para defesa
    "Zagueiro": 1.5,       # Defesa importante
    "Atacante": 1.3,       # Importante para criação de oportunidades
    "Meio-campista": 1.0   # Ligação entre defesa e ataque
}
```

## 🚀 Estratégias Disponíveis

### 1. Snake Draft (93.78% de balanceamento)
Alternância simples entre times. O melhor jogador vai para o time 1, o segundo melhor para o time 2, o terceiro para o time 1, e assim por diante.

```python
times = escolher_estrategia(players, estrategia='snake')
```

### 2. Balanceamento Dinâmico (99.29% de balanceamento) ⭐ **RECOMENDADO**
Aloca cada jogador ao time com menor poder no momento. Garante o melhor balanceamento.

```python
times = escolher_estrategia(players, estrategia='dinamico')
```

### 3. Distribuição Posicional (83.03% de balanceamento)
Distribui jogadores garantindo que cada time tenha uma posição de cada tipo.

```python
times = escolher_estrategia(players, estrategia='posicional')
```

## 💻 Como Usar

### Uso Básico

```python
from separate_teams import escolher_estrategia, players, avaliar_balanceamento

# Separar times usando a estratégia recomendada
times = escolher_estrategia(players, estrategia='dinamico')

# Avaliar o balanceamento
avaliar_balanceamento(times)
```

### Usar com Seus Jogadores

```python
meus_jogadores = [
    {
        "name": "João Silva",
        "position": "Zagueiro",
        "nota": 8.5,
        "vitorias": 10,
        "derrotas": 2
    },
    # ... mais jogadores
]

times = escolher_estrategia(meus_jogadores, estrategia='dinamico')
avaliar_balanceamento(times)
```

## 📈 Resultados do Exemplo

Com a estratégia de Balanceamento Dinâmico:

**TIME 1:**
- Poder Total: 42.20
- Nota Média: 8.12
- Posições: 2x Zagueiro, 1x Atacante, 1x Meio-campista

**TIME 2:**
- Poder Total: 41.90
- Nota Média: 6.88
- Posições: 2x Goleiro, 1x Atacante, 1x Meio-campista

**Balanceamento: 99.29%** ✅

## 🔧 Estrutura do Jogador

```python
{
    "name": str,           # Nome do jogador
    "position": str,       # Zagueiro, Atacante, Meio-campista ou Goleiro
    "nota": float,         # Nota de desempenho (0-10)
    "vitorias": int,       # Número de vitórias
    "derrotas": int        # Número de derrotas
}
```

## 📝 Executar

```bash
python3 separate_teams.py
```

Isto executará as 3 estratégias, mostrará uma comparação e fará uma recomendação.

---

**Desenvolvido com ⚽ para futebol justo!**
