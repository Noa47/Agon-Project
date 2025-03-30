import pytest
from agon_project.vue.view_gui import HexagonGrid, MainWindow, Hexagon
from agon_project.model.game_model import GameModel
from agon_project.controller.game_controller import GameController
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
from unittest.mock import Mock
BOARD_SIZE = 11

def test_main_window_initialization():
    win = MainWindow()
    assert isinstance(win.hex_grid, HexagonGrid)
    assert isinstance(win.left_panel, Gtk.Box)
    assert isinstance(win.right_panel1, Gtk.Notebook)
    assert isinstance(win.right_panel2, Gtk.Box)
    assert isinstance(win.message_label, Gtk.TextView)

def test_hexagon_initialization():
    hexagon = Hexagon(0, 0, 'X')
    assert hexagon.row == 0
    assert hexagon.col == 0
    assert hexagon.value == 'X'
    assert hexagon.is_playable is True

def test_coordinates_converter():
    hexagon = Hexagon(10, 0, 'X')
    hexagon2 = Hexagon(10, 1, '_')
    hexagon3 = Hexagon(0, 0, '#')
    assert hexagon.coordinate() == "a1"
    assert hexagon2.coordinate() == "a2"
    with pytest.raises(ValueError):
        hexagon3.coordinate()

def test_display_board():
    win = MainWindow()
    grid = win.hex_grid

    new_board = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
    grid.display_board(new_board)

    assert len(grid.game_matrix) == BOARD_SIZE
    for row in grid.game_matrix:
        assert len(row) == BOARD_SIZE

    for row in grid.game_matrix:
        for cell in row:
            assert isinstance(cell, Hexagon)
            
    expected_values = list(new_board)
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            assert grid.game_matrix[row][col].value == expected_values[row * BOARD_SIZE + col]

def test_distance_from_center():
    win = MainWindow()
    grid = win.hex_grid
    assert grid.hex_distance(1,1,1,1) == 0 #Centre

    assert grid.hex_distance(1,1,1,2) == 1 #Est
    assert grid.hex_distance(1,1,1,0) == 1 #Ouest
    assert grid.hex_distance(1,1,0,2) == 1 #Nord
    assert grid.hex_distance(1,1,2,0) == 1 #Sud
    assert grid.hex_distance(1,1,0,1) == 1 #Nord-Ouest
    assert grid.hex_distance(1,1,2,1) == 1 #Sud-Est

    assert grid.hex_distance(1,1,1,3) == 2
    assert grid.hex_distance(1,1,1,4) == 3

def test_clic_on_board():
    model = GameModel.make_default_model()
    win = MainWindow()
    controller = GameController(model, win)
    win.controller = controller
    grid = win.hex_grid
    new_board = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
    grid.display_board(new_board)
    event = Mock()
    event.button = 1
    grid.hovered_hexagon = (0,6)
    grid.on_mouse_click("button-press-event", event) 
    assert grid.first_click_position == (0, 6)
    assert grid.game_matrix[0][6].value == 'X'

    grid.hovered_hexagon = (0,9)
    grid.on_mouse_click("button-press-event", event) 
    assert grid.first_click_position == (0, 9)
    assert grid.game_matrix[0][9].value == 'O'

def test_display_message():
    win = MainWindow()
    grid = win.hex_grid
    grid.display_message("test !")
    buffer = win.message_label.get_buffer()
    start_iter = buffer.get_start_iter()
    end_iter = buffer.get_end_iter()
    text = buffer.get_text(start_iter, end_iter, True)
    assert text == "test !"

"""
def test_label_update():
"""