"""
Generate all figures for "确定性边界：AI 编程时代的 DDD、SDD、TDD" (M1).

Outputs (PNG, 140 DPI):
  images/F-01-three-boundaries.png   概率系统与三种确定性边界（总图，第 2 章）
  images/F-02-ddd-semantic.png       DDD 语义边界示意（第 3 章）
  images/F-03-sdd-contract.png       SDD 规格层的可执行化（第 4 章）
  images/F-04-tdd-verification.png   TDD 作为验证边界（第 5 章）
  images/F-05-synthesis.png          三种边界协同工作流（第 6 章）

Run: python3 generate_figures.py
"""
import os
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle

# ---------- 字体（与架构深读卷一致） ----------
for fp in ['/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc']:
    if os.path.exists(fp):
        font_manager.fontManager.addfont(fp)
mpl.rcParams['font.family'] = ['WenQuanYi Zen Hei', 'DejaVu Sans']
mpl.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei', 'DejaVu Sans']
mpl.rcParams['axes.unicode_minus'] = False
mpl.rcParams['font.size'] = 10
mpl.rcParams['axes.edgecolor'] = '#e5e7eb'

OUT = os.path.dirname(os.path.abspath(__file__)) + '/images'
os.makedirs(OUT, exist_ok=True)

# ---------- 调色板（柔和书卷风，与架构深读卷同源） ----------
C_INK    = '#1f2937'
C_MUTED  = '#6b7280'
C_LINE   = '#d1d5db'
C_BG     = '#ffffff'

C_DDD    = '#6366f1'   # indigo  — 语义
C_SDD    = '#10b981'   # emerald — 契约
C_TDD    = '#f59e0b'   # amber   — 验证
C_PROB   = '#ef4444'   # red     — 概率系统
C_DELIV  = '#8b5cf6'   # violet  — 交付
C_SOFT_D = '#eef2ff'
C_SOFT_S = '#ecfdf5'
C_SOFT_T = '#fffbeb'
C_SOFT_P = '#fef2f2'
C_SOFT_X = '#f5f3ff'


# ---------- 绘图辅助 ----------
def new_fig(w=12, h=7, xlim=100, ylim=60):
    fig, ax = plt.subplots(figsize=(w, h), dpi=140)
    ax.set_facecolor(C_BG)
    fig.patch.set_facecolor(C_BG)
    ax.set_xlim(0, xlim)
    ax.set_ylim(0, ylim)
    ax.axis('off')
    return fig, ax


def box(ax, x, y, w, h, text, fc=C_SOFT_D, ec=C_DDD, fs=10, fw='normal',
        tc=C_INK, radius=0.4, lw=1.5):
    p = FancyBboxPatch((x, y), w, h,
                       boxstyle=f"round,pad=0.02,rounding_size={radius}",
                       fc=fc, ec=ec, linewidth=lw)
    ax.add_patch(p)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center',
            fontsize=fs, fontweight=fw, color=tc)
    return p


def arrow(ax, x1, y1, x2, y2, color=C_MUTED, style='->', lw=1.4,
          label=None, label_pos=0.5, label_offset=(0, 0.7), fs=8.5,
          rad=0, connectionstyle=None):
    cs = connectionstyle or f"arc3,rad={rad}"
    a = FancyArrowPatch((x1, y1), (x2, y2),
                        arrowstyle=style, color=color,
                        mutation_scale=15, linewidth=lw,
                        connectionstyle=cs)
    ax.add_patch(a)
    if label:
        mx = x1 + (x2 - x1) * label_pos + label_offset[0]
        my = y1 + (y2 - y1) * label_pos + label_offset[1]
        ax.text(mx, my, label, ha='center', fontsize=fs,
                color=color, style='italic')


def title(ax, text, y=56, fs=15):
    ax.text(50, y, text, ha='center', va='center',
            fontsize=fs, fontweight='bold', color=C_INK)


def subtitle(ax, text, y=52, fs=10):
    ax.text(50, y, text, ha='center', va='center',
            fontsize=fs, color=C_MUTED, style='italic')


def save(name):
    path = f"{OUT}/{name}"
    plt.savefig(path, bbox_inches='tight', dpi=140, facecolor=C_BG)
    plt.close()
    print(f"  ✓ {path}")


def legend_chip(ax, x, y, color, label, soft_color=None):
    soft_color = soft_color or color
    ax.add_patch(Rectangle((x, y - 0.8), 2.4, 1.6,
                           fc=soft_color, ec=color, linewidth=1.2))
    ax.text(x + 3.2, y, label, fontsize=9, color=C_INK, va='center')


# ============================================================
# F-01 : 概率系统与三种确定性边界（总图，第 2 章用）
# ============================================================
fig, ax = new_fig(14, 8, ylim=70)
title(ax, "概率系统提议，确定性系统裁决", y=66)
subtitle(ax, "三种确定性边界分别落在 AI 编程链条的不同位置，各自拦截不同类型的失败", y=62)

# 左：概率系统（提议方）
box(ax, 4, 26, 20, 14,
    "概率系统\n（LLM Agent）\n\n产出：函数 / 配置\n规格 / 测试 / 重构",
    fc=C_SOFT_P, ec=C_PROB, fs=10, fw='bold')

# 中：三边界
ax.text(50, 50, "三种确定性边界", fontsize=12, fontweight='bold',
        color=C_INK, ha='center')
ax.plot([34, 66], [48, 48], color=C_LINE, linewidth=1)

box(ax, 30, 36, 16, 9, "语义边界\nDDD", fc=C_SOFT_D, ec=C_DDD, fs=11, fw='bold')
box(ax, 42, 22, 16, 9, "契约边界\nSDD", fc=C_SOFT_S, ec=C_SDD, fs=11, fw='bold')
box(ax, 54, 8, 16, 9, "验证边界\nTDD", fc=C_SOFT_T, ec=C_TDD, fs=11, fw='bold')

ax.text(38, 33.5, "限界上下文\n统一语言\n防腐层",
        fontsize=8, color=C_DDD, ha='center', va='center', style='italic')
ax.text(50, 19.5, "规格即契约\nschema / EARS\nSpec Kit / Kiro",
        fontsize=8, color=C_SDD, ha='center', va='center', style='italic')
ax.text(62, 5.5, "测试即裁决\nRed-Green\nfail-to-pass",
        fontsize=8, color=C_TDD, ha='center', va='center', style='italic')

# 概率系统 → 三边界（同一提议级联经过三道裁决）
arrow(ax, 24, 33, 30, 40, color=C_PROB, lw=1.6)
arrow(ax, 24, 33, 42, 26.5, color=C_PROB, lw=1.6)
arrow(ax, 24, 33, 54, 12.5, color=C_PROB, lw=1.6)

# 三边界 → 交付
box(ax, 78, 26, 18, 14,
    "交付\n\n主分支合并\n部署\n回滚决策",
    fc=C_SOFT_X, ec=C_DELIV, fs=10, fw='bold')
arrow(ax, 46, 40, 78, 35, color=C_DDD, lw=1.4)
arrow(ax, 58, 26.5, 78, 33, color=C_SDD, lw=1.4)
arrow(ax, 70, 12.5, 78, 30, color=C_TDD, lw=1.4)

# 拦截失败标注
ax.text(27, 46, "拦截语义漂移", fontsize=8.5, color=C_DDD,
        ha='right', style='italic')
ax.text(28, 21, "拦截规格幻觉", fontsize=8.5, color=C_SDD,
        ha='right', style='italic')
ax.text(28, 7, "拦截测试假阳性", fontsize=8.5, color=C_TDD,
        ha='right', style='italic')

ax.text(50, 1.5,
        "命题（Khalili 2025-10）：单一方法论各自失效，三边界协同才构成完整工作流",
        ha='center', fontsize=9, color=C_MUTED, style='italic')

save('F-01-three-boundaries.png')


# ============================================================
# F-02 : DDD 语义边界（第 3 章用）
# ============================================================
fig, ax = new_fig(14, 8, ylim=70)
title(ax, 'DDD — 语义边界：把"意义"约束在工程可校验的位置', y=66)
subtitle(ax, "限界上下文作为认知边界，防腐层作为语义校验屏障", y=62)

# 两个限界上下文
box(ax, 5, 22, 30, 28, "", fc=C_SOFT_D, ec=C_DDD, lw=2, radius=0.6)
ax.text(20, 47, "限界上下文 A：定价", fontsize=12, fontweight='bold',
        color=C_DDD, ha='center')
ax.text(20, 43, "Pricing Context", fontsize=9, color=C_MUTED,
        ha='center', style='italic')
box(ax, 9, 28, 22, 5, "统一语言\ndelisting, floor price", fc='white',
    ec=C_DDD, fs=8.5, radius=0.3)
box(ax, 9, 33, 22, 5, "Pydantic 模型\nDelistingEvent", fc='white',
    ec=C_DDD, fs=8.5, radius=0.3)
box(ax, 9, 38, 22, 4, "Prompt（精简）", fc='white',
    ec=C_DDD, fs=8.5, radius=0.3)

box(ax, 50, 22, 30, 28, "", fc=C_SOFT_S, ec=C_SDD, lw=2, radius=0.6)
ax.text(65, 47, "限界上下文 B：库存", fontsize=12, fontweight='bold',
        color=C_SDD, ha='center')
ax.text(65, 43, "Warehouse Context", fontsize=9, color=C_MUTED,
        ha='center', style='italic')
box(ax, 54, 28, 22, 5, "统一语言\nstock, reservation", fc='white',
    ec=C_SDD, fs=8.5, radius=0.3)
box(ax, 54, 33, 22, 5, "Pydantic 模型\nStockReconciliation", fc='white',
    ec=C_SDD, fs=8.5, radius=0.3)
box(ax, 54, 38, 22, 4, "Prompt（精简）", fc='white',
    ec=C_SDD, fs=8.5, radius=0.3)

# 中间：防腐层（ACL）作为契约 schema
box(ax, 36, 30, 14, 12,
    "防腐层\n（ACL）\n\nAvailabilitySignal\nschema 校验",
    fc='#fafafa', ec=C_DELIV, lw=2, fs=9, fw='bold')
arrow(ax, 35, 36, 36, 36, color=C_MUTED, lw=1.4)
arrow(ax, 50, 36, 50, 36, color=C_MUTED, lw=1.4)
arrow(ax, 31, 36, 36, 36, color=C_DDD, lw=1.6,
      label="提议", label_pos=0.5, label_offset=(0, 1.2))
arrow(ax, 50, 36, 54, 36, color=C_SDD, lw=1.6,
      label="语义校验", label_pos=0.5, label_offset=(0, 1.2))

# 上下文映射标注
ax.text(43, 14, "上下文映射（Context Mapping）",
        fontsize=10, fontweight='bold', color=C_DELIV, ha='center')
ax.text(43, 10.5,
        "把团队间的隐式语义漂移前移为显式、可校验的 schema 契约",
        fontsize=9, color=C_MUTED, ha='center', style='italic')
ax.text(43, 5,
        "Golovko（2026-02）：prompt 从数千 token 降到约 500，"
        "领域逻辑占比从 15% 升到 90%",
        fontsize=8.5, color=C_MUTED, ha='center')

# 拦截标注
ax.text(20, 17, "拦截：跨上下文语义漂移", fontsize=8.5,
        color=C_DDD, ha='center', style='italic')
ax.text(65, 17, "拦截：跨上下文语义漂移", fontsize=8.5,
        color=C_SDD, ha='center', style='italic')

save('F-02-ddd-semantic.png')


# ============================================================
# F-03 : SDD 规格层的可执行化（第 4 章用）
# ============================================================
fig, ax = new_fig(14, 6.5, ylim=55)
title(ax, "SDD — 契约边界：规格从文档升级为可校验的契约", y=51)
subtitle(ax, "需求 → Markdown 规格 → schema/EARS → 可校验契约 → 实现", y=47)

stages = [
    ("需求", "自然语言\nissue / 讨论", 8,  C_SOFT_P, C_PROB),
    ("Markdown\n规格", "spec.md\n约束条款", 26, C_SOFT_T, C_TDD),
    ("schema /\nEARS", "Pydantic\nWHEN/SHALL", 44, C_SOFT_D, C_DDD),
    ("可校验\n契约", "Spec Kit\n/speckit.converge", 62, C_SOFT_S, C_SDD),
    ("实现", "LLM 生成\n+ agent", 80, C_SOFT_X, C_DELIV),
    ("CI 校验", "fail-loud\nblock merge", 96, C_MUTED, C_INK),
]

# 横向流水线
for i, (name, desc, x, fc, ec) in enumerate(stages):
    box(ax, x - 7, 25, 14, 11, f"{name}\n\n{desc}",
        fc=fc, ec=ec, fs=9, radius=0.4)
    if i < len(stages) - 1:
        nx = stages[i + 1][2]
        arrow(ax, x + 7, 30.5, nx - 7, 30.5,
              color=ec, lw=1.6)

# 上方：上下文层与规格层的分工
ax.text(35, 44, "上下文层（每启动 agent 必读）",
        fontsize=10, fontweight='bold', color=C_MUTED, ha='center')
box(ax, 14, 37, 18, 5, "AGENTS.md", fc='#fafafa', ec=C_MUTED, fs=9, radius=0.3)
box(ax, 38, 37, 18, 5, "CLAUDE.md", fc='#fafafa', ec=C_MUTED, fs=9, radius=0.3)

ax.text(78, 44, "任务层（每次任务单独生成）",
        fontsize=10, fontweight='bold', color=C_SDD, ha='center')
box(ax, 62, 37, 14, 5, "spec.md", fc=C_SOFT_S, ec=C_SDD, fs=9, radius=0.3)
box(ax, 80, 37, 14, 5, "tasks.md", fc=C_SOFT_S, ec=C_SDD, fs=9, radius=0.3)
arrow(ax, 80, 37, 62, 30.5, color=C_SDD, lw=1.2,
       style='->', rad=-0.3)

# 下方：拦截的失败类型
ax.text(50, 17, "契约边界拦截的失败类型",
        fontsize=10, fontweight='bold', color=C_INK, ha='center')
fail_box_y = 8
fails = [
    ("规格幻觉", C_PROB),
    ("spec drift\n（规格与现实脱钩）", C_TDD),
    ("接口隐式假设\n（natural-language API）", C_DDD),
]
seg_w = 26
for i, (label, c) in enumerate(fails):
    x = 14 + i * (seg_w + 2)
    box(ax, x, fail_box_y, seg_w, 5, label, fc='white', ec=c, fs=9, radius=0.3)

ax.text(50, 3,
        "Böckeler（2025-10）三层：spec-first / spec-anchored / spec-as-source",
        ha='center', fontsize=8.5, color=C_MUTED, style='italic')

save('F-03-sdd-contract.png')


# ============================================================
# F-04 : TDD 作为验证边界（第 5 章用）
# ============================================================
fig, ax = new_fig(13, 7.5, ylim=70)
title(ax, "TDD — 验证边界：每一次提议都被确定性裁决", y=66)
subtitle(ax, "概率生成 → 测试裁决 → 失败回流，循环闭合", y=62)

# 中心圆：TDD 循环
center = (50, 32)
ax.add_patch(Circle(center, 4, fc=C_SOFT_T, ec=C_TDD, linewidth=2))
ax.text(center[0], center[1] + 0.6, "测试", fontsize=11,
        fontweight='bold', color=C_TDD, ha='center')
ax.text(center[0], center[1] - 1.4, "裁决", fontsize=9,
        color=C_TDD, ha='center')

# 上：概率系统（提议方）
box(ax, 38, 50, 24, 8,
    "概率系统（LLM Agent）\n提议：函数 / 修复 / 重构",
    fc=C_SOFT_P, ec=C_PROB, fs=10, fw='bold')

# 下左：实现（GREEN）
box(ax, 8, 24, 22, 8,
    "实现\nGREEN\n\n代码满足测试",
    fc=C_SOFT_S, ec=C_SDD, fs=10, fw='bold')

# 下右：失败回流（RED）
box(ax, 70, 24, 22, 8,
    "失败\nRED\n\n回到概率系统\n修正提议",
    fc=C_SOFT_T, ec=C_TDD, fs=10, fw='bold')

# 底部：CI 闸门
box(ax, 30, 8, 40, 6,
    "CI 闸门：fail-to-pass 必须存在 / 通过型测试不计数\n（Adamo Jr. 2025-10：validation ≠ transcription）",
    fc='#fafafa', ec=C_DELIV, fs=9, radius=0.3)

# 四向箭头构成循环
arrow(ax, 50, 50, 50, 36, color=C_PROB, lw=1.8,
      label="提议", label_pos=0.5, label_offset=(2.5, 0))
arrow(ax, 46, 30, 30, 28, color=C_TDD, lw=1.6,
      label="裁决 → 实现", label_pos=0.5, label_offset=(0, 1.5), rad=-0.15)
arrow(ax, 70, 28, 54, 30, color=C_TDD, lw=1.6,
      label="失败回流", label_pos=0.5, label_offset=(0, 1.5), rad=-0.15)
arrow(ax, 22, 24, 35, 14, color=C_SDD, lw=1.4,
      label="合并", label_pos=0.5, label_offset=(-3, 0), rad=0.2)
arrow(ax, 50, 14, 65, 24, color=C_TDD, lw=1.4,
      label="拒绝", label_pos=0.5, label_offset=(3, 0), rad=0.2)

# 右侧量化点
ax.text(95, 60,
        "e-Otter++（2025-08）\nTDD-Bench Verified\n63% fail-to-pass\n突破",
        fontsize=8.5, color=C_TDD, ha='center', style='italic',
        bbox=dict(boxstyle='round,pad=0.5', fc=C_SOFT_T, ec=C_TDD, lw=1))
ax.text(95, 38,
        "AI Engineer 2026\nobservability 89%\nevals 52%\n37 点缺口",
        fontsize=8.5, color=C_PROB, ha='center', style='italic',
        bbox=dict(boxstyle='round,pad=0.5', fc=C_SOFT_P, ec=C_PROB, lw=1))
ax.text(95, 16,
        'monday.com\n80% 陷阱\n"almost correct" 比\n明显错误更难调试',
        fontsize=8.5, color=C_DELIV, ha='center', style='italic',
        bbox=dict(boxstyle='round,pad=0.5', fc=C_SOFT_X, ec=C_DELIV, lw=1))

save('F-04-tdd-verification.png')


# ============================================================
# F-05 : 三种边界协同工作流（第 6 章用）
# ============================================================
fig, ax = new_fig(14, 8, ylim=70)
title(ax, "三种边界协同：从需求到交付的完整 AI 编程工作流", y=66)
subtitle(ax, "DDD 定边界 → SDD 定契约 → TDD 定验证 → 交付，三边界在 CI 里级联", y=62)

# 横向四阶段
phases = [
    ("1 需求澄清", "DDD\n定语义边界", 10, C_SOFT_D, C_DDD,
     "统一语言\n限界上下文\nACL"),
    ("2 规格生成", "SDD\n定契约边界", 32, C_SOFT_S, C_SDD,
     "Markdown spec\nPydantic schema\nEARS 验收"),
    ("3 实现生成", "LLM Agent\n提议代码", 54, C_SOFT_P, C_PROB,
     "Spec Kit tasks\nClaude Code\nPocock TDD skill"),
    ("4 验证与集成", "TDD\n定验证边界", 76, C_SOFT_T, C_TDD,
     "fail-to-pass\nCI 闸门\nmerge"),
]
for i, (phase, body, x, fc, ec, detail) in enumerate(phases):
    box(ax, x - 9, 30, 18, 18, "", fc=fc, ec=ec, lw=2, radius=0.5)
    ax.text(x, 44, phase, fontsize=11, fontweight='bold',
            color=ec, ha='center')
    ax.text(x, 39, body, fontsize=9.5, color=C_INK, ha='center')
    ax.text(x, 33, detail, fontsize=8, color=C_MUTED,
            ha='center', style='italic')
    if i < len(phases) - 1:
        nx = phases[i + 1][2]
        arrow(ax, x + 9, 39, nx - 9, 39, color=C_MUTED, lw=2)

# 顶部：交付
box(ax, 88, 30, 11, 18, "", fc=C_SOFT_X, ec=C_DELIV, lw=2, radius=0.5)
ax.text(93.5, 44, "交付", fontsize=11, fontweight='bold',
        color=C_DELIV, ha='center')
ax.text(93.5, 39, "主分支\n部署", fontsize=9, color=C_INK, ha='center')
ax.text(93.5, 33, "回滚\n决策", fontsize=8, color=C_MUTED,
        ha='center', style='italic')
arrow(ax, 85, 39, 88, 39, color=C_DELIV, lw=2)

# 底部：失败回流
ax.text(50, 22, "失败回流（任一边界拦截 → 回到对应阶段）",
        fontsize=10, fontweight='bold', color=C_MUTED, ha='center')
arrow(ax, 76, 30, 54, 22, color=C_TDD, lw=1.2, rad=0.2,
      style='->', label="TDD 拦截", label_pos=0.5, label_offset=(0, -1.5), fs=8)
arrow(ax, 54, 22, 32, 22, color=C_PROB, lw=1.2, rad=0.0,
      style='->', label="实现失败", label_pos=0.5, label_offset=(0, 1.5), fs=8)
arrow(ax, 32, 22, 10, 30, color=C_SDD, lw=1.2, rad=-0.2,
      style='->', label="SDD 拦截", label_pos=0.5, label_offset=(0, -1.5), fs=8)
arrow(ax, 10, 30, 10, 22, color=C_DDD, lw=1.2, rad=0,
      style='->', label="DDD 拦截", label_pos=0.5, label_offset=(-3, 0), fs=8)

# 底部说明
ax.text(50, 12, "协同的工程经济学（Beck 2025-06）",
        fontsize=10, fontweight='bold', color=C_INK, ha='center')
ax.text(50, 8,
        "生成成本从 10 分钟降到 10 秒，验证成本仍 1 分钟 → "
        "验证在总成本占比从 9% 升到 86%",
        ha='center', fontsize=9, color=C_MUTED, style='italic')
ax.text(50, 3,
        '瓶颈迁移要求保留"继续思考"的能力 → 承载点是三道确定性边界',
        ha='center', fontsize=9, color=C_MUTED, style='italic')

save('F-05-synthesis.png')


print("\n全部 5 张图生成完成。输出目录：", OUT)
