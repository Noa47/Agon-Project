import pytest
import os
from agon_project.constants import DEFAULT_BOARD_STR

from agon_project.model.game_model import GameModel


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


def teardown_module(module):
    files_to_remove = [
        "./agon_project/saves/test_open_valid_file.txt",
        "./agon_project/saves/non_existent_file.txt",
        "./agon_project/saves/corrupted_file.txt",
    ]
    for file_path in files_to_remove:
        if os.path.exists(file_path):
            os.remove(file_path)
