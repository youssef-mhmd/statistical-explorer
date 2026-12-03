import tkinter as tk

import seaborn as sns

from ...core.stats import range_midrange
from .base_analysis import BaseAnalysisView


class RangeMidRange(BaseAnalysisView):
    def __init__(self, parent, df):
        super().__init__(parent, df, "Range & Mid Range", "Range = Max - Min | MidRange = (Max+Min)/2")
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()

    def calculate_and_display(self):
        res_df = range_midrange(self.df)
        if res_df.empty:
            tk.Label(self.table_frame, text="No numeric columns found.", fg="red", bg="white").pack()
            return
        self.update_table(res_df)

        self.ax.clear()
        # Horizontal bars (y=Column) keep the column names from overlapping.
        melted = res_df.melt(id_vars="Column", var_name="Measure", value_name="Value")
        sns.barplot(data=melted, y="Column", x="Value", hue="Measure", ax=self.ax, palette="Oranges")
        self.ax.set_title("Range & Mid-Range Comparison")
        self.ax.set_xlabel("Value")
        self.ax.set_ylabel("")
        self.fig.tight_layout()
        self.canvas.draw()

    def reset_to_default(self):
        if self.df is not None and not self.df.empty:
            self.calculate_and_display()
