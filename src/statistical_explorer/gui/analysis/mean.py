import tkinter as tk

import seaborn as sns

from ...core.stats import means
from .base_analysis import BaseAnalysisView


class Mean(BaseAnalysisView):
    def __init__(self, parent, df):
        super().__init__(parent, df, "Mean (Average)", "Mean = Σx / n")
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()

    def calculate_and_display(self):
        res_df = means(self.df)
        if res_df.empty:
            tk.Label(self.table_frame, text="No numeric columns found.", fg="red", bg="white").pack()
            return
        self.update_table(res_df)

        self.ax.clear()
        sns.barplot(data=res_df, y="Column", x="Mean", hue="Column", legend=False, ax=self.ax, palette="YlGnBu")
        self.ax.set_title("Mean Values (Sorted)")
        for i, p in enumerate(self.ax.patches):
            self.ax.annotate(f"{p.get_width():.2f}", (p.get_width(), i), ha="left", va="center",
                             fontsize=10, xytext=(5, 0), textcoords="offset points")
        self.fig.tight_layout()
        self.canvas.draw()

    def reset_to_default(self):
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()
