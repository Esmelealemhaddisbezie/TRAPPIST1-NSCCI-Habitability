import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

os.makedirs("figures", exist_ok=True)
plt.rcParams["font.sans-serif"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#333333"
plt.rcParams["axes.linewidth"] = 0.8

df = pd.read_csv("trappist1_nscci_summary.csv")
planets_full = [f"TRAPPIST-1 {p}" for p in df["planet"]]

# ==============================================================================
# FIGURE 1: Known terrestrial life: independent environmental limits
# ==============================================================================
fig, axes = plt.subplots(1, 5, figsize=(16, 4.5), gridspec_kw={"width_ratios": [1, 1, 1, 1.1, 0.9]})
fig.suptitle("Known terrestrial life: independent environmental limits and energy pathways", fontsize=14, fontweight="bold", y=0.98)

ax = axes[0]
ax.plot([-15, 122], [0.5, 0.5], color="#2b7a9e", linewidth=10, solid_capstyle="butt")
ax.scatter([-15, 122], [0.5, 0.5], color="black", zorder=5, s=40)
ax.text(53.5, 0.62, "−15 to 122 °C", ha="center", va="bottom", fontsize=9.5)
ax.set_xlim(-25, 132)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("Temperature (°C)")
ax.set_title("Temperature", fontsize=11)

ax = axes[1]
ax.plot([0, 12.5], [0.5, 0.5], color="#4f9458", linewidth=10, solid_capstyle="butt")
ax.scatter([0, 12.5], [0.5, 0.5], color="black", zorder=5, s=40)
ax.text(6.25, 0.62, "~0 to 12.5", ha="center", va="bottom", fontsize=9.5)
ax.set_xlim(-1, 13.5)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("pH")
ax.set_title("Acidity / alkalinity", fontsize=11)

ax = axes[2]
ax.plot([0.605, 1.0], [0.5, 0.5], color="#dfa13b", linewidth=10, solid_capstyle="butt")
ax.scatter([0.605, 1.0], [0.5, 0.5], color="black", zorder=5, s=40)
ax.text(0.8025, 0.62, "~0.605 to 1", ha="center", va="bottom", fontsize=9.5)
ax.set_xlim(0.55, 1.05)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel(r"Water activity, $a_w$")
ax.set_title("Water activity", fontsize=11)

ax = axes[3]
ax.axvspan(1e-3, 0.00604, color="#e0e0e0", alpha=0.8)
ax.axvline(0.00604, color="#9e2a2b", linewidth=2.2)
ax.annotate("0.00604 atm\n(611.7 Pa)", xy=(0.00604, 0.48), xytext=(0.03, 0.68),
            arrowprops=dict(arrowstyle="->", color="black", lw=0.9), fontsize=8.5)
ax.set_xscale("log")
ax.set_xlim(1e-3, 20)
ax.set_ylim(0, 1)
ax.set_yticks([])
ax.set_xlabel("Pressure (atm; log scale)")
ax.set_title("Pure-water triple point", fontsize=11)

ax = axes[4]
ax.axis("off")
ax.set_title("Usable energy", fontsize=11)
ax.text(0.5, 0.68, "Photons / light", ha="center", va="center", color="white", fontweight="bold",
        fontsize=9.5, bbox=dict(boxstyle="round,pad=0.6", facecolor="#6b4c9a", edgecolor="none"))
ax.text(0.5, 0.30, "Chemical disequilibria", ha="center", va="center", color="white", fontweight="bold",
        fontsize=9.5, bbox=dict(boxstyle="round,pad=0.6", facecolor="#c94a53", edgecolor="none"))

fig.text(0.5, 0.01, "Observed extremes are drawn from different organisms and settings; no single organism is known to tolerate every combination.",
         ha="center", fontsize=9)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig("figures/figure1_terrestrial_limits.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 2: Earth: proxy-constrained Archean atmosphere versus modern reference
# ==============================================================================
fig, axes = plt.subplots(1, 3, figsize=(14, 5))
fig.suptitle("Earth: proxy-constrained Archean atmosphere versus modern reference", fontsize=14, fontweight="bold", y=0.98)

ax = axes[0]
ax.scatter([1], [1], color="#3b7a48", s=80, zorder=5)
ax.plot([10, 2500], [0, 0], color="#4a89aa", linewidth=12, solid_capstyle="butt")
ax.plot([10, 10], [-0.08, 0.08], color="black", lw=1.8)
ax.plot([2500, 2500], [-0.08, 0.08], color="black", lw=1.8)
ax.text(150, 0.16, "10–2,500×", ha="center", fontsize=9.5)
ax.set_xscale("log")
ax.set_xlim(0.5, 2e4)
ax.set_ylim(-0.5, 1.5)
ax.set_yticks([0, 1])
ax.set_yticklabels(["Archean\n4.0–2.5 Ga", "Modern\nreference"])
ax.set_xlabel("Abundance relative to modern level (×)")
ax.set_title(r"CO$_2$", fontsize=12)
ax.grid(True, which="both", axis="x", linestyle="-", alpha=0.3)

ax = axes[1]
ax.scatter([1], [1], color="#3b7a48", s=80, zorder=5)
ax.plot([100, 10000], [0, 0], color="#e8834a", linewidth=12, solid_capstyle="butt")
ax.plot([100, 100], [-0.08, 0.08], color="black", lw=1.8)
ax.plot([10000, 10000], [-0.08, 0.08], color="black", lw=1.8)
ax.text(1000, 0.16, "100–10,000×", ha="center", fontsize=9.5)
ax.set_xscale("log")
ax.set_xlim(0.5, 3e4)
ax.set_ylim(-0.5, 1.5)
ax.set_yticks([0, 1])
ax.set_yticklabels(["Archean\n4.0–2.5 Ga", "Modern\nreference"])
ax.set_xlabel("Abundance relative to modern level (×)")
ax.set_title(r"CH$_4$", fontsize=12)
ax.grid(True, which="both", axis="x", linestyle="-", alpha=0.3)

ax = axes[2]
ax.scatter([1], [1], color="#3b7a48", s=80, zorder=5)
ax.annotate("", xy=(1e-6, 0), xytext=(1e-8, 0),
            arrowprops=dict(arrowstyle="->", color="#9e2a2b", lw=2.5))
ax.text(2e-6, 0.12, "<10⁻⁶ PAL\n(upper limit)", color="#9e2a2b", fontsize=9.5)
ax.set_xscale("log")
ax.set_xlim(1e-8, 3)
ax.set_ylim(-0.5, 1.5)
ax.set_yticks([0, 1])
ax.set_yticklabels(["Archean\n4.0–2.5 Ga", "Modern\nreference"])
ax.set_xlabel(r"O$_2$ abundance (PAL; log scale)")
ax.set_title(r"O$_2$", fontsize=12)
ax.grid(True, which="major", axis="x", linestyle="-", alpha=0.3)

fig.text(0.5, 0.01, "Proxy/model synthesis ranges from Catling & Zahnle (2020). The Archean ranges are not synchronized measurements; the O2 value is an upper limit, not a measured interval.",
         ha="center", fontsize=8.5)
plt.tight_layout(rect=[0, 0.04, 1, 0.93])
plt.savefig("figures/figure2_archean_earth.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 3: TRAPPIST-1: irradiation gradient across the seven planets
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 5))
flux = df["incident_flux_Searth"].values
yerr_low = [0.159, 0.085, 0.043, 0.025, 0.014, 0.010, 0.006]
yerr_high = [0.161, 0.086, 0.043, 0.025, 0.015, 0.010, 0.006]

ax.errorbar(planets_full, flux, yerr=[yerr_low, yerr_high], fmt="-o", color="#1f618d",
            linewidth=2, markersize=7, capsize=4, zorder=4)
ax.axhline(1.0, color="#9e2a2b", linestyle="--", linewidth=1.6, label=r"Earth incident flux = 1 S$_\oplus$")

for i, val in enumerate(flux):
    ax.text(i, val * 1.13, f"{val:.3f}", ha="center", va="bottom", fontsize=9.5)

ax.set_yscale("log")
ax.set_ylim(0.11, 6.0)
ax.set_ylabel(r"Incident bolometric flux (S$_\oplus$, log scale)", fontsize=11)
ax.set_title("TRAPPIST-1: irradiation gradient across the seven planets", fontsize=13, fontweight="bold")
ax.grid(True, which="both", axis="y", linestyle="-", alpha=0.3)
ax.legend(loc="upper right")
fig.text(0.5, 0.01, "Values and asymmetric uncertainties: NASA Exoplanet Archive, Agol et al. (2021) solution. Irradiation is not surface temperature or proof of habitability.",
         ha="center", fontsize=8.5)
plt.tight_layout(rect=[0, 0.04, 1, 0.98])
plt.savefig("figures/figure3_irradiation_gradient.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 4: Modelled stable-atmosphere pressure ranges
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 5))
y_pos = np.arange(len(planets_full))[::-1]
p_min = [0.005, 0.005, 0.0004, 1e-5, 1e-5, 1e-5, np.nan]
p_max = [1.0, 0.5, 2.0, 1.0, 1.0, 1.0, np.nan]
labels = ["0.005–1", "0.005–0.5", "0.0004–2", "1e-05–1", "1e-05–1", "1e-05–1", ""]

ax.axvspan(1e-5, 0.01, color="#e6ccb2", alpha=0.45, label=r"b: emission-consistent O$_2$-dominated cases $\leq$0.01 bar")
ax.axvspan(0.005, 0.2, color="#b7e4c7", alpha=0.35, label=r"c: emission-consistent O$_2$-dominated cases $\leq$0.2 bar")

for y, lo, hi, lbl in zip(y_pos, p_min, p_max, labels):
    if not np.isnan(lo):
        ax.plot([lo, hi], [y, y], color="#4a7c9b", linewidth=7, solid_capstyle="butt", zorder=4)
        ax.scatter([lo, hi], [y, y], color="#4a7c9b", s=45, zorder=5)
        ax.plot([lo, lo], [y - 0.15, y + 0.15], color="black", lw=1.2, zorder=6)
        ax.plot([hi, hi], [y - 0.15, y + 0.15], color="black", lw=1.2, zorder=6)
        ax.text(hi * 1.15, y, lbl, va="center", fontsize=9)

ax.scatter([60.0], [y_pos[1]], marker="D", color="#d95f43", s=65, zorder=6, label="High-pressure outlier (60 bar; c)")
ax.scatter([30.0], [y_pos[6]], marker="D", color="#d95f43", s=65, zorder=6, label="High-pressure outlier (30 bar; h)")

ax.set_xscale("log")
ax.set_xlim(5e-6, 200)
ax.set_ylim(-0.6, 6.6)
ax.set_yticks(y_pos)
ax.set_yticklabels(planets_full)
ax.set_xlabel("Surface pressure (bar; logarithmic scale)", fontsize=11)
ax.set_title("Modelled stable-atmosphere pressure ranges", fontsize=13, fontweight="bold")
ax.grid(True, which="both", axis="x", linestyle="-", alpha=0.3)
ax.legend(loc="lower right", fontsize=8.5)
plt.tight_layout()
plt.savefig("figures/figure4_pressure_ranges.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 5: Pressure–temperature compatibility: Earth and TRAPPIST-1 model windows
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 5.5))
T_c = np.linspace(0.01, 122, 300)
T_k = T_c + 273.15
P_vap = 0.00611657 * np.exp((2.501e6 / 461.5) * (1 / 273.16 - 1 / T_k))

ax.axvspan(-20, 0, color="#e0e0e0", alpha=0.85, label="Ice-side temperatures (near 1 bar)")
ax.fill_between(T_c, P_vap, 25, color="#cbe8f0", alpha=0.75, label="Pure-water liquid field (above vapor boundary)")
ax.plot(T_c, P_vap, color="#1b4965", linewidth=2.5, label="Pure-water liquid–vapor boundary")
ax.axvline(0, color="black", linestyle=":", linewidth=1.2)

rect_d = mpatches.Rectangle((0, 0.05), 26.85, 2.0 - 0.05, fill=False, edgecolor="#c85a17", linestyle="--", linewidth=2)
ax.add_patch(rect_d)
ax.text(8, 0.25, "T-1 d\nreported compatible\nwindow", color="#9c3d0c", ha="center", va="center", fontsize=9)

rect_e = mpatches.Rectangle((0, 0.5), 26.85, 1.0 - 0.5, fill=False, edgecolor="#5e3c99", linestyle="-.", linewidth=2)
ax.add_patch(rect_e)
ax.text(14.5, 0.72, "T-1 e\nsubset", color="#4a2c82", ha="center", va="center", fontsize=9)

ax.scatter([15.0], [1.0], marker="*", s=180, color="#2d6a4f", edgecolor="black", zorder=7, label="Modern Earth (~15 °C, 1 bar)")

ax.annotate("Archean Earth: mean T estimate ~0–40 °C;\npressure is not plotted as a matched constraint",
            xy=(20, 8), xytext=(24, 14), arrowprops=dict(arrowstyle="->", color="#2d6a4f", lw=1.2),
            color="#2d6a4f", fontsize=9)
ax.text(-10, 0.015, "T-1 f/g/h:\ncold / ice in\ntested models", color="#2b4c7e", ha="center", fontsize=9)
ax.text(55, 0.0045, "T-1 b/c: globally averaged models too hot; some nightside\nhemispheric averages are temperate, but not spatially resolved",
        color="#8c2d2d", ha="center", fontsize=8.5)

ax.set_yscale("log")
ax.set_xlim(-20, 125)
ax.set_ylim(1e-3, 25)
ax.set_xlabel("Surface temperature (°C)", fontsize=11)
ax.set_ylabel("Surface pressure (bar; logarithmic scale)", fontsize=11)
ax.set_title("Pressure–temperature compatibility: Earth and TRAPPIST-1 model windows", fontsize=13, fontweight="bold")
ax.grid(True, which="both", axis="y", linestyle="-", alpha=0.25)
ax.legend(loc="lower right", fontsize=8.5)
plt.tight_layout()
plt.savefig("figures/figure5_pt_compatibility.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 6: Three-way synthesis matrix
# ==============================================================================
rows = [
    "Surface liquid water", "Oxygen for metabolism", "Atmospheric composition",
    "Water activity", "pH / salinity", "Usable energy",
    "Nutrient accessibility", "Long-term persistence"
]
cols = [
    "Requirements\nfor selected life", "Archean\nEarth", "Modern\nEarth",
    "TRAPPIST-1\nb / c", "TRAPPIST-1\nd / e", "TRAPPIST-1\nf / g / h"
]

status_grid = np.array([,
 ,
 ,
 ,
 ,
 ,
 ,
    [0, 1, 1, 4, 4, 4]
])

cell_texts = [
    ["Requirement\n\nSTANDARD", "surface water / biosphere\n\nSUPPORTED", "surface water observed\n\nSUPPORTED", "globally hot in tested models\n\nDISFAVORED", "selected model windows\n\nCONDITIONAL", "cold / ice in tested models\n\nDISFAVORED"],
    ["metabolism-specific\n\nSTANDARD", "anaerobic life present\n\nSUPPORTED", "aerobic + anaerobic life\n\nSUPPORTED", "biology unresolved\n\nUNKNOWN", "not a universal criterion\n\nUNKNOWN", "not a universal criterion\n\nUNKNOWN"],
    ["no universal gas recipe\n\nSTANDARD", "low O2; high CO2 / CH4\n\nSUPPORTED", "measured modern mixture\n\nSUPPORTED", "thin O2-rich or airless cases\n\nCONDITIONAL", "model-dependent mixtures\n\nCONDITIONAL", "model-dependent mixtures\n\nCONDITIONAL"],
    ["analogue-specific threshold\n\nSTANDARD", "not quantified globally\n\nUNKNOWN", "measured in local habitats\n\nSUPPORTED", "not measured\n\nUNKNOWN", "not measured\n\nUNKNOWN", "not measured\n\nUNKNOWN"],
    ["analogue-specific domain\n\nSTANDARD", "proxy record incomplete\n\nUNKNOWN", "measured in many habitats\n\nSUPPORTED", "not measured\n\nUNKNOWN", "not measured\n\nUNKNOWN", "not measured\n\nUNKNOWN"],
    ["photons or redox energy\n\nSTANDARD", "solar / geochemical sources\n\nSUPPORTED", "solar / geochemical sources\n\nSUPPORTED", "surface pathways unresolved\n\nUNKNOWN", "scenario-dependent pathways\n\nCONDITIONAL", "surface pathways unresolved\n\nUNKNOWN"],
    ["bioavailable elements\n\nSTANDARD", "biosphere demonstrates access\n\nSUPPORTED", "biosphere demonstrates access\n\nSUPPORTED", "accessibility unknown\n\nUNKNOWN", "accessibility unknown\n\nUNKNOWN", "accessibility unknown\n\nUNKNOWN"],
    ["duration depends on biology\n\nSTANDARD", "geological record of life\n\nSUPPORTED", "ongoing biosphere\n\nSUPPORTED", "history not reconstructed\n\nUNKNOWN", "history not reconstructed\n\nUNKNOWN", "history not reconstructed\n\nUNKNOWN"],
]

palette = {0: "#457b9d", 1: "#4c8c69", 2: "#e89848", 3: "#c94a4a", 4: "#d8dcdf"}

fig, ax = plt.subplots(figsize=(15, 6.5))
ax.set_xlim(0, len(cols))
ax.set_ylim(0, len(rows))
ax.invert_yaxis()

for r in range(len(rows)):
    for c in range(len(cols)):
        code = status_grid[r, c]
        txt_color = "black" if code == 4 else "white"
        rect = mpatches.Rectangle((c, r), 1, 1, facecolor=palette[code], edgecolor="white", linewidth=2)
        ax.add_patch(rect)
        ax.text(c + 0.5, r + 0.5, cell_texts[r][c], ha="center", va="center", color=txt_color, fontsize=8.2)

ax.set_xticks(np.arange(len(cols)) + 0.5)
ax.set_xticklabels(cols, fontsize=10)
ax.set_yticks(np.arange(len(rows)) + 0.5)
ax.set_yticklabels(rows, fontsize=10)
ax.tick_params(length=0)
for spine in ax.spines.values():
    spine.set_visible(False)

legend_patches = [
    mpatches.Patch(color="#457b9d", label="Requirement definition"),
    mpatches.Patch(color="#4c8c69", label="Observed / proxy-supported"),
    mpatches.Patch(color="#e89848", label="Conditional model scenario"),
    mpatches.Patch(color="#c94a4a", label="Disfavored in tested scenarios"),
    mpatches.Patch(color="#d8dcdf", label="Unknown / unresolved"),
]
ax.legend(handles=legend_patches, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=5, frameon=False, fontsize=9.5)
ax.set_title("Three-way synthesis: habitability requirements, Earth evidence, and TRAPPIST-1", fontsize=14, fontweight="bold", pad=14)
plt.tight_layout()
plt.savefig("figures/figure6_three_way_synthesis.png", dpi=300)
plt.close()
# ==============================================================================
# FIGURE 7: NSCCI worked example (hypothetical, not planetary data)
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 4.8))
criteria = [
    "(1) Liquid-water\nphase", "(2) Surface-water\nreservoir", "(3) Water\nactivity",
    "(4) pH and\nsalinity", "(5) Habitat\nradiation", "(6) Usable\nenergy", "(7) Nutrient\naccess"
]
vals = [0.90, 0.80, 1.0, 0.85, 0.70, 0.60, 1.0]
unknown_mask = [False, False, True, False, False, False, True]

for i, (v, is_unk) in enumerate(zip(vals, unknown_mask)):
    if is_unk:
        ax.bar(i, v, width=0.58, facecolor="white", edgecolor="#444444", hatch="//", linewidth=1.2)
        ax.text(i, 0.5, "UNKNOWN", rotation=90, ha="center", va="center", fontweight="bold",
                fontsize=9.5, bbox=dict(facecolor="white", edgecolor="none", pad=2))
    else:
        ax.bar(i, v, width=0.58, color="#457b9d", edgecolor="#2b4c7e")
        ax.text(i, v + 0.03, f"{v:.2f}", ha="center", va="bottom", fontsize=10)

ax.axhline(0.60, color="#b22222", linestyle="--", linewidth=1.5, label="Upper bound of the bottleneck = 0.60 (NSCCI⁺ = 60)")
ax.set_ylim(0, 1.2)
ax.set_xticks(range(len(criteria)))
ax.set_xticklabels(criteria, fontsize=9.5)
ax.set_ylabel(r"Illustrative compatibility response, $r_i$ (0–1)", fontsize=10.5)
ax.set_title("NSCCI worked example: a non-compensatory bound with two unknown criteria", fontsize=13, fontweight="bold")
ax.legend(loc="upper right", frameon=False)
ax.grid(True, axis="y", linestyle="-", alpha=0.25)
plt.tight_layout()
plt.savefig("figures/figure7_nscci_worked_example.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 8: Insolation-derived blackbody reference temperatures
# ==============================================================================
fig, ax = plt.subplots(figsize=(10.5, 4.8))
teq = df["zero_albedo_equilibrium_temperature_K"].values
teq_lo = df["zero_albedo_T_sigma_lower_K"].values
teq_hi = df["zero_albedo_T_sigma_upper_K"].values

ax.axhspan(273.15, 300.0, color="#cbe8f0", alpha=0.55, label="Illustrative 273.15–300 K temperature interval")
ax.errorbar(df["planet"], teq, yerr=[teq_lo, teq_hi], fmt="-o", color="#1f618d", linewidth=2.2, markersize=7, capsize=4)

ax.set_ylim(155, 415)
ax.set_xlabel("TRAPPIST-1 planet", fontsize=11)
ax.set_ylabel("Zero-albedo equilibrium temperature (K)", fontsize=11)
ax.set_title("Insolation-derived blackbody reference temperatures", fontsize=13, fontweight="bold")
ax.grid(True, linestyle="-", alpha=0.3)
ax.legend(loc="upper right", frameon=False)
plt.tight_layout()
plt.savefig("figures/figure8_blackbody_temperatures.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 9: Atmospheric-model convergence yield by planet and model branch
# ==============================================================================
fig, ax = plt.subplots(figsize=(11.5, 5.2))
x = np.arange(len(planets_full))
width = 0.36

y_no_so2 = df["convergence_yield_no_SO2_percent"].values
y_so2 = df["convergence_yield_SO2_branch_percent"].values

ax.bar(x - width / 2, y_no_so2, width, color="#1f77b4", label="Without SO2: stable / all tested")
ax.bar(x + width / 2, y_so2, width, color="#ff7f0e", label="SO2 perturbation branch: stable / tested variants")

for i, row in df.iterrows():
    ax.text(x[i] - width / 2, y_no_so2[i] + 1.5,
            f"{int(row['stable_no_SO2'])}/{int(row['tested_no_SO2'])}\n{y_no_so2[i]:.1f}%",
            ha="center", va="bottom", fontsize=8.5)
    ax.text(x[i] + width / 2, y_so2[i] + 1.5,
            f"{int(row['stable_SO2_branch'])}/{int(row['tested_SO2_branch'])}\n{y_so2[i]:.1f}%",
            ha="center", va="bottom", fontsize=8.5)

ax.set_ylim(0, 108)
ax.set_xticks(x)
ax.set_xticklabels(planets_full, fontsize=10)
ax.set_ylabel("Converged model runs (% of tested configurations)", fontsize=10.5)
ax.set_title("Atmospheric-model convergence yield by planet and model branch", fontsize=13, fontweight="bold")
ax.grid(True, axis="y", linestyle="-", alpha=0.3)
ax.legend(loc="upper left", frameon=False)
plt.tight_layout()
plt.savefig("figures/figure9_convergence_yield.png", dpi=300)
plt.close()

# ==============================================================================
# FIGURE 10: Existence of a reported surface liquid-water-compatible P-T state
# ==============================================================================
fig, ax = plt.subplots(figsize=(11, 4.8))
worlds = ["Archean Earth", "Modern Earth"] + planets_full
scores = [100, 100] + df["global_mean_liquid_phase_existence_score_0_or_100"].tolist()
colors = ["#4c8c69", "#4c8c69"] + ["#457b9d" if s == 100 else "white" for s in scores[2:]]
y_idx = np.arange(len(worlds))[::-1]

for y, w, sc, col in zip(y_idx, worlds, scores, colors):
    if sc == 100:
        ax.barh(y, 100, height=0.65, color=col)
        ax.text(102, y, "PASS", va="center", fontsize=9)
    else:
        ax.text(2, y, "NO PASS IN GLOBAL-MEAN GRID", va="center", fontsize=9)

ax.set_xlim(0, 112)
ax.set_yticks(y_idx)
ax.set_yticklabels(worlds, fontsize=10)
ax.set_xlabel("NSCCI-LW phase-existence screen (0 or 100)", fontsize=10.5)
ax.set_title("Existence of a reported surface liquid-water-compatible P-T state", fontsize=13, fontweight="bold")
ax.grid(True, axis="x", linestyle="-", alpha=0.3)
plt.tight_layout()
plt.savefig("figures/figure10_phase_existence_screen.png", dpi=300)
plt.close()

print("All 10 figures generated successfully in ./figures/")
