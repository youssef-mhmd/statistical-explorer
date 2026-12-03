"""Smoke tests that drive the real Tk window (skipped when no display is available)."""

import tkinter as tk

import pytest

from statistical_explorer.gui.app import StatsExplorerApp

VIEWS = ["Data Table", "Bar Plot", "Scatter Plot", "Histogram", "Box Plot", "Pie Chart",
         "Range & Mid Range", "Mean", "Median", "Mode", "Variance & Std Dev"]


@pytest.fixture
def app():
    try:
        application = StatsExplorerApp()
    except tk.TclError:
        pytest.skip("no display")
    application.withdraw()
    yield application
    application.destroy()


def test_dataset_is_loaded_on_start(app):
    assert len(app.df) == 500
    assert "Records: 500" in app.info_label.cget("text")
    assert len(app.current_view_widget.tree.get_children()) == 200


@pytest.mark.parametrize("view", VIEWS[1:])
def test_every_view_opens_and_draws(app, view):
    app.show_view(view)
    app.update()
    widget = app.current_view_widget
    assert app.current_view_name == view
    assert widget.ax.has_data() or widget.ax.patches or widget.ax.collections


def test_bar_plot_mean_of_column_and_reset(app):
    app.show_view("Bar Plot")
    bar = app.current_view_widget
    bar.y_var.set("Mean final_score")
    bar.update_chart()
    assert bar.reset_btn.winfo_manager() == "pack"
    bar.reset_to_default()
    assert bar.y_var.get() == "Count"


def test_scatter_plot_without_colour(app):
    app.show_view("Scatter Plot")
    scatter = app.current_view_widget
    scatter.hue_var.set("None")
    scatter.update_chart()
    assert scatter.ax.collections


def test_analysis_tables_are_filled(app):
    for view in VIEWS[6:]:
        app.show_view(view)
        tree = app.current_view_widget.table_frame.winfo_children()[0]
        assert tree.get_children(), view


@pytest.mark.parametrize("view, var", [("Bar Plot", "group_var"), ("Pie Chart", "column_var"),
                                       ("Box Plot", "group_var"), ("Scatter Plot", "hue_var")])
def test_charts_default_to_a_real_category(app, view, var):
    app.show_view(view)
    assert getattr(app.current_view_widget, var).get() == "gender"
