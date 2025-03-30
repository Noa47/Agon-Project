import argparse
import configparser
import gi
import os
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
from agon_project import __version__
from agon_project.vue.view_cli import AgonCLI
from agon_project.vue.view_gui import HexagonGrid, MainWindow
from agon_project.controller.game_controller import GameController
from agon_project.model.game_model import GameModel

def load_config(filename=".checkersrc"):
    config = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), filename)
    if os.path.exists(config_path):
        config.read(config_path)
    return config['Default'] if 'Default' in config else {}

class Agon:

    def __init__(self):
        """
        Starting point of the program.
        """
        defaults = load_config()
        self.parser = argparse.ArgumentParser(description="Agon     Game CLI")
        self.parser.add_argument('-g', '--gui', action='store_true', help="Display the GUI version of the game")
        self.parser.add_argument('--save-file', type=str, help="Save file to load the game from")
        self.parser.add_argument('-V', '--version', action='store_true', help="Display the version of the game")
        self.parser.add_argument('-v', '--verbose', action='store_true', help="Enable verbose mode")
        self.parser.add_argument('-d', '--debug', action='store_true', help="Enable debug mode")
        self.parser.add_argument('-b', '--blitz', action='store_true', help="Enable blitz mode",default=defaults.get('blitz',False).lower() == 'true')
        self.parser.add_argument('-t', '--time', type=float, help="Duration for blitz mode in minutes", default=int(defaults.get('time',30)))
        self.parser.add_argument('-c', '--contest',type=str, help="Load game from contest")
        self.parser.add_argument('-a', '--ia', action='store_true', help="Enable IA mode",default=defaults.get('ai',None).lower() != 'none')

    def start_game(self, args):
        print("Starting the game...")
        if args.gui:
            test_game_gui()
        elif args.version:
            print("Agon version:", __version__)
        elif args.debug:
            print("Debug mode enabled")
        elif args.blitz:
            print("Blitz mode enabled")
            if args.time:
                print(f"Blitz mode duration: {args.time} minutes")
                test_game_blitz( args.time)
            else:
                test_game_blitz()
        elif args.contest:
            print(f"Loading game from {args.contest}...")
            test_load_game_cli(args.contest)
        elif args.ia == True:
            print("IA mode enabled")
        elif args.save_file:
            print(f"Save file: {args.save_file}")
        elif args.verbose:
            print("Verbose mode enabled")
        else :
            test_game_cli()

    def run(self):
        args = self.parser.parse_args()
        self.start_game(args)

def main():
    agon = Agon()
    agon.run()

def test_game_cli():
    model = GameModel.make_default_model()
    view = AgonCLI()
    controller = GameController(model, view)
    controller.start_game_vanilla()

def test_game_gui():
    model = GameModel.make_default_model()
    win = MainWindow() 
    view = win.hex_grid
    controller = GameController(model, view)
    win.controller = controller
    win.connect("destroy", Gtk.main_quit)
    win.show_all()
    Gtk.main()

def test_load_game_cli(file):
    model = GameModel.load_game_from_file(file)
    view = AgonCLI(6) 
    controller = GameController(model, view)
    controller.start_game_vanilla()

def test_game_blitz(time_constraint_minutes : int):
    model = GameModel.make_default_model()
    view = AgonCLI()
    controller = GameController(model, view)
    controller.start_game_blitz(time_constraint_minutes)