import pytest
import os

from agon_project.model.game_model import GameModel

print(os.getcwd())
GameModel.load_game_from_file("./agon/agon_project/saves/20250320_075809.txt")