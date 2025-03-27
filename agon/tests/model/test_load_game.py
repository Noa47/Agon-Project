import pytest
import os
from agon_project.constants import DEFAULT_BOARD_STR

from agon_project.model.game_model import GameModel
import io
import sys


def test_load_game_valid_file():
    # create a valid file path
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
        
    # Create a dummy valid game file
    with open("./agon_project/saves/test_open_valid_file.txt", "w") as f:
        f.write("X\n" + DEFAULT_BOARD_STR + "\n")
    valid_file_path = "./agon_project/saves/test_open_valid_file.txt"
    
    # Act
    game = GameModel.load_game_from_file(valid_file_path)
    
    # Assert
    assert game is not None
    assert isinstance(game, GameModel)

def test_empty_file_path():
    # Act
    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file("")
    assert excinfo.value.code == 0

def test_bad_current_player():
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
    with open("./agon_project/saves/test_invalid_current_player.txt", "w") as f:
        f.write("Z\n" + DEFAULT_BOARD_STR + "\n")
    invalid_file_path = "./agon_project/saves/test_invalid_current_player.txt"

    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(invalid_file_path)

    assert excinfo.value.code == 0

def test_invalid_number_of_lines():
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
    with open("./agon_project/saves/test_invalid_number_of_lines.txt", "w") as f:
        f.write("X" + DEFAULT_BOARD_STR)
    invalid_file_path = "./agon_project/saves/test_invalid_number_of_lines.txt"

    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(invalid_file_path)

    assert excinfo.value.code == 0

def test_load_game_invalid_file():
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
    invalid_file_path = "./agon_project/saves/non_existent_file.txt"
    
    # Act
    
    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(invalid_file_path)
    assert excinfo.value.code == 0

def test_load_game_corrupted_file():
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
    with open("./agon_project/saves/test_open_valid_file.txt", "w") as f:
        f.write("A\nJOPIJAIOJSIUHFFFF\n")
    # Arrange
    corrupted_file_path = "./agon/agon_project/saves/corrupted_file.txt"
    
    
    # Assert
    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(corrupted_file_path)
    assert excinfo.value.code == 0

def test_load_game_invalid_number_of_pieces():
    if not os.path.exists("./agon_project/saves"):
        os.makedirs("./agon_project/saves")
    with open("./agon_project/saves/test_invalid_guard_nb.txt", "w") as f:
        # There are 7 Os instead of 6
        f.write("O\n#####_X__O_####O_____X###__O_____##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####")
    corrupted_file_path_1 = "./agon_project/saves/test_invalid_guard_nb.txt"
        
    # Capture stderr
    captured_stderr = io.StringIO()
    sys.stderr = captured_stderr

    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(corrupted_file_path_1)

    # Reset stderr
    sys.stderr = sys.__stderr__

    assert excinfo.value.code == 0
    assert "Error: An unexpected error occurredwhile initializing the game: Invalid number of guards in board string" in captured_stderr.getvalue()

    # We do the same but with Xs instead
    with open("./agon_project/saves/test_invalid_guard_nb_2.txt", "w") as f:
        # There are 7 Xs instead of 6
        f.write("X\n#####_X__O_####O_____X###__X_____##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####")
    corrupted_file_path_2 = "./agon_project/saves/test_invalid_guard_nb_2.txt"
    # Capture stderr
    captured_stderr = io.StringIO()
    sys.stderr = captured_stderr

    with pytest.raises(SystemExit) as excinfo:
        GameModel.load_game_from_file(corrupted_file_path_2)

    # Reset stderr
    sys.stderr = sys.__stderr__

    assert excinfo.value.code == 0
    assert "Error: An unexpected error occurredwhile initializing the game: Invalid number of guards in board string" in captured_stderr.getvalue()

def teardown_module(module):
    files_to_remove = [
        "./agon_project/saves/test_open_valid_file.txt",
        "./agon_project/saves/non_existent_file.txt",
        "./agon_project/saves/corrupted_file.txt",
        "./agon_project/saves/test_invalid_guard_nb_1.txt"
        "./agon_project/saves/test_invalid_guard_nb_2.txt"

    ]
    for file_path in files_to_remove:
        if os.path.exists(file_path):
            os.remove(file_path)
