"""
Nissin International Transport Canada -- Shipment Volume & On-Time Delivery Analytics
Chart Type: A -- Shipment Volume & OTD
Seed: 1212 | Run: 36 | Application #: 347
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"

rng = np.random.default_rng(1212)
months = np.arange(1, 25)

base_vol = 505; slope = 3.2
volume = base_vol + slope * (months - 1) + rng.normal(0, 15, 24)
volume = np.clip(volume, 470, 630).astype(int)

base_otd = 91.7
otd = base_otd + rng.normal(0, 0.64, 24)
otd = np.clip(otd, 88.5, 95.0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4))
fig.patch.set_facecolor(LGREY)
ax1.set_facecolor("white"); ax2.set_facecolor("white")

xlabels = [f"M{i}" for i in range(1, 25)]

ax1.bar(months, volume, color=TEAL, alpha=0.80, label="Shipment Volume")
trend_line = base_vol + slope * (months - 1)
ax1.plot(months, trend_line, color=NAVY, linewidth=1.5, linestyle='--', label="Trend")
ax1.set_title("Shipment Volume Growth -- Nissin International Transport Canada", fontsize=9, color=NAVY, fontweight="bold")
ax1.set_xlabel("Month", fontsize=8); ax1.set_ylabel("Shipments", fontsize=8)
ax1.set_xticks(months[::2]); ax1.set_xticklabels(xlabels[::2], fontsize=7)
ax1.legend(fontsize=7)
peak_vol_idx = np.argmax(volume)
ax1.annotate(f"Peak M{peak_vol_idx+1}: {volume[peak_vol_idx]}",
    xy=(months[peak_vol_idx], volume[peak_vol_idx]),
    xytext=(months[peak_vol_idx]-4, volume[peak_vol_idx]+12),
    fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))

ax2.plot(months, otd, color=AMBER, linewidth=2, marker='o', markersize=3, label="OTD Rate (%)")
ax2.axhline(base_otd, color=SLATE, linestyle='--', linewidth=1, label=f"Base {base_otd}%")
ax2.set_title("On-Time Delivery Rate -- 24 Months", fontsize=10, color=NAVY, fontweight="bold")
ax2.set_xlabel("Month", fontsize=8); ax2.set_ylabel("OTD Rate (%)", fontsize=8)
ax2.set_xticks(months[::2]); ax2.set_xticklabels(xlabels[::2], fontsize=7)
ax2.legend(fontsize=7)
otd_peak_idx = np.argmax(otd); otd_dip_idx = np.argmin(otd)
ax2.annotate(f"Peak M{otd_peak_idx+1}: {otd[otd_peak_idx]:.2f}%",
    xy=(months[otd_peak_idx], otd[otd_peak_idx]),
    xytext=(months[otd_peak_idx]+1, otd[otd_peak_idx]+0.3),
    fontsize=7, color=TEAL, arrowprops=dict(arrowstyle="-", color=TEAL))
ax2.annotate(f"Dip M{otd_dip_idx+1}: {otd[otd_dip_idx]:.2f}%",
    xy=(months[otd_dip_idx], otd[otd_dip_idx]),
    xytext=(months[otd_dip_idx]+1, otd[otd_dip_idx]-0.4),
    fontsize=7, color=RED, arrowprops=dict(arrowstyle="-", color=RED))

fig.tight_layout(pad=1.5)
fig.savefig("chart_p1.png", dpi=150, bbox_inches='tight')
plt.close(fig)
print(f"chart_p1.png saved | base_vol={base_vol} slope={slope} range {volume.min()}..{volume.max()} peak_M{peak_vol_idx+1}={volume[peak_vol_idx]}")
print(f"OTD base={base_otd}% peak_M{otd_peak_idx+1}={otd[otd_peak_idx]:.2f}% dip_M{otd_dip_idx+1}={otd[otd_dip_idx]:.2f}%")
