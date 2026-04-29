"""
Senator International Canada — Project 1
CBSA Customs Release Rate & ACI Error Rate — Charter Freight Compliance
Chart Pair D | Seed 1044
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import os

NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng=np.random.default_rng(1044)
out=os.path.join(os.path.dirname(__file__),"chart_p1.png")
months=np.arange(1,25)

release=rng.uniform(97.1,99.2,24)
release[3]=92.8; release[4]=94.5; release[20]=91.9; release[21]=93.8
err=rng.uniform(1.3,2.7,24)
err[3]=6.1; err[4]=4.4; err[20]=6.8; err[21]=5.0

fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in(ax1,ax2): ax.set_facecolor(LGREY)

ax1.plot(months,release,color=NAVY,linewidth=2,marker='o',markersize=4)
ax1.axhline(97.0,color=TEAL,linestyle='--',linewidth=1.2,label='97% Target')
ax1.axhspan(87,92,color=RED,alpha=0.08)
ax1.set_ylabel("Release Rate (%)",fontsize=8); ax1.set_xlabel("Month",fontsize=8)
ax1.set_title("CBSA Customs Release Rate — Charter Freight",fontsize=10,color=NAVY,fontweight='bold')
ax1.set_ylim(87,100.5); ax1.legend(fontsize=8)
ax1.annotate("Apr Y1: 92.8%\nCBSA portal outage\nduring charter peak",xy=(4,92.8),xytext=(6.5,90.5),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
ax1.annotate("Sept Y2: 91.9%",xy=(21,91.9),xytext=(17.5,89.8),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
ax1.axvline(x=5,color=AMBER,linestyle=':',linewidth=1.2,alpha=0.8)
ax1.axvline(x=22,color=AMBER,linestyle=':',linewidth=1.2,alpha=0.8)
ax1.text(5.2,99.5,"Protocol\nActivated",fontsize=6.5,color=AMBER)
ax1.text(22.2,99.5,"Protocol\nActivated",fontsize=6.5,color=AMBER)

ax2.fill_between(months,0,err,alpha=0.25,color=RED)
ax2.plot(months,err,color=RED,linewidth=2,marker='o',markersize=4)
ax2.axhline(3.0,color=TEAL,linestyle='--',linewidth=1.2,label='3% Target')
ax2.axhline(5.5,color=AMBER,linestyle=':',linewidth=1.0,label='5.5% High-Risk')
ax2.set_ylabel("ACI Error Rate (%)",fontsize=8); ax2.set_xlabel("Month",fontsize=8)
ax2.set_title("ACI Documentation Error Rate",fontsize=10,color=NAVY,fontweight='bold')
ax2.set_ylim(0,9); ax2.legend(fontsize=8)
ax2.annotate("Apr Y1: 6.1%",xy=(4,6.1),xytext=(6.5,7.5),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
ax2.annotate("Sept Y2: 6.8%",xy=(21,6.8),xytext=(17.5,8.0),
             arrowprops=dict(arrowstyle='->',color=RED),fontsize=7,color=RED)
for ax in(ax1,ax2): ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False); ax.set_xticks(np.arange(1,25,2))
plt.tight_layout(); plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close()
print("Saved:",out)
