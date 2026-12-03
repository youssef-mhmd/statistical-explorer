import tkinter as tk

import seaborn as sns

from ...core.stats import variance_std
from .base_analysis import BaseAnalysisView


class VarianceStdDev(BaseAnalysisView):
    def __init__(self, parent, df):
        # Sample variance, matching pandas' var() and std().
        super().__init__(parent, df, "Variance & Std Dev", "Var = Σ(x-x̄)²/(n-1) | Std Dev = √Var")
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()

    def calculate_and_display(self):
        res_df = variance_std(self.df)
        if res_df.empty:
            tk.Label(self.table_frame, text="No numeric columns found.", fg="red", bg="white").pack()
            return
        self.update_table(res_df)

        self.ax.clear()
        melted = res_df.melt(id_vars="Column", var_name="Measure", value_name="Value")
        sns.barplot(data=melted, x="Value", y="Column", hue="Measure", ax=self.ax, palette="magma")
        self.ax.set_title("Variance Vs Standard Deviation")
        self.fig.tight_layout()
        self.canvas.draw()

    def reset_to_default(self):
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()
