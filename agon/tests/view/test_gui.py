import pytest
from agon_project.vue.view_gui import HexagonGrid, MainWindow
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk

def test_main_window_initialization():
    win = MainWindow()
    assert isinstance(win.hex_grid, HexagonGrid)
    assert isinstance(win.left_panel, Gtk.Box)
    assert isinstance(win.right_panel1, Gtk.Box)
    assert isinstance(win.right_panel2, Gtk.Box)
    assert isinstance(win.message_label, Gtk.Label)

def test_coordinates_converter():
    grid = HexagonGrid(None)
    assert grid.CoordinatesConverter((0, 0)) == "k1"
    assert grid.CoordinatesConverter((10, 10)) == "a11"

"""
def test_mouse_move_updates_hovered_hexagon():
    TO DO ~ Test pour vérifier si le mouvement de la souris est toujours detecté aux bonnes coordoonées du board
    assert hovered_hexagon == coordoonnées de la souris
"""