from io import BytesIO

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.express as px
import seaborn as sns

from data_service import LABELS

BG = "#171b2d"      # nền thẻ
INK = "#e8eaf2"     # chữ
GRID = "#2b3150"
AMBER = "#f5b942"
GRADE_COLORS = {
    "Kém": "#ef5350", "Yếu": "#ff8a50", "Trung bình": "#f5b942",
    "Khá": "#5aa9ff", "Giỏi": "#3ddc97",
}


def distribution_png(df):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    if df.empty:
        ax.text(0.5, 0.5, "Chưa có dữ liệu", ha="center", va="center",
                color=INK, fontsize=14, transform=ax.transAxes)
        ax.axis("off")
    else:
        sns.histplot(data=df, x="total_score", bins=10, kde=True,
                     color=AMBER, edgecolor=BG, ax=ax)
        ax.set(title="Phân phối điểm tổng kết",
               xlabel="Điểm tổng kết", ylabel="Số sinh viên")
        ax.title.set_color(INK)
        ax.title.set_fontweight("bold")
        for label in (ax.xaxis.label, ax.yaxis.label):
            label.set_color(INK)
        ax.tick_params(colors=INK)
        ax.grid(color=GRID, alpha=0.7)
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
    fig.tight_layout()
    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=140, facecolor=BG)
    plt.close(fig)
    buffer.seek(0)
    return buffer


def classification_chart_html(df):
    counts = (
        df["classification"].astype(str)
        .value_counts()
        .reindex(LABELS, fill_value=0)
        .rename_axis("classification")
        .reset_index(name="count")
    )
    fig = px.bar(
        counts, x="classification", y="count",
        color="classification", color_discrete_map=GRADE_COLORS,
        title="Số sinh viên theo xếp loại",
        labels={"classification": "Xếp loại", "count": "Số sinh viên"},
    )
    fig.update_layout(
        showlegend=False, height=420,
        template="plotly_dark",
        paper_bgcolor=BG, plot_bgcolor=BG,
        font=dict(family="Be Vietnam Pro, Arial, sans-serif", color=INK),
        margin=dict(l=20, r=20, t=60, b=20),
    )
    fig.update_yaxes(gridcolor=GRID, dtick=1)
    return fig.to_html(
        full_html=False, include_plotlyjs="cdn"
    )
