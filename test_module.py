import unittest
import time_series_visualizer
import matplotlib.pyplot as plt

class DataCleaningTestCase(unittest.TestCase):
    def test_data_cleaning(self):
        actual = int(time_series_visualizer.df.count())
        expected = 1238
        self.assertEqual(actual, expected, f"Expected {expected} entries after cleaning, but got {actual}")

class LinePlotTestCase(unittest.TestCase):
    def test_line_plot(self):
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsInstance(fig, type(plt.figure()), "Return type should be a matplotlib figure object")

    def test_line_plot_title(self):
        fig = time_series_visualizer.draw_line_plot()
        fig.suptitle('')
        ax = fig.axes[0]
        has_correct_title = ax.get_title() == 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'
        self.assertTrue(has_correct_title, "Line plot title should be 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'")

    def test_line_plot_labels(self):
        fig = time_series_visualizer.draw_line_plot()
        ax = fig.axes[0]
        has_correct_xlabel = ax.get_xlabel() == 'Date'
        has_correct_ylabel = ax.get_ylabel() == 'Page Views'
        self.assertTrue(has_correct_xlabel, "Line plot xlabel should be 'Date'")
        self.assertTrue(has_correct_ylabel, "Line plot ylabel should be 'Page Views'")

    def test_line_plot_data_quanity(self):
        fig = time_series_visualizer.draw_line_plot()
        ax = fig.axes[0]
        has_data = len(ax.lines) > 0
        self.assertTrue(has_data, "Line plot should be plotted")

class BarPlotTestCase(unittest.TestCase):
    def test_bar_plot(self):
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsInstance(fig, type(plt.figure()), "Return type should be a matplotlib figure object")

    def test_bar_plot_legend_labels(self):
        fig = time_series_visualizer.draw_bar_plot()
        ax = fig.axes[0]
        handles = ax.get_legend().legendHandles
        self.assertEqual(len(handles), 12, "Should have 12 legend handles, one for each month")

    def test_bar_plot_labels(self):
        fig = time_series_visualizer.draw_bar_plot()
        ax = fig.axes[0]
        has_correct_xlabel = ax.get_xlabel() == 'Years'
        has_correct_ylabel = ax.get_ylabel() == 'Average Page Views'
        self.assertTrue(has_correct_xlabel, "Bar plot xlabel should be 'Years'")
        self.assertTrue(has_correct_ylabel, "Bar plot ylabel should be 'Average Page Views'")

class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot(self):
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsInstance(fig, type(plt.figure()), "Return type should be a matplotlib figure object")

    def test_box_plot_number(self):
        fig = time_series_visualizer.draw_box_plot()
        ax = fig.axes
        self.assertEqual(len(ax), 2, "Should have 2 axes")

    def test_box_plot_labels(self):
        fig = time_series_visualizer.draw_box_plot()
        ax1 = fig.axes[0]
        ax2 = fig.axes[1]
        has_correct_title1 = ax1.get_title() == 'Year-wise Box Plot (Trend)'
        has_correct_title2 = ax2.get_title() == 'Month-wise Box Plot (Seasonality)'
        has_correct_xlabel1 = ax1.get_xlabel() == 'Year'
        has_correct_xlabel2 = ax2.get_xlabel() == 'Month'
        has_correct_ylabel1 = ax1.get_ylabel() == 'Page Views'
        has_correct_ylabel2 = ax2.get_ylabel() == 'Page Views'
        self.assertTrue(has_correct_title1, "First box plot title should be 'Year-wise Box Plot (Trend)'")
        self.assertTrue(has_correct_title2, "Second box plot title should be 'Month-wise Box Plot (Seasonality)'")
        self.assertTrue(has_correct_xlabel1, "First box plot xlabel should be 'Year'")
        self.assertTrue(has_correct_xlabel2, "Second box plot xlabel should be 'Month'")
        self.assertTrue(has_correct_ylabel1, "First box plot ylabel should be 'Page Views'")
        self.assertTrue(has_correct_ylabel2, "Second box plot ylabel should be 'Page Views'")

    def test_box_plot_data(self):
        fig = time_series_visualizer.draw_box_plot()
        ax1 = fig.axes[0]
        ax2 = fig.axes[1]
        self.assertEqual(len(ax1.containers), 1, "Should have 1 box in the first plot")
        self.assertEqual(len(ax2.containers), 1, "Should have 1 box in the second plot")

if __name__ == "__main__":
    unittest.main()
