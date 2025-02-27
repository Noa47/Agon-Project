import argparse

from agon_project import __version__
from agon_project.vue.view_cli import CliTest, AgonCLI
from agon_project.controller.game_controller import GameController
from agon_project.model.GameModel import make_default_model

class Agon:
    
    def __init__(self):
        """
        Starting point of the program.
        """
        self.parser = argparse.ArgumentParser(description="Agon     Game CLI")
        self.parser.add_argument('-g', '--gui', action='store_true', help="Display the GUI version of the game")
        self.parser.add_argument('--save-file', type=str, help="Save file to load the game from")
        self.parser.add_argument('-V', '--version', action='store_true', help="Display the version of the game")
        self.parser.add_argument('-v', '--verbose', action='store_true', help="Enable verbose mode")
        self.parser.add_argument('-d', '--debug', action='store_true', help="Enable debug mode")
        self.parser.add_argument('-b', '--blitz', action='store_true', help="Enable blitz mode")
        self.parser.add_argument('-t', '--time', type=int, help="Duration for blitz mode in minutes")
        self.parser.add_argument('-c', '--contest',type=str, help="Load game from contest")
        self.parser.add_argument('-a', '--ia', action='store_true', help="Enable IA mode")

    def start_game(self, args):
        print("Starting the game...")
        if args.gui:
            print("GUI mode starting...")
        if args.version:
            print("Agon version:", __version__)
        if args.debug:
            print("Debug mode enabled")
        if args.blitz:
            print("Blitz mode enabled")
            if args.time:
                print(f"Blitz mode duration: {args.time} minutes")
        if args.contest:
            print(f"Loading game from {args.contest}...")
        if args.ia:
            print("IA mode enabled")
        if args.save_file:
            print(f"Save file: {args.save_file}")
        if args.verbose:
            print("Verbose mode enabled")
    

    def run(self):
        args = self.parser.parse_args()

        self.start_game(args)

def main():
    agon = Agon()
    agon.run()
    CliTest()

def test_game():
    model = make_default_model()
    view = AgonCLI(6) # why did you put 6 in the test
    controller = GameController(model, view)
    controller.start_game()

test_game()