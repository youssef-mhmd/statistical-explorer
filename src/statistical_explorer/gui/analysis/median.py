import tkinter as tk

import seaborn as sns

from ...core.stats import mean_median
from .base_analysis import BaseAnalysisView


class Median(BaseAnalysisView):
    def __init__(self, parent, df):
        super().__init__(parent, df, "Median", "Median = Middle Value")
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()

    def calculate_and_display(self):
        res_df = mean_median(self.df)
        if res_df.empty:
            tk.Label(self.table_frame, text="No numeric columns found.", fg="red", bg="white").pack()
            return
        self.update_table(res_df)

        self.ax.clear()
        melted = res_df.melt(id_vars="Column", var_name="Measure", value_name="Value")
        sns.barplot(data=melted, x="Value", y="Column", hue="Measure", ax=self.ax, palette="PRGn")
        self.ax.set_title("Mean Vs Median Comparison")
        self.fig.tight_layout()
        self.canvas.draw()

    def reset_to_default(self):
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()
