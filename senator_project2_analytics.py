"""
Senator International Canada — Project 2
Charter Freight Volume Growth & On-Time Delivery — European Winter Fog Analysis
Chart Pair A | Seed 1045
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng=np.random.default_rng(1045)
out=os.path.join(os.path.dirname(__file__),"chart_p2.png")
months=np.arange(1,25)

base_vol=28+np.arange(24)*3.6+rng.uniform(-4,4,24)
trend=28+np.arange(24)*3.6
otd=rng.uniform(96.2,99.0,24)
otd[11]=89.4; otd[12]=92.1; otd[23]=90.8

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in(ax1,ax2): ax.set_facecolor(LGREY)

ax1.bar(months,base_vol,color=NAVY,alpha=0.8,edgecolor='white',linewidth=0.5,label="Monthly Charter Volume")
ax1.plot(months,trend,color=AMBER,linewidth=2,linestyle='--',label="+3.6 units/month trend")
ax1.set_ylabel("Shipment Volume (Units)",fontsize=8); ax1.set_xlabel("Month",fontsize=8)
ax1.set_title("Charter Freight Volume Growth",fontsize=10,color=NAVY,fontweight='bold')
ax1.legend(fontsize=8)

ax2.plot(months,otd,color=TEAL,linewidth=2,marker='o',markersize=4)
ax2.axhline(95.0,color=NAVY,linestyle='--',linewidth=1.2,label="95% Target")
ax2.axhspan(85,91,color=RED,alpha=0.07)
ax2.set_ylabel("OTD Rate (%)",fontsize=8); ax2.set_xlabel("Month",fontsize=8)
ax2.set_title("On-Time Delivery - European Winter Fog Analysis",fontsize=10,color=NAVY,fontweight='bold')
ax2.set_ylim(85,100.5); ax2.legend(fontsize=8)
ax2.annotate("Dec Y1: 89.4%\nEuropean winter fog /\nairport ground stops",xy=(12,89.4),xytext=(8.5,87.0),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
ax2.annotate("Dec Y2: 90.8%",xy=(24,90.8),xytext=(20.5,88.5),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
for ax in(ax1,ax2): ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False); ax.set_xticks(np.arange(1,25,2))
plt.tight_layout(); plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close()
print("Saved:",out)
