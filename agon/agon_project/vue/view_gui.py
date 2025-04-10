"""This module provides the graphic application based implementation of the game view
for the MVC architecture of the Agon game"""
#pylint: disable=wrong-import-position, no-member, c-extension-no-member
import math
import os
from pathlib import Path
import gi
import cairo
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
from agon_project import __version__
from agon_project.constants import DEFAULT_BOARD_STR, WALL

BOARD_SIZE = 11  # Defines the size of the board matrix (should not be changed)
HEX_SIZE_RATIO = 1.8
HEX_HEIGHT_FACTOR = math.sqrt(3)
HEX_ROW_OFFSET = 0.9

class Hexagon:
    """
    Represents an hexagon on the game board.

    :param row: Row in the board matrix.
    :type row: int
    :param col: Column in the board matrix.
    :type col: int
    :param value: Value of the cell ('#', 'X', 'O', 'Q', 'q').
    :type value: str
    """
    def __init__(self, row, col, value):
        self.row = row
        self.col = col
        self.value = value
        self.is_playable = value != WALL

    def coordinate(self):
        """
        Converts board coordinates to notation expected by the game_controller like "a1", "b2", etc.
        GUI board coordinates is a tuple of integer (row, col)

        :raises ValueError: If the hexagon is not playable

        :return: Notation string
        :rtype: str
        """
        if self.is_playable:
            letter = chr(75 - self.row).lower()  # 75 correspond à 'K' en ASCII
            return f"{letter}{self.col + 1}"
        raise ValueError("Must be a playable hexagon")

    def __information__(self):
        return f"Hexagon(row={self.row}, col={self.col}, value='{self.value}')"

class GameBoard(Gtk.DrawingArea):
    """
    This class represents the hexagonal grid for the game board.
    It handles the drawing of the board, mouse events, and interaction logic.

    :param win: Reference to the main window
    :type win: ViewGUI
    """
    def __init__(self, win : 'ViewGUI'):
        super().__init__()
        self.win = win
        self.board_string = DEFAULT_BOARD_STR
        self.game_matrix = self.create_game_matrix()
        self.hovered_hexagon = None
        self.first_click_position = None
        self.move_str = None

        self.connect("draw", self.on_draw)
        self.connect("motion-notify-event", self.on_mouse_move)
        self.connect("button-press-event", self.on_mouse_click)
        self.set_events(Gdk.EventMask.POINTER_MOTION_MASK | Gdk.EventMask.BUTTON_PRESS_MASK)

    def create_game_matrix(self):
        """
        Creates a matrix of Hexagon objects from the board string.

        :return: 2D list of Hexagon objects.
        :rtype: list[list[Hexagon]]
        """
        return [
            [Hexagon(row, col,
                     self.board_string[row * BOARD_SIZE + col]) for col in range(BOARD_SIZE)]
            for row in range(BOARD_SIZE)
        ]

    @staticmethod
    def draw_hexagon(cai, x, y, size, angle, fill_color):
        """
        Model to draw one hexagon on the board.

        :param cai: Cairo context for drawing
        :type cai: cairo.Context
        :param x: X-coordinate of the hexagon center
        :type x: float
        :param y: Y-coordinate of the hexagon center
        :type y: float
        :param size: Size of the hexagon
        :type size: float
        :param angle: Rotation angle of the hexagon
        :type angle: float
        :param fill_color: RGB color tuple for filling the hexagon
        :type fill_color: tuple(float, float, float)
        """
        cai.save()
        cai.translate(x, y)
        cai.rotate(math.radians(angle))
        cai.set_source_rgb(*fill_color)
        cai.move_to(size, 0)
        for i in range(1, 7):
            angle_rad = math.radians(i * 60)
            cai.line_to(size * math.cos(angle_rad), size * math.sin(angle_rad))
        cai.close_path()
        cai.fill_preserve()
        cai.set_source_rgb(0, 0, 0)
        cai.set_line_width(size * 0.05)
        cai.stroke()
        cai.restore()

    def draw_image(self, cai, x, y, radius, special):
        """
        Draws an image representing a piece state or the middle of the board.

        :param cai: Cairo context for drawing
        :type cai: cairo.Context
        :param x: X-coordinate of the circle center
        :type x: float
        :param y: Y-coordinate of the circle center
        :type y: float
        :param radius: Radius of the circle
        :type radius: float
        :param special: Indicates if the image is for a queen (1) or the middle of the board (0)
        :type special: int
        """
        if special == 1:
            image_path = self.win.found_file("assets/crown.png")
            target_width = radius * 2
        else:
            image_path = self.win.found_file("assets/star.png")
            target_width = radius * 2.5

        original_surface = cairo.ImageSurface.create_from_png(image_path)

        scale_factor = target_width / original_surface.get_width()
        target_height = original_surface.get_height() * scale_factor

        scaled_surface = cairo.ImageSurface(
            cairo.FORMAT_ARGB32,
            int(target_width),
            int(target_height) )

        cr_scale = cairo.Context(scaled_surface)
        cr_scale.scale(scale_factor, scale_factor)
        cr_scale.set_source_surface(original_surface, 0, 0)
        cr_scale.paint()

        image_x = x - target_width / 2
        image_y = y - target_height / 2
        cai.set_source_surface(scaled_surface, image_x, image_y)
        cai.paint()

    @staticmethod
    def draw_circle(cai, x, y, radius, color):
        """
        Draws a circle representing a game piece.

        :param cai: Cairo context for drawing
        :type cai: cairo.Context
        :param x: X-coordinate of the circle center
        :type x: float
        :param y: Y-coordinate of the circle center
        :type y: float
        :param radius: Radius of the circle
        :type radius: float
        :param color: RGB color tuple of the circle
        :type color: tuple(float, float, float)
        """
        cai.save()
        cai.set_source_rgb(*color)
        cai.arc(x, y, radius, 0, 2 * math.pi)
        cai.fill_preserve()
        cai.set_source_rgb(0, 0, 0)
        cai.set_line_width(radius * 0.2)
        cai.stroke()
        cai.restore()

    @staticmethod
    def hex_distance(q1, r1, q2, r2):
        """
        Computes the distance between two hexes
        """
        return (abs(q1 - q2) + abs(r1 - r2) + abs((q1 + r1) - (q2 + r2))) // 2

    def on_draw(self, _, cai):
        """
        Handles the drawing of the game board.

        :param cai: Cairo context for drawing
        :type cai: cairo.Context
        """
        width = self.get_allocated_width()
        height = self.get_allocated_height()
        hex_size = width / (BOARD_SIZE * HEX_SIZE_RATIO * 1.1)
        hex_width = hex_size * HEX_SIZE_RATIO
        hex_height = hex_size * HEX_HEIGHT_FACTOR

        center_row = BOARD_SIZE // 2
        center_col = BOARD_SIZE // 2

        # Stockage des positions pour les coordonnées
        row_positions = {}
        col_positions = {}

        # Dessin des hexagones (code existant)
        for row_idx, row in enumerate(self.game_matrix):
            if not (playable_hexagons := [h for h in row if h.is_playable]):
                continue

            y_offset = (height / 8) + row_idx * hex_height * HEX_ROW_OFFSET
            x_offset = (width / 1.85) - (len(playable_hexagons) * hex_width / 2)

            # Stockage des positions pour cette rangée
            row_positions[row_idx] = (x_offset, y_offset, len(playable_hexagons))

            for hexagon in playable_hexagons:
                x = x_offset + playable_hexagons.index(hexagon) * hex_width
                y = y_offset

                # Stockage des positions des colonnes (pour la première rangée)
                if row_idx == 0:
                    col_positions[hexagon.col] = x

                # Code existant pour dessiner les hexagones
                distance = self.hex_distance(center_col, center_row, hexagon.col, hexagon.row)

                if distance == 0:
                    fill_color = (204/255, 102/255, 0/255)
                elif distance%2 == 0:
                    fill_color = (255/255, 165/255, 0/255)
                else:
                    fill_color = (241/255, 220/255, 130/255)

                if self.hovered_hexagon == (hexagon.row, hexagon.col):
                    fill_color = tuple(min(c + 0.3, 1.0) for c in fill_color)

                self.draw_hexagon(cai, x, y, hex_size, 30, fill_color)
                if distance == 0:
                    self.draw_image(cai, x, y, hex_size * 0.4, 0)

                if hexagon.value == "O":
                    self.draw_circle(cai, x, y, hex_size * 0.4, (1, 1, 1))
                elif hexagon.value == "Q":
                    self.draw_circle(cai, x, y, hex_size * 0.4, (1, 1, 1))
                    self.draw_image(cai, x, y, hex_size * 0.4, 1)
                elif hexagon.value == "X":
                    self.draw_circle(cai, x, y, hex_size * 0.4, (0, 0, 0))
                elif hexagon.value == "q":
                    self.draw_circle(cai, x, y, hex_size * 0.4, (0, 0, 0))
                    self.draw_image(cai, x, y, hex_size * 0.4, 1)

        # Dessin des coordonnées des rangées (lettres)
        cai.set_source_rgb(1, 1, 1)  # Couleur blanche pour la lisibilité
        cai.select_font_face("Sans", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        cai.set_font_size(hex_size * 0.6)  # Taille pour meilleure visibilité

        for row_idx, (x_offset, y_offset, length) in row_positions.items():
            letter = chr(75 - row_idx)  # 75 correspond à 'K' en ASCII
            # Lettre à gauche, plus éloignée du plateau
            cai.move_to(x_offset - hex_size * 1.8, y_offset + hex_size * 0.4)
            cai.show_text(letter)

            # Numéros seulement pour les rangées E à A (indices 6 à 10)
            if row_idx >= 6:
                row_num = 11 - (row_idx - 6)  # Numéros de 11 à 7
                cai.move_to(x_offset + length * hex_width + hex_size * 0, y_offset + hex_size * 0.4)
                cai.show_text(str(row_num))

        # Ajout des chiffres 1 à 6 en bas du plateau
        if row_positions and col_positions:
            # Trouver la position Y la plus basse + marge
            bottom_row_idx = max(row_positions.keys())
            _, bottom_y, _ = row_positions[bottom_row_idx]
            bottom_y += hex_height * 1.0

            num_shown = 0

            # Afficher les chiffres 1 à 6 en bas
            for col_idx, x_pos in sorted(col_positions.items()):
                # Seulement afficher pour les 6 premières rangées qui contiennent des cases jouables
                if num_shown < 6 and col_idx < BOARD_SIZE:
                    playable_in_col = any(hexagon.is_playable for row in self.game_matrix for hexagon in [row[col_idx]])
                    if playable_in_col:
                        num_shown += 1
                        cai.move_to(x_pos, bottom_y)
                        cai.show_text(str(num_shown))

    def on_mouse_move(self, _, event):
        """
        Handles mouse movement over the hexagonal grid and detects which hexagon is being hovered.

        :param event: The event containing the mouse position.
        :type event: Gdk.EventMotion
        """
        width = self.get_allocated_width()
        height = self.get_allocated_height()
        hex_size = width / (BOARD_SIZE * HEX_SIZE_RATIO * 1.1)
        hex_width = hex_size * HEX_SIZE_RATIO
        hex_height = hex_size * HEX_HEIGHT_FACTOR

        hovered_hexagon = None
        for row_idx, row in enumerate(self.game_matrix):
            if not (playable_hexagons := [hexagon for hexagon in row if hexagon.is_playable]):
                continue
            y_offset = (height / 8) + row_idx * hex_height * HEX_ROW_OFFSET
            x_offset = (width / 1.85) - (len(playable_hexagons) * hex_width / 2)

            for hexagon in playable_hexagons:
                x = x_offset + playable_hexagons.index(hexagon) * hex_width
                y = y_offset

                dx = event.x - x
                dy = event.y - y
                if math.hypot(dx, dy) <= hex_size:
                    hovered_hexagon = (hexagon.row, hexagon.col)
                    break

        if hovered_hexagon != self.hovered_hexagon:
            self.hovered_hexagon = hovered_hexagon
            self.queue_draw()

    def on_mouse_click(self, _, event):
        """
        Handles mouse click events on the hexagonal grid.
        Detects the clicked hexagon and manages piece selection and movement.

        - First click selects a piece (if it's a valid piece).
        - Second click attempts to move the selected piece to a new position.
        - If a different piece is clicked instead of an empty space,
            selection updates to the new piece.

        :param event: The event containing the mouse click data.
        :type event: Gdk.EventButton
        """
        if not self.win.controller.game_model.is_game_over():
            if event.button == 1 and self.hovered_hexagon:
                row, col = self.hovered_hexagon
                hexagon = self.game_matrix[row][col]

                if self.first_click_position is None:
                    if hexagon.value in set(["O", "Q", "X", "q"]):
                        self.first_click_position = (row, col)
                        print(f"Premier clic sur : {hexagon.coordinate()}")
                        print(hexagon.__information__())
                elif hexagon.value in set(["O", "Q", "X", "q"]):
                    self.first_click_position = (row, col)
                    print(f"Premier clic sur : {hexagon.coordinate()}")
                    print(hexagon.__information__())
                else:
                    start_hex = (self.game_matrix[self.first_click_position[0]]
                        [self.first_click_position[1]])
                    end_hex = hexagon
                    self.move_str = f"{start_hex.coordinate()} {end_hex.coordinate()}"
                    self.win.controller.handle_move(self.move_str)
                    self.first_click_position = None

    def display_board(self, new_board_string):
        """
        Updates the board display with a new board string.

        :param new_board_string: The updated board state as a string
        :type new_board_string: str
        """
        self.board_string = new_board_string
        self.game_matrix = self.create_game_matrix()
        self.queue_draw()

class ViewGUI(Gtk.Window):
    """
    Main application window for the game. It sets up the graphical interface.
    This class initializes the window, creates the layout, and integrates the ViewGUI component.
    """
    def __init__(self):
        super().__init__(title="Agone")
        self.controller = None
        self.set_default_size(1280, 720)
        self.set_size_request(1280, 720)
        self.set_resizable(False)

        main_grid = Gtk.Grid()
        self.add(main_grid)

        self.left_panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.right_panel1 = Gtk.Notebook()
        self.right_panel2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.right_panel3 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        self.add_tabs_to_right_panel1()
        self.setup_right_panel2()
        self.setup_right_panel3()

        self.hex_grid = GameBoard(self)
        self.left_panel.pack_start(self.hex_grid, True, True, 0)

        css_path = self.found_file("style.css")
        style_provider = Gtk.CssProvider()
        style_provider.load_from_path(css_path)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        main_grid.get_style_context().add_class("main-grid")
        self.left_panel.get_style_context().add_class("left-panel")
        self.right_panel1.get_style_context().add_class("right-panel1")
        self.right_panel2.get_style_context().add_class("right-panel2")
        self.right_panel3.get_style_context().add_class("right-panel3")

        main_grid.attach(self.left_panel, 0, 0, 1, 3)
        main_grid.attach(self.right_panel1, 1, 0, 1, 1)
        main_grid.attach(self.right_panel2, 1, 1, 1, 1)
        main_grid.attach(self.right_panel3, 1, 2, 1, 1)

    def add_tabs_to_right_panel1(self):
        """
        Adds tabs to right_panel1 dynamically based on predefined tab configurations.
        """
        tabs = [
            {"label": "File", "content_adder": self.add_file_menu},
            {"label": "Game", "content_adder": self.add_game_menu},
            {"label": "About", "content_adder": self.add_about_menu},
        ]

        for tab in tabs:
            tab_label = Gtk.Label(label=tab["label"])
            tab_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
            tab["content_adder"](tab_box)
            self.right_panel1.append_page(tab_box, tab_label)

    def setup_right_panel2(self):
        """
        Sets up the scrollable panel for move history
        """
        self.message_label = Gtk.TextView(
            editable=False,
            wrap_mode=Gtk.WrapMode.WORD,
            justification=Gtk.Justification.CENTER
        )

        label_text = self.message_label.get_buffer()
        label_text.set_text("\n\nBienvenue dans Agone !")

        scroll_window = Gtk.ScrolledWindow()
        scroll_window.set_policy(Gtk.PolicyType.AUTOMATIC, Gtk.PolicyType.AUTOMATIC)
        scroll_window.set_size_request(300, 100)
        scroll_window.add(self.message_label)

        self.right_panel2.pack_start(scroll_window, True, True, 10)

    def setup_right_panel3(self):
        """Defines the right panel for displaying game state and player turn."""

        self.game_state_label = Gtk.Label(label="Game Active")
        self.right_panel3.pack_start(self.game_state_label, True, True, 10)
        self.current_player_label = Gtk.Label(label="WHITE Player Turn")
        self.right_panel3.pack_start(self.current_player_label, True, True, 10)

    def add_buttons_to_container(self, container, buttons):
        """
        Adds a list of buttons to a given container.

        :param container: The container to which buttons will be added.
        :type container: Gtk.Box
        :param buttons: A list of button labels.
        :type buttons: list[str]
        """
        button_actions = {
            "New Game": self.on_new_game,
            "Load Game": self.on_load_game,
            "Save Game": self.on_save_game,
            "Quit": self.on_quit_game,
            "Help": self.on_display_help,
            "Settings": self.on_display_settings,
            "Hint": self.on_display_hint,
            "Undo": self.on_undo_move,
            "Redo": self.on_redo_move,
            "Version": self.on_display_version,
            "Authors": self.on_display_authors,
        }

        for label in buttons:
            button = Gtk.Button(label=label)
            button.get_style_context().add_class("notebook-button")
            if label in button_actions:
                button.connect("clicked", button_actions[label])
            container.pack_start(button, False, False, 5)

    def add_file_menu(self, container):
        """
        Adds the File menu content to the given container.
        """
        buttons = ["New Game", "Load Game", "Save Game", "Quit", "Help", "Settings"]
        self.add_buttons_to_container(container, buttons)

    def add_game_menu(self, container):
        """
        Adds the Game menu content to the given container.
        """
        buttons = ["Hint", "Undo", "Redo"]
        self.add_buttons_to_container(container, buttons)

    def add_about_menu(self, container):
        """
        Adds the About menu content to the given container.
        """
        buttons = ["Version", "Authors"]
        self.add_buttons_to_container(container, buttons)

    def update_message(self, message):
        """
        Updates the message label on the right panel to display game-related information.

        :param message: The text message to display.
        :type message: str
        """
        label_text = self.message_label.get_buffer()
        label_text.set_text(message)

    def update_game_state(self, message):
        """
        Updates the message label on the right panel to display information
        about the state of the game.

        :param message: The text message to display.
        :type message: str
        """
        self.game_state_label.set_text(message)

    def update_turn_display(self, message):
        """
        Updates the message label on the right panel to display player turn information.

        :param message: The text message to display.
        :type message: str
        """
        self.current_player_label.set_text(message)

    def on_new_game(self, _):
        """
        Starts a new game by calling the controller's new_game method.
        """
        if self.controller:
            self.controller.restart_game()

    def on_load_game(self, _):
        """
        Loads a game by calling the controller's load_game method.
        """
        if self.controller:
            self.controller.load_game()

    def on_save_game(self, _):
        """
        Saves the current game state by calling the controller's save_game method.
        """
        if self.controller:
            self.controller.save_game()

    def on_quit_game(self, _):
        """
        Displays a confirmation dialog before quitting the game.
        If the user chooses to save, it calls the save_game method.
        If the user chooses not to save, it quits the application without saving.
        """
        self.controller.quit_game()
        Gtk.main_quit()

    def on_display_help(self, _):
        """
        Displays a dialog with game instructions.
        """
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            message_format="Instructions pour jouer à Agone :\n\n"
                "- Cliquez sur une pièce pour la sélectionner.\n"
                "- Cliquez sur une case vide pour déplacer la pièce sélectionnée.\n"
                "- Utilisez les commandes Undo et Redo pour annuler ou refaire des mouvements.\n"
                "- Le but est de contrôler le centre du plateau.\n"
                "- Le joueur qui contrôle le centre en premier gagne la partie.\n\n"
                "Bon jeu !"
        )
        dialog.run()
        dialog.destroy()

    def on_display_settings(self, _):
        """
        Displays a dialog to modify the settings of the game.
        It allow the user to change parameters from the .checkersrc file.
        """
        config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".checkersrc")

        verbose_value = False
        debug_value = False

        try:
            with open(config_path, 'r', encoding='utf-8') as file:
                for line in file:
                    if line.strip().startswith('verbose ='):
                        verbose_value = line.split('=')[1].strip().upper() == 'TRUE'
                    elif line.strip().startswith('debug ='):
                        debug_value = line.split('=')[1].strip().upper() == 'TRUE'
        except OSError as e:
            print(f"Erreur lors de la lecture du fichier .checkersrc: {e}")

        dialog = Gtk.Dialog(
            title="Paramètres",
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            buttons=(
                Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
                Gtk.STOCK_OK, Gtk.ResponseType.OK
            )
        )

        verbose_check = Gtk.CheckButton(label="Verbose")
        verbose_check.set_active(verbose_value)

        debug_check = Gtk.CheckButton(label="Debug")
        debug_check.set_active(debug_value)

        content_area = dialog.get_content_area()
        content_area.add(verbose_check)
        content_area.add(debug_check)
        content_area.set_spacing(10)
        content_area.set_border_width(10)
        dialog.show_all()

        response = dialog.run()
        if response == Gtk.ResponseType.OK:
            new_verbose = verbose_check.get_active()
            new_debug = debug_check.get_active()

            try:
                with open(config_path, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                for i, line in enumerate(lines):
                    if line.strip().startswith('verbose ='):
                        lines[i] = f"verbose = {str(new_verbose).capitalize()}\n"
                    elif line.strip().startswith('debug ='):
                        lines[i] = f"debug = {str(new_debug).capitalize()}\n"

                with open(config_path, 'w', encoding='utf-8') as file:
                    file.writelines(lines)

                self.update_message("Paramètres mis à jour avec succès!")

            except OSError as e:
                error_dialog = Gtk.MessageDialog(
                    parent=self,
                    flags=Gtk.DialogFlags.MODAL,
                    type=Gtk.MessageType.ERROR,
                    buttons=Gtk.ButtonsType.OK,
                    message_format=f"Erreur lors de la mise à jour des paramètres: {e}"
                )
                error_dialog.run()
                error_dialog.destroy()

        dialog.destroy()

    def on_display_hint(self, _):
        """
        Asks the controller to fetch a hint from the model
        """
        if self.controller:
            self.controller.get_hint()

    def on_undo_move(self, _):
        """
        Asks the controller to undo the last move
        """
        if self.controller:
            self.controller.undo_move()

    def on_redo_move(self, _):
        """
        Asks the controller to redo the last undone move
        """
        if self.controller:
            self.controller.redo_move()

    def on_display_version(self, _):
        """
        Displays a dialog with the project version.
        """
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            message_format=f"Version du projet : {__version__}"
        )
        dialog.run()
        dialog.destroy()

    def on_display_authors(self, _):
        """
        Displays a dialog with the project authors.
        """
        authors = [
            "PARIS Noa",
            "MOLZA Jeremy",
            "LY Duc Huy",
            "CAPEL Maxime",
            "KADIONIK Sacha"
        ]
        authors_text = "\n".join(authors)

        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            message_format=f"Auteurs du projet :\n\n{authors_text}"
        )
        dialog.run()
        dialog.destroy()

    @staticmethod
    def found_file(path):
        """
        Returns the absolute filepath from the file passed as parameter
        """
        base_dir = Path(__file__).parent.resolve()
        return os.path.join(base_dir, path)

    def get_file_path(self):
        """
        Opens a file chooser dialog and returns the selected file path.
        If the dialog is closed or canceled, returns None.
        """
        dialog = Gtk.FileChooserDialog(
            title="Select a File",
            parent=self,
            action=Gtk.FileChooserAction.OPEN,
        )
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_OPEN, Gtk.ResponseType.OK
        )

        response = dialog.run()
        file_path = None
        if response == Gtk.ResponseType.OK:
            file_path = dialog.get_filename()
        elif response == Gtk.ResponseType.CANCEL:
            print("File selection canceled.")  # Optionnel : log pour débogage
        dialog.destroy()
        return file_path

    def get_file_name(self, default=None):
        """
        Opens a file chooser dialog and returns the selected file name.
        If the dialog is closed or canceled, returns None.
        """
        dialog = Gtk.FileChooserDialog(
            title="Select a File",
            parent=self,
            action=Gtk.FileChooserAction.SAVE,
        )
        dialog.add_buttons(
            Gtk.STOCK_CANCEL, Gtk.ResponseType.CANCEL,
            Gtk.STOCK_SAVE, Gtk.ResponseType.OK
        )

        if default:
            dialog.set_current_name(default)

        response = dialog.run()
        file_name = None
        if response == Gtk.ResponseType.OK:
            file_name = dialog.get_filename()
        elif response == Gtk.ResponseType.CANCEL:
            print("File selection canceled.")
        dialog.destroy()
        return file_name

    def get_confirmation(self, message):
        """
        Opens a confirmation dialog to ask if the user wants to proceed with an action.

        :param message: The description of the action waiting for confirmation.
        :type message: str
        :return: True if the user confirms, False otherwise.
        :rtype: bool
        """
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.QUESTION,
            buttons=Gtk.ButtonsType.YES_NO,
            message_format=message
        )
        response = dialog.run()
        dialog.destroy()
        return response == Gtk.ResponseType.YES

    def display_message(self, message):
        """
        Displays a message in the game window.

        :param message: The message to display
        :type message: str
        """
        message_splitted = [p.strip() for p in message.split('\n')]
        msg_turn_length = 2
        if len(message_splitted) == msg_turn_length:
            self.update_message(message_splitted[0])
            self.update_turn_display(message_splitted[1])
        else: self.update_message(message)
        print(message)

    def display_current_player(self, message):
        """
        Displays the current player in the game window."""
        match message:
            case "X":
                player = "BLACK"
            case "O":
                player = "WHITE"
            case _:
                player = "INVALID_PLAYER"
        self.display_message("\n" + player + " player turn")

    def display_history(self, history):
        """
        Uses the history of moves to update the message in the game window.
        :param history: List of moves played
        :type history: list[str]
        """
        history_text = ("\n".join(f"Turn {i + 1}: {move}" for i, move in enumerate(history))
                        if history
                        else "No moves played yet.")

        self.update_message(history_text)

    def display_board(self, new_board_string):
        """
        Updates the board display with a new board string.

        :param new_board_string: The updated board state as a string
        :type new_board_string: str
        """
        self.hex_grid.display_board(new_board_string)
