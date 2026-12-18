<p align="center"><img src="assets/demo.gif" alt="ARA 1722 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1722 logo" width="120"></p>

# ARA 1722 — Planificador de Hidratación

**Bebe con un plan, no con pánico — tu botella, medida.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1722/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1722 estima la tasa de sudor según intensidad y temperatura (o usa tu tasa medida) y planifica cuánto beber antes, durante y después: ingesta por hora con tope, sorbos cada 15 minutos, botellas de 750 ml para llevar, sodio perdido frente a sodio a reponer y avisos honestos cuando el déficit o el calor aprietan.

- Medidor de botella con control explorador y línea de sorbos cada 15 minutos
- Matemática de sudor, déficit (% de masa corporal) y electrolitos, totalmente comprobable
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1722](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python 3, standard library only)

```bash
./bin/ara1722 demo
./bin/ara1722 plan exemplo/sessao.json
./bin/ara1722 grafico assets/grafico.svg
./bin/ara1722 serve   # http://127.0.0.1:17220
make check
```

## Demo determinista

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

## Ejemplo de entrada

[`exemplo/sessao.json`](exemplo/sessao.json) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1722","porta":17220}` |
| GET | `/api/demo` | demo determinista |
| POST | `/api/plan` | analiza tu JSON |

## Pruebas

```bash
make test
make check   # pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Corre solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN por defecto, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Límites honestos: la tasa de sudor y el sodio son estimaciones de planificación, no mediciones de tu cuerpo. Esto no sustituye el consejo médico: mareos, confusión, vómitos o dejar de sudar con calor significa parar y buscar atención. Nunca fuerces líquidos más allá del tope: la sobrehidratación también es peligrosa.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
