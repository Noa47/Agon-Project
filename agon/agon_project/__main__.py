"""Main module of the Agon program. This module parses the command line arguments, and sets up
the game accordingly."""
#pylint: disable=wrong-import-position, magic-value-comparison, no-member
import argparse
import configparser
import gettext
import os
import gi
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, GLib
from agon_project import __version__
from agon_project.vue.view_cli import ViewCLI
from agon_project.vue.view_gui import ViewGUI
from agon_project.controller.game_controller import GameController
from agon_project.model.game_model import GameModel
from agon_project.model.game_model_blitz import GameModelBlitz

gettext.bindtextdomain('agon', '/agon_project/locales')
gettext.textdomain('agon')
# el = gettext.translation('main', localedir='agon_project/locales', languages=['fr'])
# el.install()
# _ = el.gettext
_ = gettext.gettext

def load_config(filename=".checkersrc"):
    """Reads the default config from the .checkersrc file if it exists"""
    config = configparser.ConfigParser()
    config_path = os.path.join(os.path.dirname(__file__), filename)
    if os.path.exists(config_path):
        config.read(config_path)
    return config['Default'] if 'Default' in config else {}

class Agon:
    """
    Starting point of the program.
    """
    def __init__(self):
        defaults = load_config()
        self.parser = argparse.ArgumentParser(description="Agon     Game CLI", add_help=False)

        options_group = self.parser.add_argument_group("[OPTIONS]")
        options_group.add_argument('-h', '--help',
            action='help', help="Display this help message and exit")
        options_group.add_argument('-g', '--gui',
            action='store_true', help="Display the GUI version of the game")
        options_group.add_argument('-g_test', '--gui_test',
            action='store_true', help="Display the GUI with auto close in 1s")
        options_group.add_argument('-V', '--version',
            action='store_true', help="Display the version of the game")
        options_group.add_argument('-v', '--verbose',
            action='store_true', help="Enable verbose mode (not implemented)")
        options_group.add_argument('-d', '--debug',
            action='store_true', help="Enable debug mode (not implemented)")
        options_group.add_argument('-b', '--blitz',
            action='store_true', help="Enable blitz mode",
            default=defaults.get('blitz',False).lower() == 'true')
        options_group.add_argument('-t', '--time',
            type=float, help="Duration for blitz mode in minutes")
        options_group.add_argument('-c', '--contest',
            type=str, help="Load game from contest")
        options_group.add_argument('-a', '--ai',
            action='store_true', help="Enable AI mode (not implemented)",
            default=defaults.get('ai',None).lower() != 'none')

        self.parser.add_argument('FILENAME',
            nargs='?', default=None, type=str, help="Save file to load the game from")

    @staticmethod
    def start_game(args):
        """Sets up the game according to the arguments"""
        print(_("Starting the game..."))
        if args.version:
            print(_("Agon version:"), __version__)
            return
        if args.debug:
            print(_("Debug mode not implemented yet"))
        if args.verbose:
            print(_("Verbose mode not implemented yet"))
        if args.blitz:
            print(_("Blitz mode enabled"))
            if args.time:
                print(_("Blitz mode duration: {time} minutes").format(time=args.time))
            test_game_blitz( args.time)
        if args.time:
            print(_("Warning: --time must be used with --blitz! Timer ignored."))
        save_file = ""
        if args.contest:
            print(_("Loading game from {contest}...").format(contest=args.contest))
            print(_("Warning: Contest mode is currently not implemented!"))
            save_file = args.contest
        if args.ai:
            print(_("AI mode enabled"))
            print(_("Warning: AI mode is currently not implemented!"))
        if args.FILENAME:
            print(_("Loading game from {save}").format(save=args.FILENAME))
            save_file = args.FILENAME

        if args.gui:
            game_gui()
        elif args.gui_test:
            game_gui(True)
        else :
            game_cli(save_file)

    def run(self):
        """Parse arguments and starts the game."""
        args = self.parser.parse_args()
        self.start_game(args)

def main():
    """Strating point of the program."""
    agon = Agon()
    agon.run()

def game_cli(save_file: str):
    """Starts the game on the terminal"""
    model: GameModel
    model= GameModel.load_game_from_file(save_file) if save_file else GameModel.make_default_model()
    view = ViewCLI()
    controller = GameController(model, view)
    controller.start_game()

def game_gui(auto_close=False):
    """Starts the game and setups the graphic user interface"""
    model: GameModel
    model = GameModel.make_default_model()
    view = ViewGUI()
    controller = GameController(model, view)
    view.controller = controller
    view.connect("destroy", Gtk.main_quit)
    view.show_all()
    if auto_close:
        GLib.timeout_add(1000, view.destroy)
    Gtk.main()

def test_game_blitz(time_constraint_minutes : int = 10):
    """EXPERIMENTAL: Starts the game in blitz mode."""
    model = GameModelBlitz.make_default_model(time_constraint_minutes * 60)
    view = ViewCLI()
    controller = GameController(model, view)
    controller.start_game()
