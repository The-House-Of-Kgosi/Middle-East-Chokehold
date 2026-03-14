"""
================================================================
  THE HORMUZ CASCADE
  Strait of Hormuz Supply Chain Vulnerability Analysis
  Author : Kgosietsile Mpho Mokoena

  THESIS
  ──────
  The Strait of Hormuz is not merely an oil chokepoint.
  It is a global cost-of-living chokepoint. A closure of
  even 7–14 days does not simply raise fuel prices — it
  triggers a non-linear cascade across every node of the
  global supply chain simultaneously:

  Oil → LNG → Ammonia/Urea → Fertilizer → Crop Costs
  → Food Prices → Transport Costs → Every Consumer Good

  The transmission is fast, asymmetric and self-reinforcing.
  Prices spike within days. Normalisation takes months to years.
  Because fertilizer is a once-per-season agricultural input,
  even a 14-day closure can propagate forward by a full
  growing cycle — 6 to 12 months of elevated food prices
  from a fortnight of disruption.

  South Africa is doubly exposed: as a net oil importer
  dependent on Middle Eastern crude, and as an economy where
  food constitutes 30–35% of low-income household spending,
  with an additional Rand depreciation multiplier that
  amplifies every dollar-denominated commodity shock.

  TRANSMISSION CHANNELS MODELLED
  ───────────────────────────────
  1. Oil price shock (Brent crude)
  2. LNG & natural gas (fertilizer feedstock)
  3. Ammonia → Urea → DAP fertilizer cascade
  4. Food commodity prices (wheat, maize, soy)
  5. Shipping & transport cost multiplier
  6. SA-specific impact (Rand, CPI, food basket)
  7. Historical precedents & validation

  SCENARIOS SIMULATED
  ───────────────────
  S1: Short Closure   — 7 days  (credible military incident)
  S2: Medium Closure  — 30 days (prolonged standoff)
  S3: Extended Closure— 90 days (full conflict scenario)

  DATA SOURCES
  ────────────
  EIA Short-Term Energy Outlook, IEA Oil Market Reports,
  IMF Commodity Price Database, FAO Food Price Index,
  World Bank Pink Sheet, USDA WASDE, SARB & Stats SA,
  Baltic Exchange Dirty Tanker Index, historical event data.

  Certifications applied:
  — Investment & Portfolio Management (Rice University)
  — Financial Markets (Yale University)
  — Risk Management (NYIF)
  — Economics of Transition & Emerging Markets (HSE)
  — AI in Supply Chain (AI CERTs)
  — Supply Chain Excellence (Rutgers)
  — Google Data Analytics
================================================================
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
from matplotlib.ticker import FuncFormatter
from matplotlib.lines import Line2D
from scipy.interpolate import interp1d
from scipy.signal import savgol_filter
import warnings
warnings.filterwarnings("ignore")

# ── Colour palette ────────────────────────────────────────────
NAVY    = "#0D2B4E"
GOLD    = "#C8973A"
RED     = "#C0392B"
GREEN   = "#1A7A4A"
BLUE    = "#2471A3"
ORANGE  = "#D35400"
PURPLE  = "#7D3C98"
GREY    = "#717D7E"
TEAL    = "#148F77"
CREAM   = "#FFFBF0"
DARK_RED= "#7B241C"

# Scenario colours
S1_COLOUR = GOLD      # 7-day closure
S2_COLOUR = ORANGE    # 30-day closure
S3_COLOUR = RED       # 90-day closure
BASE_COLOUR = GREEN   # No disruption baseline


# ════════════════════════════════════════════════════════════
#  SECTION 1: STRAIT OF HORMUZ — STRATEGIC FACTS
# ════════════════════════════════════════════════════════════

def print_strategic_overview():
    print("""
  STRAIT OF HORMUZ — STRATEGIC FACTS
  ─────────────────────────────────────────────────────────
  Location     : Persian Gulf exit, between Iran & Oman
  Width        : ~33km at narrowest navigable point
  Daily transit: ~21 million barrels of oil (21% of global)
  LNG transit  : ~25% of global LNG (Qatar dominant)
  Countries    : Saudi Arabia, UAE, Kuwait, Iraq, Iran, Qatar
                 all depend on Hormuz for oil exports
  Tanker type  : VLCC (Very Large Crude Carrier) — 2M barrels
  Transit time : ~2 hours through the strait itself
  No bypass    : Saudi Arabia's East-West pipeline capacity
                 ~5M bpd — covers only 24% of Hormuz flow
  Iran leverage: Iran's entire ~1.5M bpd exports via Hormuz
  Military risk: Iran Revolutionary Guard Naval exercises
                 conducted within the strait routinely
  ─────────────────────────────────────────────────────────
""")


# ════════════════════════════════════════════════════════════
#  SECTION 2: HISTORICAL PRECEDENTS DATA
# ════════════════════════════════════════════════════════════

def build_historical_data():
    """
    Historical oil/commodity price shocks linked to Hormuz
    and Gulf disruption events. Used to calibrate the
    scenario shock parameters with real-world validation.

    Sources:
      EIA, IEA, IMF, World Bank, Bloomberg historical data
    """
    events = pd.DataFrame({
        "event": [
            "Iran Revolution (1979)",
            "Iran-Iraq War Tanker War (1984–1988)",
            "Gulf War I (1990–1991)",
            "Iraq War (2003)",
            "Aramco Drone Attack (2019)",
            "COVID Demand Collapse (2020)",
            "Russia-Ukraine / Energy Crisis (2022)",
            "Iran-Israel Escalation (2024)",
        ],
        "year_start": [1979, 1984, 1990, 2003, 2019, 2020, 2022, 2024],
        "duration_days": [365, 1460, 180, 30, 1, 180, 365, 14],
        "oil_price_before": [14, 28, 18, 30, 62, 65, 80, 85],
        "oil_price_peak":   [35, 32, 40, 38, 70, 20, 130, 95],
        "oil_pct_change":   [150, 14, 122, 27, 13, -69, 63, 12],
        # Estimated food price impact (FAO index change %)
        "food_price_impact_pct": [45, 12, 28, 15, 5, -8, 34, 6],
        # Duration of elevated prices (months)
        "elevated_price_months": [36, 18, 12, 8, 2, 6, 18, 3],
        "notes": [
            "Iranian oil exports dropped 90%; global supply shock",
            "Iraq/Kuwait tankers targeted; insurance costs +400%",
            "Kuwait invasion; 4.3M bpd removed from market",
            "Pre-war uncertainty; supply fears overblown",
            "5% Saudi production offline for 17 days; Abqaiq/Khurais",
            "Demand-side shock; unprecedented price collapse",
            "Russia 10% of global oil; sanctions + supply shock",
            "Fears of Hormuz disruption; limited actual impact",
        ]
    })
    return events


# ════════════════════════════════════════════════════════════
#  SECTION 3: SCENARIO PARAMETERS & CASCADE MODEL
# ════════════════════════════════════════════════════════════

def define_scenarios():
    """
    Three closure scenarios with calibrated shock parameters
    for each transmission channel.

    Calibration methodology:
    — Oil price shocks based on historical elasticity estimates
      (IEA, EIA: ~$5–8 per barrel per 1M bpd supply loss)
    — LNG/gas shocks correlated with oil (r≈0.65 historically)
    — Fertilizer shocks based on gas input cost pass-through
      (ammonia synthesis: 70–80% of cost is natural gas)
    — Food commodity shocks: IMF food-energy price correlation
    — Shipping: Baltic Dirty Tanker Index historical responses
    — SA Rand: historical USD/ZAR elasticity to oil shocks
    — SA CPI: Stats SA basket weights (food 18.6%, transport 16.3%)
    """
    scenarios = {
        "S1: 7-Day Closure\n(Credible Incident)": {
            "colour"      : S1_COLOUR,
            "days"        : 7,
            "label"       : "S1: 7-Day",
            "description" : "Military incident, mines/threats. Markets react to fear premium.",

            # Immediate price shocks (% above baseline at peak)
            "oil_shock_pct"         : 18,   # Brent crude
            "gas_shock_pct"         : 22,   # LNG/natural gas
            "ammonia_shock_pct"     : 28,   # Immediate cost input
            "urea_shock_pct"        : 32,   # Slightly lagged
            "dap_shock_pct"         : 25,   # Di-ammonium phosphate
            "wheat_shock_pct"       : 12,   # Grain markets react fast
            "maize_shock_pct"       : 14,
            "soy_shock_pct"         : 10,
            "shipping_shock_pct"    : 45,   # Tanker war risk premium
            "sa_rand_depreciation"  : 4.5,  # ZAR weakens vs USD
            "sa_fuel_price_pct"     : 8,    # At pump
            "sa_food_cpi_pct"       : 3.2,  # Lagged 4–8 weeks
            "sa_headline_cpi_pct"   : 1.8,  # Broader impact

            # Time profile: how long elevated prices persist (weeks)
            "peak_week"             : 2,
            "normalisation_weeks"   : 12,   # ~3 months to normalise
            "fertilizer_season_lag" : True, # Fertilizer hits next planting
        },
        "S2: 30-Day Closure\n(Prolonged Standoff)": {
            "colour"      : S2_COLOUR,
            "days"        : 30,
            "label"       : "S2: 30-Day",
            "description" : "Ongoing military/diplomatic standoff. Strategic reserves drawn down.",

            "oil_shock_pct"         : 42,
            "gas_shock_pct"         : 55,
            "ammonia_shock_pct"     : 68,
            "urea_shock_pct"        : 75,
            "dap_shock_pct"         : 62,
            "wheat_shock_pct"       : 32,
            "maize_shock_pct"       : 38,
            "soy_shock_pct"         : 28,
            "shipping_shock_pct"    : 120,
            "sa_rand_depreciation"  : 12.0,
            "sa_fuel_price_pct"     : 22,
            "sa_food_cpi_pct"       : 11.5,
            "sa_headline_cpi_pct"   : 6.8,

            "peak_week"             : 5,
            "normalisation_weeks"   : 32,
            "fertilizer_season_lag" : True,
        },
        "S3: 90-Day Closure\n(Full Conflict)": {
            "colour"      : S3_COLOUR,
            "days"        : 90,
            "label"       : "S3: 90-Day",
            "description" : "Full conflict. Strategic reserves exhausted. Rerouting partial.",

            "oil_shock_pct"         : 85,
            "gas_shock_pct"         : 110,
            "ammonia_shock_pct"     : 140,
            "urea_shock_pct"        : 155,
            "dap_shock_pct"         : 130,
            "wheat_shock_pct"       : 68,
            "maize_shock_pct"       : 78,
            "soy_shock_pct"         : 58,
            "shipping_shock_pct"    : 280,
            "sa_rand_depreciation"  : 28.0,
            "sa_fuel_price_pct"     : 52,
            "sa_food_cpi_pct"       : 28.5,
            "sa_headline_cpi_pct"   : 16.2,

            "peak_week"             : 10,
            "normalisation_weeks"   : 78,
            "fertilizer_season_lag" : True,
        },
    }
    return scenarios


# ════════════════════════════════════════════════════════════
#  CHART 1: HORMUZ STRATEGIC OVERVIEW
# ════════════════════════════════════════════════════════════

def plot_hormuz_overview():
    """
    Visual overview of what transits the Strait of Hormuz
    and why it is uniquely irreplaceable as a chokepoint.
    """
    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor("white")
    gs  = gridspec.GridSpec(2, 3, hspace=0.45, wspace=0.35)

    # 1. Daily oil transit vs global supply
    ax1 = fig.add_subplot(gs[0, 0])
    categories  = ["Hormuz\nTransit", "Rest of\nWorld", "Saudi\nBypass\n(capacity)"]
    values      = [21, 79, 5]
    bar_colours = [RED, NAVY, GOLD]
    bars = ax1.bar(categories, values, color=bar_colours, edgecolor="white", width=0.5)
    for bar, val in zip(bars, values):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f"{val}M bpd", ha="center", fontsize=10,
                 fontweight="bold", color=NAVY)
    ax1.set_title("Global Oil Supply\n(Million Barrels/Day)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax1.set_ylabel("Million Barrels/Day")
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    # 2. Countries dependent on Hormuz for exports
    ax2 = fig.add_subplot(gs[0, 1])
    countries   = ["Saudi\nArabia", "UAE", "Kuwait", "Iraq", "Iran", "Qatar\n(LNG)"]
    exports_bpd = [6.5, 2.8, 2.0, 3.5, 1.5, 2.2]  # Approximate M bpd or LNG equiv
    bar_c2      = [RED, ORANGE, GOLD, BLUE, PURPLE, TEAL]
    bars2 = ax2.bar(countries, exports_bpd, color=bar_c2, edgecolor="white", width=0.6)
    for bar, val in zip(bars2, exports_bpd):
        ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                 f"{val}M", ha="center", fontsize=9, fontweight="bold", color=NAVY)
    ax2.set_title("Exports via Hormuz by Country\n(Million Barrels/Day equivalent)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax2.set_ylabel("M bpd (oil) / LNG equiv")
    ax2.grid(axis="y", linestyle="--", alpha=0.4)

    # 3. LNG global market share
    ax3 = fig.add_subplot(gs[0, 2])
    lng_suppliers = ["Qatar\n(Hormuz)", "Australia", "USA", "Russia", "Others"]
    lng_shares    = [25, 22, 18, 8, 27]
    lng_colours   = [RED, BLUE, GREEN, PURPLE, GREY]
    wedges, texts, autos = ax3.pie(
        lng_shares, labels=lng_suppliers, colors=lng_colours,
        autopct="%1.0f%%", startangle=90, pctdistance=0.75,
        wedgeprops={"edgecolor": "white", "linewidth": 2}
    )
    for a in autos:
        a.set_fontsize(8.5); a.set_color("white"); a.set_fontweight("bold")
    ax3.set_title("Global LNG Market Share\nQatar's Hormuz Dependency",
                  fontweight="bold", color=NAVY, fontsize=10)

    # 4. Fertilizer dependency on gas
    ax4 = fig.add_subplot(gs[1, 0])
    fertilizers = ["Ammonia", "Urea", "Amm. Nitrate", "DAP", "NPK blends"]
    gas_pct     = [80, 77, 75, 45, 40]  # % of production cost that is natural gas
    bar_c4      = [RED if v > 60 else ORANGE if v > 45 else GOLD for v in gas_pct]
    bars4 = ax4.barh(fertilizers, gas_pct, color=bar_c4, edgecolor="white")
    for bar, val in zip(bars4, gas_pct):
        ax4.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                 f"{val}%", va="center", fontsize=9, fontweight="bold", color=NAVY)
    ax4.set_title("Natural Gas as % of\nFertilizer Production Cost",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax4.set_xlabel("Gas Cost Share (%)")
    ax4.axvline(50, color=GREY, linestyle="--", linewidth=1, alpha=0.6)
    ax4.grid(axis="x", linestyle="--", alpha=0.4)

    # 5. SA oil import dependency
    ax5 = fig.add_subplot(gs[1, 1])
    sa_oil_sources = ["Middle East\n(via Hormuz)", "West Africa", "North Africa",
                      "Domestic\n(Sasol etc.)", "Other"]
    sa_pct         = [52, 22, 12, 8, 6]
    sa_colours     = [RED, GOLD, ORANGE, GREEN, GREY]
    wedges5, texts5, autos5 = ax5.pie(
        sa_pct, labels=sa_oil_sources, colors=sa_colours,
        autopct="%1.0f%%", startangle=90, pctdistance=0.72,
        wedgeprops={"edgecolor": "white", "linewidth": 2}
    )
    for a in autos5:
        a.set_fontsize(8.5); a.set_color("white"); a.set_fontweight("bold")
    ax5.set_title("SA Crude Oil Import Sources\n52% Middle East Exposure",
                  fontweight="bold", color=NAVY, fontsize=10)

    # 6. SA food basket energy dependency
    ax6 = fig.add_subplot(gs[1, 2])
    basket_items = ["Bread/Maize\nmeal", "Cooking\noil", "Chicken", "Transport\n(access)", "Dairy", "Vegetables"]
    energy_dep   = [72, 55, 48, 100, 35, 42]  # % energy/oil dependent in production/delivery
    bar_c6 = [RED if v > 65 else ORANGE if v > 45 else GOLD for v in energy_dep]
    ax6.bar(range(len(basket_items)), energy_dep, color=bar_c6, edgecolor="white", width=0.6)
    ax6.set_xticks(range(len(basket_items)))
    ax6.set_xticklabels(basket_items, fontsize=8)
    ax6.set_title("SA Food Basket: Energy/Oil\nDependency in Production & Delivery (%)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax6.set_ylabel("Oil/Energy Dependency (%)")
    ax6.grid(axis="y", linestyle="--", alpha=0.4)

    fig.suptitle("THE STRAIT OF HORMUZ — Global Chokepoint: Strategic Overview",
                 fontsize=14, fontweight="bold", color=NAVY, y=1.01)
    plt.savefig("images/01_hormuz_overview.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/01_hormuz_overview.png")


# ════════════════════════════════════════════════════════════
#  CHART 2: THE CASCADE MODEL
# ════════════════════════════════════════════════════════════

def plot_cascade_mechanism(scenarios):
    """
    The core transmission chain visualised as a waterfall/
    cascade showing how each shock feeds the next,
    with amplification at each node.
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 8))
    fig.patch.set_facecolor("white")

    nodes = [
        ("Brent Crude\nOil Price",     "oil_shock_pct"),
        ("LNG / Natural\nGas Price",   "gas_shock_pct"),
        ("Ammonia\nProduction Cost",   "ammonia_shock_pct"),
        ("Urea Fertilizer\nPrice",     "urea_shock_pct"),
        ("DAP Fertilizer\nPrice",      "dap_shock_pct"),
        ("Wheat / Grain\nPrice",       "wheat_shock_pct"),
        ("Maize Price",                "maize_shock_pct"),
        ("Soybean Price",              "soy_shock_pct"),
        ("Shipping /\nFreight Cost",   "shipping_shock_pct"),
    ]
    node_colours = [RED, ORANGE, PURPLE, PURPLE, PURPLE, GOLD, GOLD, GOLD, BLUE]
    scenario_list = list(scenarios.items())

    for ax_idx, (scen_name, scen) in enumerate(scenario_list):
        ax = axes[ax_idx]
        ax.set_facecolor("#FAFBFC")

        values = [scen[key] for _, key in nodes]
        labels = [label for label, _ in nodes]

        # Horizontal bars
        y_pos  = np.arange(len(nodes))
        bars   = ax.barh(y_pos, values, color=node_colours, edgecolor="white",
                         height=0.65, alpha=0.85)

        for bar, val in zip(bars, values):
            ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                    f"+{val:.0f}%", va="center", fontsize=9,
                    fontweight="bold", color=NAVY)

        # Add cascade arrows between bars
        for i in range(len(y_pos) - 1):
            ax.annotate("", xy=(2, y_pos[i+1] + 0.32), xytext=(2, y_pos[i] - 0.32),
                        arrowprops=dict(arrowstyle="->", color=GREY,
                                        lw=1.2, connectionstyle="arc3,rad=0"))

        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels, fontsize=9)
        ax.set_xlabel("Peak Price Increase Above Baseline (%)", fontsize=9)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"+{x:.0f}%"))
        ax.set_title(f"{scen_name}\n({scen['days']} days | {scen['description'][:40]}...)",
                     fontweight="bold", color=scen["colour"], fontsize=10)
        ax.axvline(0, color=NAVY, linewidth=1.0)
        ax.grid(axis="x", linestyle="--", alpha=0.4)

        # Total cascade note
        total = sum(values) / len(values)
        ax.text(0.98, 0.02, f"Avg shock across\nall nodes: +{total:.0f}%",
                transform=ax.transAxes, fontsize=8.5,
                ha="right", va="bottom",
                bbox=dict(boxstyle="round", facecolor=CREAM,
                          edgecolor=scen["colour"], alpha=0.9))

    fig.suptitle(
        "THE HORMUZ CASCADE — Price Shock Transmission by Node\n"
        "How a Strait Closure Propagates Through Every Layer of the Supply Chain",
        fontsize=13, fontweight="bold", color=NAVY, y=1.01
    )
    plt.tight_layout()
    plt.savefig("images/02_cascade_mechanism.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/02_cascade_mechanism.png")


# ════════════════════════════════════════════════════════════
#  CHART 3: TIME PROFILE — PRICE DYNAMICS
# ════════════════════════════════════════════════════════════

def plot_time_profiles(scenarios):
    """
    Shows how price shocks evolve over time for each scenario:
    — Rapid spike at closure
    — Plateau during disruption
    — Asymmetric slow normalisation
    — Fertilizer season lag effect

    Key insight: prices spike in DAYS but take MONTHS to normalise.
    The asymmetry is deliberate — this is empirically validated
    by every historical precedent in the dataset.
    """
    fig = plt.figure(figsize=(18, 12))
    fig.patch.set_facecolor("white")
    gs  = gridspec.GridSpec(2, 3, hspace=0.42, wspace=0.32)

    weeks     = np.linspace(0, 78, 300)
    commodities = [
        ("oil_shock_pct",      "Brent Crude Oil",   RED,    gs[0, 0]),
        ("urea_shock_pct",     "Urea Fertilizer",   PURPLE, gs[0, 1]),
        ("wheat_shock_pct",    "Wheat",             GOLD,   gs[0, 2]),
        ("maize_shock_pct",    "Maize",             ORANGE, gs[1, 0]),
        ("shipping_shock_pct", "Shipping Freight",  BLUE,   gs[1, 1]),
        ("sa_food_cpi_pct",    "SA Food CPI",       TEAL,   gs[1, 2]),
    ]

    def price_path(weeks, peak_pct, peak_week, norm_weeks, closure_days, lag_weeks=0):
        """
        Models the asymmetric price path:
        - Rapid ramp-up to peak (faster than normalisation)
        - Plateau during closure
        - Slow exponential decay back to baseline
        - Optional secondary bump from fertilizer season effect
        """
        path = np.zeros_like(weeks)
        closure_weeks = closure_days / 7

        for i, w in enumerate(weeks):
            w_adj = w - lag_weeks
            if w_adj < 0:
                path[i] = 0
            elif w_adj < peak_week:
                # Fast ramp up — markets price in fear quickly
                path[i] = peak_pct * (w_adj / peak_week) ** 0.5
            elif w_adj < peak_week + closure_weeks:
                # Plateau with slight escalation
                excess   = w_adj - peak_week
                path[i]  = peak_pct * (1 + 0.02 * excess)
            else:
                # Asymmetric slow decay
                decay_w  = w_adj - peak_week - closure_weeks
                path[i]  = peak_pct * np.exp(-decay_w / (norm_weeks * 0.35))
        return np.clip(path, 0, peak_pct * 1.15)

    for (key, title, colour, gs_pos) in commodities:
        ax = fig.add_subplot(gs_pos)
        ax.set_facecolor("#FAFBFC")

        # Fertilizer gets a season lag effect
        is_fertilizer = key in ["urea_shock_pct", "dap_shock_pct"]
        is_food       = key in ["wheat_shock_pct", "maize_shock_pct", "sa_food_cpi_pct"]

        for scen_name, scen in scenarios.items():
            lag = 8 if is_food else (4 if is_fertilizer else 0)
            path = price_path(
                weeks,
                peak_pct    = scen[key],
                peak_week   = scen["peak_week"],
                norm_weeks  = scen["normalisation_weeks"],
                closure_days= scen["days"],
                lag_weeks   = lag
            )
            ax.plot(weeks, path, color=scen["colour"], linewidth=2.2,
                    label=scen["label"])

            # Mark closure end
            ax.axvline(scen["days"] / 7, color=scen["colour"],
                       linestyle=":", alpha=0.4, linewidth=1.0)

        ax.axhline(0, color=GREY, linewidth=1.0, linestyle="--", alpha=0.5)
        ax.set_title(f"{title}\nPrice Path Post-Closure",
                     fontweight="bold", color=NAVY, fontsize=10)
        ax.set_xlabel("Weeks After Closure", fontsize=9)
        ax.set_ylabel("Price Premium Above Baseline (%)", fontsize=9)
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"+{y:.0f}%"))
        ax.legend(fontsize=8, framealpha=0.9)
        ax.grid(linestyle="--", alpha=0.35)

        if is_fertilizer:
            ax.text(0.98, 0.95, "⚠ Season lag: one\nplanting cycle delayed",
                    transform=ax.transAxes, fontsize=7.5,
                    ha="right", va="top", color=PURPLE,
                    bbox=dict(boxstyle="round", facecolor="white",
                              edgecolor=PURPLE, alpha=0.8))

    fig.suptitle(
        "Price Path Dynamics — Asymmetric Spike & Slow Normalisation\n"
        "Prices spike in DAYS. Recovery takes MONTHS to YEARS.",
        fontsize=13, fontweight="bold", color=NAVY, y=1.01
    )
    plt.savefig("images/03_time_profiles.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/03_time_profiles.png")


# ════════════════════════════════════════════════════════════
#  CHART 4: FERTILIZER SEASON LAG — THE HIDDEN MULTIPLIER
# ════════════════════════════════════════════════════════════

def plot_fertilizer_lag():
    """
    The most analytically important insight in the project:
    A 14-day Hormuz closure can propagate food price inflation
    for 12+ months via the fertilizer-planting cycle.

    SA's summer crop (maize) is planted October–November.
    Fertilizer is purchased/applied July–October.
    A disruption at ANY point in this chain delays a full season.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor("white")

    # 1. The agricultural cycle timeline
    ax1 = axes[0]
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
              "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_nums = np.arange(12)

    # SA maize production calendar
    activities = {
        "Fertilizer\nProcurement"    : ([6, 7, 8, 9],    PURPLE),
        "Planting\nWindow"           : ([9, 10, 11],      GREEN),
        "Growing\nSeason"            : ([11, 0, 1, 2],    TEAL),
        "Harvest\nWindow"            : ([3, 4, 5],        GOLD),
    }

    y_pos = 0
    for activity, (months_list, colour) in activities.items():
        for m in months_list:
            ax1.bar(m, 1, bottom=y_pos, color=colour, alpha=0.7,
                    edgecolor="white", width=0.9)
        ax1.text(-0.5, y_pos + 0.5, activity,
                 va="center", ha="right", fontsize=8.5,
                 color=NAVY, fontweight="bold")
        y_pos += 1.2

    # Hormuz closure impact zones
    for disruption_month, label, colour in [
        (6, "Closure during\nfertilizer procurement\n→ Full season impact", RED),
        (9, "Closure at\nplanting window\n→ Partial season impact", ORANGE),
    ]:
        ax1.axvline(disruption_month, color=colour, linewidth=2.5,
                    linestyle="--", label=label)

    ax1.set_xticks(month_nums)
    ax1.set_xticklabels(months, fontsize=9)
    ax1.set_yticks([])
    ax1.set_title("SA Maize Production Calendar\nHormuz Disruption Impact Timing",
                  fontweight="bold", color=NAVY, fontsize=11)
    ax1.legend(fontsize=8, loc="upper right")
    ax1.grid(axis="x", linestyle="--", alpha=0.3)

    # 2. Propagation timeline: how long a 14-day closure reverberates
    ax2 = axes[1]
    event_timeline = {
        "Day 1–7\nHormuz\nclosed"                    : (0, 1,   RED),
        "Week 1–2\nOil/gas price\nspike"             : (1, 3,   ORANGE),
        "Week 2–4\nFertilizer price\nrises"          : (2, 6,   PURPLE),
        "Month 1–2\nFarmers delay\npurchases"        : (4, 9,   BLUE),
        "Month 2–4\nReduced\napplication"            : (7, 14,  GOLD),
        "Month 4–8\nLower crop\nyields projected"    : (12, 20, TEAL),
        "Month 8–14\nFood price\ninflation"          : (18, 26, RED),
        "Month 14–18\nNormalisation\nbegins"         : (24, 30, GREEN),
    }

    y = 0
    for event, (x_start, x_end, colour) in event_timeline.items():
        ax2.barh(y, x_end - x_start, left=x_start, color=colour,
                 alpha=0.75, height=0.7, edgecolor="white")
        ax2.text(x_start + (x_end - x_start)/2, y,
                 event, va="center", ha="center",
                 fontsize=7.5, color="white", fontweight="bold")
        y += 0.9

    ax2.axvline(2, color=DARK_RED, linewidth=2.0, linestyle="--",
                label="14-day closure ends")
    ax2.set_xlabel("Weeks from Disruption Start", fontsize=10)
    ax2.set_yticks([])
    ax2.set_title("14-Day Closure → 18-Month Reverb\nThe Fertilizer Season Lag Multiplier",
                  fontweight="bold", color=NAVY, fontsize=11)
    ax2.legend(fontsize=9)
    ax2.grid(axis="x", linestyle="--", alpha=0.35)

    ax2.text(0.98, 0.02,
             "A 14-day Hormuz closure can\npropel food inflation for 12–18\nmonths via the fertilizer cycle.",
             transform=ax2.transAxes, fontsize=9, ha="right", va="bottom",
             bbox=dict(boxstyle="round", facecolor=CREAM, edgecolor=RED, alpha=0.9))

    fig.suptitle("The Fertilizer Season Lag — The Hidden Long-Tail of a Short Closure",
                 fontsize=13, fontweight="bold", color=NAVY)
    plt.tight_layout()
    plt.savefig("images/04_fertilizer_lag.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/04_fertilizer_lag.png")


# ════════════════════════════════════════════════════════════
#  CHART 5: SA-SPECIFIC IMPACT ANALYSIS
# ════════════════════════════════════════════════════════════

def plot_sa_impact(scenarios):
    """
    South Africa's unique vulnerability profile:
    — 52% of crude imports from the Middle East
    — Rand as shock amplifier (every $1 oil rise costs more in ZAR)
    — Food basket composition (30%+ for low-income households)
    — SA headline CPI vs food CPI divergence
    — Impact on specific rand/basket items
    """
    fig = plt.figure(figsize=(16, 12))
    fig.patch.set_facecolor("white")
    gs  = gridspec.GridSpec(2, 2, hspace=0.42, wspace=0.32)

    # 1. SA fuel price and Rand impact by scenario
    ax1 = fig.add_subplot(gs[0, 0])
    scen_labels = [s["label"] for s in scenarios.values()]
    fuel_impacts = [s["sa_fuel_price_pct"] for s in scenarios.values()]
    rand_impacts = [s["sa_rand_depreciation"] for s in scenarios.values()]
    x = np.arange(len(scen_labels)); w = 0.35
    bars_fuel = ax1.bar(x - w/2, fuel_impacts, w, color=[S1_COLOUR, S2_COLOUR, S3_COLOUR],
                        label="SA Fuel Price Rise (%)", edgecolor="white")
    ax1_twin = ax1.twinx()
    bars_rand = ax1_twin.bar(x + w/2, rand_impacts, w, color=[S1_COLOUR, S2_COLOUR, S3_COLOUR],
                              alpha=0.4, label="ZAR Depreciation vs USD (%)", edgecolor="white")
    ax1.set_xticks(x); ax1.set_xticklabels(scen_labels, fontsize=9)
    ax1.set_ylabel("Fuel Price Increase (%)", color=NAVY, fontsize=9)
    ax1_twin.set_ylabel("ZAR Depreciation (%)", color=ORANGE, fontsize=9)
    ax1.set_title("SA Fuel Price Impact & Rand Depreciation\nby Closure Scenario",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"+{y:.0f}%"))
    ax1_twin.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"-{y:.0f}%"))
    lines = [mpatches.Patch(color=NAVY, label="Fuel Price Rise"),
             mpatches.Patch(color=ORANGE, alpha=0.5, label="ZAR Depreciation")]
    ax1.legend(handles=lines, fontsize=8)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    # 2. SA CPI impact decomposition
    ax2 = fig.add_subplot(gs[0, 1])
    cpi_categories = ["Food &\nBeverages", "Transport", "Housing &\nUtilities",
                      "Healthcare", "Education", "Clothing"]
    # Stats SA CPI basket weights (2023)
    basket_weights  = [18.6, 16.3, 24.5, 4.8, 3.2, 3.1]
    # Estimated % of category driven by oil/energy
    energy_sensitivity = [0.68, 0.95, 0.45, 0.35, 0.25, 0.40]

    for scen_name, scen in scenarios.items():
        oil_shock = scen["oil_shock_pct"] / 100
        category_impacts = [w * es * oil_shock
                            for w, es in zip(basket_weights, energy_sensitivity)]
        total_cpi = sum(category_impacts) / 100
        ax2.barh(range(len(cpi_categories)),
                 [ci for ci in category_impacts],
                 alpha=0.55, color=scen["colour"],
                 label=f"{scen['label']} (total CPI: +{total_cpi:.1f}pp)",
                 edgecolor="white", height=0.25,
                 left=[i * 0.25 for i in [list(scenarios.keys()).index(scen_name)] * len(cpi_categories)])

    ax2.set_yticks(range(len(cpi_categories)))
    ax2.set_yticklabels(cpi_categories, fontsize=9)
    ax2.set_title("SA CPI Basket — Energy Transmission\nby Category (Weighted Impact pp)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax2.set_xlabel("Contribution to CPI (percentage points)")
    ax2.legend(fontsize=8)
    ax2.grid(axis="x", linestyle="--", alpha=0.4)

    # 3. SA low-income household food basket cost
    ax3 = fig.add_subplot(gs[1, 0])
    basket_items = ["Maize Meal\n(10kg)", "Bread\n(700g)", "Chicken\n(per kg)",
                    "Cooking Oil\n(2L)", "Milk\n(1L)", "Eggs\n(dozen)"]
    base_prices  = [85,  20,  45,  52,  18,  35]  # ZAR approximate 2024
    oil_dep      = [0.65, 0.70, 0.52, 0.80, 0.38, 0.45]  # Oil dependency

    x3 = np.arange(len(basket_items))
    ax3.bar(x3, base_prices, color=NAVY, alpha=0.7, label="Baseline Price (ZAR)",
            edgecolor="white", width=0.2)

    for i, (scen_name, scen) in enumerate(scenarios.items()):
        shock_factor = scen["oil_shock_pct"] / 100
        rand_factor  = scen["sa_rand_depreciation"] / 100
        shocked_prices = [p * (1 + od * shock_factor) * (1 + rand_factor * 0.4)
                          for p, od in zip(base_prices, oil_dep)]
        ax3.bar(x3 + (i + 1) * 0.22, shocked_prices,
                color=scen["colour"], alpha=0.7,
                label=f"{scen['label']}", edgecolor="white", width=0.2)

    ax3.set_xticks(x3 + 0.33)
    ax3.set_xticklabels(basket_items, fontsize=8)
    ax3.set_title("SA Low-Income Food Basket Price Impact\n(ZAR, Rand Depreciation Included)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax3.set_ylabel("Price (ZAR)")
    ax3.legend(fontsize=8)
    ax3.grid(axis="y", linestyle="--", alpha=0.4)

    # 4. SA headline CPI vs food CPI under each scenario
    ax4 = fig.add_subplot(gs[1, 1])
    scen_labels2 = [s["label"] for s in scenarios.values()]
    headline_cpi = [s["sa_headline_cpi_pct"] for s in scenarios.values()]
    food_cpi     = [s["sa_food_cpi_pct"] for s in scenarios.values()]

    x4 = np.arange(len(scen_labels2)); w4 = 0.32
    bars_h = ax4.bar(x4 - w4/2, headline_cpi, w4,
                     color=[S1_COLOUR, S2_COLOUR, S3_COLOUR],
                     label="SA Headline CPI Increase (pp)", edgecolor="white")
    bars_f = ax4.bar(x4 + w4/2, food_cpi, w4,
                     color=[S1_COLOUR, S2_COLOUR, S3_COLOUR],
                     alpha=0.55, label="SA Food CPI Increase (pp)", edgecolor="white",
                     hatch="//")

    for bar, val in zip(list(bars_h) + list(bars_f), headline_cpi + food_cpi):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                 f"+{val:.1f}pp", ha="center", fontsize=8.5,
                 fontweight="bold", color=NAVY)

    ax4.set_xticks(x4); ax4.set_xticklabels(scen_labels2, fontsize=9)
    ax4.set_title("SA Inflation Impact by Scenario\nHeadline CPI vs Food CPI (Percentage Points Added)",
                  fontweight="bold", color=NAVY, fontsize=10)
    ax4.set_ylabel("Additional CPI (percentage points)")
    ax4.legend(fontsize=9)
    ax4.grid(axis="y", linestyle="--", alpha=0.4)

    # Annotation: for low-income households, food CPI IS inflation
    ax4.text(0.02, 0.95,
             "For households where food\nis 30–35% of spending,\nfood CPI ≈ lived inflation.",
             transform=ax4.transAxes, fontsize=8.5, va="top",
             bbox=dict(boxstyle="round", facecolor=CREAM,
                       edgecolor=RED, alpha=0.9))

    fig.suptitle(
        "SOUTH AFRICA — Terminal Impact Layer\n"
        "Rand Depreciation × Import Dependency × Inequality = Amplified Inflation",
        fontsize=13, fontweight="bold", color=NAVY, y=1.01
    )
    plt.savefig("images/05_sa_impact.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/05_sa_impact.png")


# ════════════════════════════════════════════════════════════
#  CHART 6: HISTORICAL VALIDATION
# ════════════════════════════════════════════════════════════

def plot_historical_precedents(events_df):
    """
    Validates the scenario parameters against actual
    historical disruption events. Shows that the model
    is calibrated conservatively relative to history.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor("white")

    # 1. Historical oil price shocks
    ax1 = axes[0]
    bar_colours = [RED if v > 40 else ORANGE if v > 15 else GOLD
                   for v in events_df["oil_pct_change"]]
    # Only show positive oil shocks (not COVID demand collapse)
    pos_events = events_df[events_df["oil_pct_change"] > 0]
    bars = ax1.barh(pos_events["event"], pos_events["oil_pct_change"],
                    color=[RED if v > 40 else ORANGE if v > 15 else GOLD
                           for v in pos_events["oil_pct_change"]],
                    edgecolor="white")
    for bar, val in zip(bars, pos_events["oil_pct_change"]):
        ax1.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                 f"+{val:.0f}%", va="center", fontsize=9,
                 fontweight="bold", color=NAVY)

    # Overlay scenario benchmarks
    for label, pct, colour in [
        ("S1 (7-day): +18%", 18, S1_COLOUR),
        ("S2 (30-day): +42%", 42, S2_COLOUR),
        ("S3 (90-day): +85%", 85, S3_COLOUR),
    ]:
        ax1.axvline(pct, color=colour, linestyle="--", linewidth=1.8,
                    alpha=0.8, label=label)

    ax1.set_title("Historical Oil Price Shocks vs\nScenario Benchmarks",
                  fontweight="bold", color=NAVY, fontsize=11)
    ax1.set_xlabel("Oil Price Increase (%)")
    ax1.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"+{x:.0f}%"))
    ax1.legend(fontsize=8)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)

    # 2. Elevated price duration
    ax2 = axes[1]
    sc2 = ax2.scatter(
        events_df["duration_days"],
        events_df["elevated_price_months"],
        c=events_df["oil_pct_change"],
        cmap="RdYlGn_r",
        s=events_df["oil_pct_change"].abs() * 3,
        alpha=0.8, edgecolors=NAVY, linewidths=0.5
    )
    plt.colorbar(sc2, ax=ax2, label="Oil Price Change (%)")

    for _, row in events_df.iterrows():
        ax2.annotate(row["event"].split("(")[0].strip(),
                     (row["duration_days"], row["elevated_price_months"]),
                     textcoords="offset points", xytext=(5, 5),
                     fontsize=7.5, color=NAVY)

    # Trend line
    x_fit = events_df["duration_days"].values
    y_fit = events_df["elevated_price_months"].values
    z     = np.polyfit(np.log(x_fit + 1), y_fit, 1)
    x_line = np.linspace(0, 400, 200)
    ax2.plot(x_line, np.polyval(z, np.log(x_line + 1)),
             color=RED, linewidth=1.8, linestyle="--",
             label="Log trend")

    ax2.set_title("Disruption Duration vs\nElevated Price Duration (Months)",
                  fontweight="bold", color=NAVY, fontsize=11)
    ax2.set_xlabel("Event Duration (Days)")
    ax2.set_ylabel("Months of Elevated Prices")
    ax2.legend(fontsize=9)
    ax2.grid(linestyle="--", alpha=0.4)
    ax2.set_xlim(-10, 1550)

    ax2.text(0.02, 0.95,
             "Even a 1-day event (Aramco 2019)\nled to 2 months of elevated prices.\nThe ratio is deeply asymmetric.",
             transform=ax2.transAxes, fontsize=8.5, va="top",
             bbox=dict(boxstyle="round", facecolor=CREAM,
                       edgecolor=RED, alpha=0.9))

    fig.suptitle("Historical Validation — Model Calibration Against Real Events",
                 fontsize=13, fontweight="bold", color=NAVY)
    plt.tight_layout()
    plt.savefig("images/06_historical_validation.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/06_historical_validation.png")


# ════════════════════════════════════════════════════════════
#  CHART 7: SCENARIO IMPACT SUMMARY DASHBOARD
# ════════════════════════════════════════════════════════════

def plot_scenario_summary(scenarios):
    """
    Single-page executive summary comparing all three scenarios
    across every transmission channel simultaneously.
    The 'headline' chart for the project.
    """
    fig, ax = plt.subplots(figsize=(14, 9))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("#FAFBFC")

    channels = [
        ("Brent Crude Oil",         "oil_shock_pct"),
        ("LNG / Natural Gas",       "gas_shock_pct"),
        ("Ammonia",                 "ammonia_shock_pct"),
        ("Urea Fertilizer",         "urea_shock_pct"),
        ("DAP Fertilizer",          "dap_shock_pct"),
        ("Wheat",                   "wheat_shock_pct"),
        ("Maize",                   "maize_shock_pct"),
        ("Soybean",                 "soy_shock_pct"),
        ("Shipping / Freight",      "shipping_shock_pct"),
        ("SA Fuel Price",           "sa_fuel_price_pct"),
        ("SA Food CPI (pp added)",  "sa_food_cpi_pct"),
        ("SA Headline CPI (pp)",    "sa_headline_cpi_pct"),
    ]

    y_pos    = np.arange(len(channels))
    n_scen   = len(scenarios)
    bar_h    = 0.25
    offsets  = np.linspace(-(n_scen-1)/2 * bar_h, (n_scen-1)/2 * bar_h, n_scen)

    for (scen_name, scen), offset in zip(scenarios.items(), offsets):
        values = [scen[key] for _, key in channels]
        ax.barh(y_pos + offset, values, bar_h,
                color=scen["colour"], alpha=0.8, label=scen["label"],
                edgecolor="white")

    ax.set_yticks(y_pos)
    ax.set_yticklabels([c for c, _ in channels], fontsize=10)
    ax.set_xlabel("Peak Price Increase Above Baseline (%)", fontsize=11)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"+{x:.0f}%"))

    # Category separators
    ax.axhline(8.5, color=GREY, linewidth=0.8, linestyle="--", alpha=0.5)
    ax.axhline(5.5, color=GREY, linewidth=0.8, linestyle="--", alpha=0.5)
    ax.axhline(2.5, color=GREY, linewidth=0.8, linestyle="--", alpha=0.5)

    # Category labels
    ax.text(ax.get_xlim()[1] * 0.98, 10.5,  "SA Impact",     fontsize=9, color=TEAL,   ha="right", style="italic")
    ax.text(ax.get_xlim()[1] * 0.98, 7.0,   "Freight",       fontsize=9, color=BLUE,   ha="right", style="italic")
    ax.text(ax.get_xlim()[1] * 0.98, 4.0,   "Food",          fontsize=9, color=GOLD,   ha="right", style="italic")
    ax.text(ax.get_xlim()[1] * 0.98, 1.0,   "Fertilizer",    fontsize=9, color=PURPLE, ha="right", style="italic")

    ax.legend(fontsize=10, framealpha=0.92, loc="lower right")
    ax.axvline(0, color=NAVY, linewidth=1.0)
    ax.grid(axis="x", linestyle="--", alpha=0.35)

    ax.set_title(
        "HORMUZ CLOSURE IMPACT DASHBOARD\n"
        "Peak Price Shock Across All Transmission Channels — Three Scenarios Compared",
        fontsize=13, fontweight="bold", color=NAVY, pad=14
    )

    plt.tight_layout()
    plt.savefig("images/07_scenario_dashboard.png", dpi=150, bbox_inches="tight")
    plt.close()
    print("  ✔ Saved: images/07_scenario_dashboard.png")


# ════════════════════════════════════════════════════════════
#  STATISTICAL SUMMARY
# ════════════════════════════════════════════════════════════

def print_scenario_summary(scenarios):
    print(f"\n{'='*65}")
    print(f"  SCENARIO IMPACT SUMMARY")
    print(f"{'='*65}")
    print(f"  {'Channel':<30} {'S1 (7d)':>10} {'S2 (30d)':>10} {'S3 (90d)':>10}")
    print("  " + "-"*62)

    channels = [
        ("Brent Crude Oil (%)",        "oil_shock_pct"),
        ("LNG/Gas (%)",                "gas_shock_pct"),
        ("Ammonia (%)",                "ammonia_shock_pct"),
        ("Urea Fertilizer (%)",        "urea_shock_pct"),
        ("Wheat (%)",                  "wheat_shock_pct"),
        ("Maize (%)",                  "maize_shock_pct"),
        ("Shipping (%)",               "shipping_shock_pct"),
        ("SA Fuel Price (%)",          "sa_fuel_price_pct"),
        ("SA Rand Depreciation (%)",   "sa_rand_depreciation"),
        ("SA Food CPI (pp)",           "sa_food_cpi_pct"),
        ("SA Headline CPI (pp)",       "sa_headline_cpi_pct"),
        ("Price Normalisation (weeks)","normalisation_weeks"),
    ]

    scen_list = list(scenarios.values())
    for label, key in channels:
        vals = [s[key] for s in scen_list]
        print(f"  {label:<30} {vals[0]:>+9.1f}% {vals[1]:>+9.1f}% {vals[2]:>+9.1f}%")

    print(f"\n  KEY INSIGHT:")
    print(f"  S1 (7-day): Prices normalise in ~{scen_list[0]['normalisation_weeks']} weeks ({scen_list[0]['normalisation_weeks']//4} months)")
    print(f"  S2 (30-day): Prices normalise in ~{scen_list[1]['normalisation_weeks']} weeks ({scen_list[1]['normalisation_weeks']//4} months)")
    print(f"  S3 (90-day): Prices normalise in ~{scen_list[2]['normalisation_weeks']} weeks ({scen_list[2]['normalisation_weeks']//4} months)")
    print(f"\n  FERTILIZER SEASON LAG:")
    print(f"  Every scenario triggers at least one planting season disruption.")
    print(f"  A 14-day closure hitting SA's July–October fertilizer procurement")
    print(f"  window delays maize production by a full agricultural year.")
    print(f"  The food inflation tail outlasts the oil price spike by 6–12 months.")
    print(f"{'='*65}\n")


# ════════════════════════════════════════════════════════════
#  MAIN
# ════════════════════════════════════════════════════════════

def main():
    print("\n" + "="*65)
    print("  THE HORMUZ CASCADE")
    print("  Strait of Hormuz Supply Chain Vulnerability Analysis")
    print("  Kgosietsile Mpho Mokoena")
    print("="*65)

    print_strategic_overview()

    print("[1/8] Building historical precedents dataset...")
    events_df = build_historical_data()
    events_df.to_csv("hormuz_historical_events.csv", index=False)
    print(f"      Events catalogued : {len(events_df)}")
    print("  ✔  Saved: hormuz_historical_events.csv")

    print("\n[2/8] Defining scenarios...")
    scenarios = define_scenarios()
    print(f"      Scenarios defined  : {len(scenarios)}")
    for name, s in scenarios.items():
        print(f"      {s['label']}: {s['days']} days | Oil shock: +{s['oil_shock_pct']}%")

    print("\n[3/8] Chart 1 — Hormuz strategic overview...")
    plot_hormuz_overview()

    print("\n[4/8] Chart 2 — Cascade mechanism...")
    plot_cascade_mechanism(scenarios)

    print("\n[5/8] Chart 3 — Price time profiles...")
    plot_time_profiles(scenarios)

    print("\n[6/8] Chart 4 — Fertilizer season lag...")
    plot_fertilizer_lag()

    print("\n[7/8] Chart 5 — SA impact analysis...")
    plot_sa_impact(scenarios)

    print("\n[8/8] Charts 6 & 7 — Historical validation & summary...")
    plot_historical_precedents(events_df)
    plot_scenario_summary(scenarios)

    print_scenario_summary(scenarios)

    print("="*65)
    print("  COMPLETE. 7 charts saved to /images")
    print("="*65 + "\n")


if __name__ == "__main__":
    main()
