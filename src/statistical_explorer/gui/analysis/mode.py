import seaborn as sns

from ...core.stats import modes
from .base_analysis import BaseAnalysisView


class Mode(BaseAnalysisView):
    def __init__(self, parent, df):
        super().__init__(parent, df, "Mode", "Mode = Value with highest frequency")
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()

    def calculate_and_display(self):
        res_df = modes(self.df)
        self.update_table(res_df)

        # Chart the column whose mode is most frequent: its top 8 values.
        self.ax.clear()
        if not res_df.empty:
            column = res_df.index[0]
            data = self.df[column].value_counts().head(8)
            labels = data.index.astype(str)
            sns.barplot(x=data.values, y=labels, hue=labels, legend=False, ax=self.ax, palette="viridis")
            self.ax.set_title(f"Frequencies In '{column}' (Top 8)")
            self.ax.set_xlabel("Count")
        self.fig.tight_layout()
        self.canvas.draw()

    def reset_to_default(self):
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()
