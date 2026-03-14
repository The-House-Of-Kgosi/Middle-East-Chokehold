# ⚓ The Hormuz Cascade
### Strait of Hormuz Supply Chain Vulnerability · Price Cascade Modelling · SA Impact Analysis

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![Domain](https://img.shields.io/badge/Domain-Supply%20Chain%20%7C%20Geopolitics%20%7C%20Commodities-navy)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## Thesis

> *The Strait of Hormuz is not merely an oil chokepoint. It is a **global cost-of-living chokepoint**. A closure of even 7–14 days does not simply raise fuel prices — it triggers a non-linear cascade across every node of the global supply chain simultaneously. Prices spike within days. Normalisation takes months to years. Because fertilizer is a once-per-season agricultural input, even a brief disruption can propagate food price inflation forward by an entire growing cycle — 6 to 12 months of elevated food costs from a fortnight of disruption.*

> *South Africa is doubly exposed: as a net oil importer with 52% of crude sourced from the Middle East, and as an economy where food constitutes 30–35% of low-income household spending — with an additional Rand depreciation multiplier that amplifies every dollar-denominated commodity shock.*

---

## The Transmission Chain

```
Hormuz Closure
     │
     ▼
Oil Supply Shock (+18% to +85%)
     │
     ├──► LNG / Natural Gas (+22% to +110%)
     │         │
     │         ▼
     │    Ammonia Production Cost (+28% to +140%)
     │         │
     │         ▼
     │    Urea / DAP Fertilizer (+32% to +155%)
     │         │
     │         ▼
     │    Crop Input Costs → Planting Delay
     │         │
     │         ▼  [6–12 month lag]
     │    Food Commodity Prices: Wheat (+12%–+68%)
     │                           Maize (+14%–+78%)
     │                           Soy   (+10%–+58%)
     │
     ├──► Shipping / Freight (+45% to +280%)
     │    [Baltic Dirty Tanker Index, war risk premium]
     │
     └──► SA-Specific Impact
          — ZAR depreciates -4.5% to -28%
          — SA fuel price +8% to +52%
          — SA food CPI +3.2pp to +28.5pp
          — SA headline CPI +1.8pp to +16.2pp
```

---

## The Fertilizer Season Lag — The Hidden Long Tail

This is the project's most analytically important finding. A 14-day closure that coincides with South Africa's fertilizer procurement window (July–October) delays an entire maize production cycle:

| Event | Timing |
|---|---|
| Hormuz closure | Day 1–14 |
| Oil/gas price spike | Week 1–2 |
| Fertilizer price rises | Week 2–4 |
| Farmers delay/reduce fertilizer purchases | Month 1–2 |
| Reduced application → lower yield forecast | Month 2–4 |
| Food price inflation | Month 8–14 |
| Normalisation begins | Month 14–18 |

**A 14-day closure produces 18 months of food price consequences.**

---

## Scenarios Modelled

| Scenario | Duration | Oil Shock | Urea Shock | SA Food CPI | Normalisation |
|---|---|---|---|---|---|
| **S1: Credible Incident** | 7 days | +18% | +32% | +3.2pp | ~3 months |
| **S2: Prolonged Standoff** | 30 days | +42% | +75% | +11.5pp | ~8 months |
| **S3: Full Conflict** | 90 days | +85% | +155% | +28.5pp | ~19 months |

---

## Outputs & Visualisations

### Chart 1: Hormuz Strategic Overview
Transit volumes, country dependencies, LNG market share, fertilizer gas dependency, SA oil import sources, SA food basket energy exposure.

![Hormuz Overview](images/01_hormuz_overview.png)

---

### Chart 2: The Cascade Mechanism
Price shock at each transmission node for all three scenarios, with cascade flow arrows.

![Cascade Mechanism](images/02_cascade_mechanism.png)

---

### Chart 3: Price Time Profiles
Asymmetric price paths — fast spike, slow normalisation — for oil, fertilizer, food, shipping and SA food CPI.

![Time Profiles](images/03_time_profiles.png)

---

### Chart 4: Fertilizer Season Lag
SA maize production calendar overlaid with disruption timing, and the 18-month propagation timeline from a 14-day closure.

![Fertilizer Lag](images/04_fertilizer_lag.png)

---

### Chart 5: SA-Specific Impact
SA fuel and Rand impact, CPI basket decomposition, low-income food basket pricing, and headline vs food CPI divergence.

![SA Impact](images/05_sa_impact.png)

---

### Chart 6: Historical Validation
Model calibration against Iran Revolution, Iran-Iraq Tanker War, Gulf War, Aramco 2019 attack, Russia-Ukraine energy crisis.

![Historical Validation](images/06_historical_validation.png)

---

### Chart 7: Scenario Dashboard
All 12 transmission channels compared across all three scenarios in a single executive summary view.

![Scenario Dashboard](images/07_scenario_dashboard.png)

---

## Key Findings

```
1. A 7-DAY closure adds +18% to oil, +32% to urea, +3.2pp to SA food CPI
   — and takes 3 months to normalise despite only 7 days of disruption.

2. SHIPPING is the most amplified channel: +45% to +280%
   — war risk insurance premiums compound even before a shot is fired.

3. AMMONIA/UREA shocks EXCEED oil shocks as a % — because natural
   gas (LNG) is the primary input and Qatar supplies 25% of global LNG
   through the same strait.

4. SA's RAND DEPRECIATION amplifies every shock:
   A 30-day closure adds +12% to the dollar cost of oil AND weakens
   the Rand by 12% — a compounded pass-through to pump prices.

5. FOOD INFLATION OUTLASTS OIL INFLATION by 6–12 months in every
   scenario due to the fertilizer-planting-harvest agricultural cycle.

6. For SA's LOW-INCOME MAJORITY, food CPI IS the lived inflation rate.
   A +11.5pp food CPI shock from a 30-day closure is economically
   equivalent to a wage cut of the same magnitude.

7. HISTORICALLY: Even a 1-day event (Aramco drone attack, 2019)
   sustained elevated prices for 2 months. The spike-to-normalisation
   ratio is deeply asymmetric across all historical precedents.
```

---

## South Africa's Unique Vulnerability

| Factor | Why It Amplifies the Impact |
|---|---|
| 52% Middle East oil imports | Direct crude supply exposure |
| Rand as emerging market currency | Depreciates sharply on global risk-off |
| No strategic petroleum reserve | Cannot buffer supply shocks |
| Food = 30–35% of low-income spending | Food CPI is lived inflation |
| Maize-dependent staple diet | Fertilizer shock hits the most consumed food |
| Net fertilizer importer | Can't substitute domestic production |

---

## Historical Precedents

| Event | Duration | Oil Shock | Food Impact | Price Duration |
|---|---|---|---|---|
| Iran Revolution (1979) | 365 days | +150% | +45% | 36 months |
| Iran-Iraq Tanker War (1984–88) | 4 years | +14% | +12% | 18 months |
| Gulf War I (1990–91) | 180 days | +122% | +28% | 12 months |
| Aramco Attack (2019) | 1 day | +13% | +5% | 2 months |
| Russia-Ukraine (2022) | 365 days | +63% | +34% | 18 months |

---

## How to Run

```bash
git clone https://github.com/KgosietsileMokoena/hormuz-cascade.git
cd hormuz-cascade
pip install -r requirements.txt
python hormuz_cascade.py
```

---

## Project Structure

```
hormuz-cascade/
│
├── hormuz_cascade.py              # Full analysis pipeline
├── requirements.txt
├── README.md
├── hormuz_historical_events.csv   # Historical precedents dataset
│
└── images/
    ├── 01_hormuz_overview.png
    ├── 02_cascade_mechanism.png
    ├── 03_time_profiles.png
    ├── 04_fertilizer_lag.png
    ├── 05_sa_impact.png
    ├── 06_historical_validation.png
    └── 07_scenario_dashboard.png
```

---

## Skills Demonstrated

- **Supply Chain Analysis**: Multi-node cascade modelling, bottleneck analysis, transmission elasticities
- **Geopolitical Risk**: Scenario analysis, historical calibration, asymmetric risk modelling
- **Commodity Markets**: Oil, LNG, fertilizer, food commodity price dynamics
- **Time Series Modelling**: Asymmetric price path modelling, lag effects, normalisation curves
- **SA Market Context**: Rand dynamics, CPI basket composition, food security analysis
- **Data Visualisation**: 7-chart analytical suite, multi-panel dashboards, scenario comparisons
- **Python**: NumPy, Pandas, Matplotlib, SciPy

---

## References

- EIA Short-Term Energy Outlook (2023/2024)
- IEA Oil Market Report — Hormuz chokepoint data
- IMF Commodity Price Database (Primary Commodity Prices)
- FAO Food Price Index (FFPI) — historical data
- World Bank Pink Sheet — commodity price history
- USDA WASDE — wheat, maize, soy supply/demand
- Baltic Exchange Dirty Tanker Index — freight cost history
- Stats SA CPI Basket Weights (2023 rebasing)
- SARB Quarterly Bulletin — ZAR historical data
- Etemad & Luciani (1987) — World Energy Production
- Hamilton, J.D. (2009) — *Causes and Consequences of Oil Shocks*
- Baumeister & Kilian (2016) — *Forty Years of Oil Price Fluctuations*

---

## Author

**Kgosietsile Mpho Mokoena**
📧 Kgosi.m.mokoena@outlook.com
📍 Johannesburg, South Africa
🎓 BA PPE — University of South Africa (Expected 2027)

*Certifications: AI in Supply Chain (AI CERTs) · Supply Chain Excellence (Rutgers) · Risk Management (NYIF) · Yale Financial Markets · Rice Investment & Portfolio Management · HSE Emerging Markets Economics · Google Data Analytics*
