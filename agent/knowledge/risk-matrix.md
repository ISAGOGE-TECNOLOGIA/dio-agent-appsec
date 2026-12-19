# Matriz de Risco (AppSec)

## Escalas
- Impacto (CIA): 1=Baixo, 2=Médio, 3=Alto
- Probabilidade: 1=Baixa, 2=Média, 3=Alta

## Cálculo da Severidade
Severidade = Impacto × Probabilidade

| Produto | Severidade |
| :--- | :--- |
| 1–2 | Baixa |
| 3–4 | Média |
| 6 | Alta |
| 9 | Crítica |

## Mapeamento CVSS qualitativo (referência)
- 0.1–3.9 Baixa | 4.0–6.9 Média | 7.0–8.9 Alta | 9.0–10.0 Crítica

## Regra de contexto
- Ambiente de laboratório sem dados reais e sem exposição pública reduz Probabilidade em 1 nível (mínimo 1).
- Se houver rota pública + dados sensíveis, Probabilidade não pode ser menor que 2.