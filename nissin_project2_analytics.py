"""
Nissin International Transport Canada -- Cargo Insurance & Claims Analytics
Chart Type: F -- Cargo Insurance & Claims
Seed: 1213 | Run: 36 | Application #: 347
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1213)
months = np.arange(1, 25)

base_cr = 3.2
claim_rate = base_cr + rng.normal(0, 0.37, 24)
claim_rate = np.clip(claim_rate, 1.8, 5.2)

modes = ["Air", "LCL", "FCL", "Road"]
y1_rates = [0.68, 0.63, 0.46, 0.55]
y2_rates = [0.64, 0.59, 0.50, 0.59]
x_modes = np.arange(len(modes))
width = 0.35

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor("white"); ax2.set_facecolor("white")

xlabels = [f"M{i}" for i in range(1, 25)]

ax1.plot(months, claim_rate, color=RED, linewidth=2, marker='o', markersize=3, label="Claim Rate (%)")
ax1.axhline(base_cr, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_cr}%")
ax1.set_title("Cargo Claim Rate Trend -- Nissin International Transport Canada", fontsize=9, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Claim Rate (%)", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7)
peak_idx = np.argmax(claim_rate); trough_idx = np.argmin(claim_rate)
ax1.annotate(f"Peak M{peak_idx+1}: {claim_rate[peak_idx]:.2f}%",
    xy=(months[peak_idx], claim_rate[peak_idx]),
    xytext=(months[peak_idx]-4, claim_rate[peak_idx]+0.25),
    fontsize=7, color=AMBER, arrowprops=dict(arrowstyle="-", color=AMBER))
ax1.annotate(f"Trough M{trough_idx+1}: {claim_rate[trough_idx]:.2f}%",
    xy=(months[trough_idx], claim_rate[trough_idx]),
    xytext=(months[trough_idx]+1, claim_rate[trough_idx]-0.3),
    fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))

bars1 = ax2.bar(x_modes - width/2, y1_rates, width, label="Year 1", color=NAVY, alpha=0.80)
bars2 = ax2.bar(x_modes + width/2, y2_rates, width, label="Year 2", color=TEAL, alpha=0.80)
ax2.set_title("Insurance Premium Rate by Mode (% of Cargo Value)", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Transport Mode", fontsize=8); ax2.set_ylabel("Premium Rate (%)", fontsize=8)
ax2.set_xticks(x_modes); ax2.set_xticklabels(modes, fontsize=8)
ax2.legend(fontsize=7)
for bar in bars1:
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
        f"{bar.get_height():.2f}", ha='center', va='bottom', fontsize=6.5, color=NAVY)
for bar in bars2:
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
        f"{bar.get_height():.2f}", ha='center', va='bottom', fontsize=6.5, color=TEAL)

fig.tight_layout(pad=1.5)
fig.savefig("chart_p2.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p2.png saved | base_cr={base_cr}% peak_M{peak_idx+1}={claim_rate[peak_idx]:.2f}% trough_M{trough_idx+1}={claim_rate[trough_idx]:.2f}%")
print(f"Y1: Air={y1_rates[0]} LCL={y1_rates[1]} FCL={y1_rates[2]} Road={y1_rates[3]}")
print(f"Y2: Air={y2_rates[0]} LCL={y2_rates[1]} FCL={y2_rates[2]} Road={y2_rates[3]}")
