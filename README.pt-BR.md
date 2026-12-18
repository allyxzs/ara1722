<p align="center"><img src="assets/demo.gif" alt="ARA 1722 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1722 logo" width="120"></p>

# ARA 1722 — Planejador de Hidratação

**Beba com plano, não com pânico — sua garrafa, medida.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1722/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1722 estima a taxa de suor a partir de intensidade e temperatura (ou usa sua taxa medida) e planeja quanto beber antes, durante e depois: ingestão horária com teto, goles a cada 15 minutos, garrafas de 750 ml para levar, sódio perdido vs. a repor e alertas honestos quando o déficit ou o calor apertam.

- Medidor de garrafa com controle explorador e linha do tempo de goles a cada 15 minutos
- Matemática de suor, déficit (% da massa corporal) e eletrólitos, totalmente testável
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística

## Interface

![ARA 1722](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1722 demo
./bin/ara1722 plan exemplo/sessao.json
./bin/ara1722 grafico assets/grafico.svg
./bin/ara1722 serve   # http://127.0.0.1:17220
make check
```

## Demo determinística

```text
ARA 1722 — Hydration Planner (demo, 2026-12-18)
session 120 min · 28 C · hard · 70 kg
sweat rate 1.36 L/h · sweat loss 2.73 L
before 350 ml · during 1.60 L (0.80 L/h, 200 ml every 15 min)
bottles of 750 ml to carry: 3
deficit 1.13 L (1.6% of body mass) · after 1.58 L
sodium lost ~2182 mg · sodium in drink ~800 mg
warning: ok
```

## Exemplo de entrada

[`exemplo/sessao.json`](exemplo/sessao.json) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1722","porta":17220}` |
| GET | `/api/demo` | demo determinística |
| POST | `/api/plan` | analisa seu JSON |

## Testes

```bash
make test
make check   # testes + diff do gráfico byte a byte + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

Limites honestos: taxa de suor e sódio são estimativas de planejamento, não medições do seu corpo. Isto não substitui orientação médica — tontura, confusão, vômito ou parar de suar no calor significa parar e procurar atendimento. Nunca force líquidos além do teto: hiper-hidratação também é perigosa.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
