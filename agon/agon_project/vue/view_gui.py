import gi
import math
import os
import cairo
from pathlib import Path
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
from agon_project import __version__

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
        self.is_playable = value != '#'

    def coordinate(self):
        """
        Converts board coordinates to notation expected by the game_controller like "a1", "b2", etc. 

        :param n: Tuple of board coordinates (row, col)
        :type n: tuple(int, int)
        :return: Notation string
        :rtype: str
        """
        if self.is_playable:
            letter = chr(75 - self.row).lower()  # 75 correspond à 'K' en ASCII
            return f"{letter}{self.col + 1}"
        raise ValueError("Must be a playable hexagon")
    
    def __information__(self):
        return f"Hexagon(row={self.row}, col={self.col}, value='{self.value}')"

class HexagonGrid(Gtk.DrawingArea):
    """
    This class represents the hexagonal grid for the game board.
    It handles the drawing of the board, mouse events, and interaction logic.
    
    :param win: Reference to the main window
    :type win: MainWindow
    """
    def __init__(self, win : 'MainWindow'):
        super().__init__()
        self.win = win
        self.board_string = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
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
            [Hexagon(row, col, self.board_string[row * BOARD_SIZE + col]) for col in range(BOARD_SIZE)]
            for row in range(BOARD_SIZE)
        ]

    def draw_hexagon(self, cr, x, y, size, angle, fill_color):
        """
        Model to draw one hexagon on the board.

        :param cr: Cairo context for drawing
        :type cr: cairo.Context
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
        cr.save()
        cr.translate(x, y)
        cr.rotate(math.radians(angle))
        cr.set_source_rgb(*fill_color)
        cr.move_to(size, 0)
        for i in range(1, 7):
            angle_rad = math.radians(i * 60)
            cr.line_to(size * math.cos(angle_rad), size * math.sin(angle_rad))
        cr.close_path()
        cr.fill_preserve()
        cr.set_source_rgb(0, 0, 0)
        cr.set_line_width(size * 0.05)
        cr.stroke()
        cr.restore()

    def draw_image(self, cr, x, y, radius, special):
        """
        Draws an image representing a piece state or the middle of the board.

        :param cr: Cairo context for drawing
        :type cr: cairo.Context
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
        if special == 0:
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
        cr.set_source_surface(scaled_surface, image_x, image_y)
        cr.paint()

    def draw_circle(self, cr, x, y, radius, color):
        """
        Draws a circle representing a game piece.

        :param cr: Cairo context for drawing
        :type cr: cairo.Context
        :param x: X-coordinate of the circle center
        :type x: float
        :param y: Y-coordinate of the circle center
        :type y: float
        :param radius: Radius of the circle
        :type radius: float
        :param color: RGB color tuple of the circle
        :type color: tuple(float, float, float)
        """
        cr.save()
        cr.set_source_rgb(*color)
        cr.arc(x, y, radius, 0, 2 * math.pi)
        cr.fill_preserve()
        cr.set_source_rgb(0, 0, 0)
        cr.set_line_width(radius * 0.2)
        cr.stroke()
        cr.restore()

    def hex_distance(self,q1, r1, q2, r2):
        return (abs(q1 - q2) + abs(r1 - r2) + abs((q1 + r1) - (q2 + r2))) // 2

    def on_draw(self, widget, cr):
        """
        Handles the drawing of the game board.

        :param widget: The drawing widget
        :type widget: Gtk.Widget
        :param cr: Cairo context for drawing
        :type cr: cairo.Context
        """
        width = self.get_allocated_width()
        height = self.get_allocated_height()
        hex_size = width / (BOARD_SIZE * HEX_SIZE_RATIO)
        hex_width = hex_size * HEX_SIZE_RATIO
        hex_height = hex_size * HEX_HEIGHT_FACTOR

        center_row = BOARD_SIZE // 2
        center_col = BOARD_SIZE // 2
        
        for row_idx, row in enumerate(self.game_matrix):
            playable_hexagons = [h for h in row if h.is_playable]
            if not playable_hexagons:
                continue

            y_offset = (height / 8) + row_idx * hex_height * HEX_ROW_OFFSET
            x_offset = (width / 1.85) - (len(playable_hexagons) * hex_width / 2)

            for hexagon in playable_hexagons:
                x = x_offset + playable_hexagons.index(hexagon) * hex_width
                y = y_offset

                distance = self.hex_distance(center_col, center_row, hexagon.col, hexagon.row)

                if distance == 0:
                    fill_color = (204/255, 102/255, 0/255)
                elif distance%2 == 0:
                    fill_color = (255/255, 165/255, 0/255) 
                else:
                    fill_color = (241/255, 220/255, 130/255) 

                if self.hovered_hexagon == (hexagon.row, hexagon.col):
                    fill_color = tuple(min(c + 0.3, 1.0) for c in fill_color)

                self.draw_hexagon(cr, x, y, hex_size, 30, fill_color)
                if distance == 0:
                    self.draw_image(cr, x, y, hex_size * 0.4, 0)

                if hexagon.value == "O":
                    self.draw_circle(cr, x, y, hex_size * 0.4, (1, 1, 1))
                elif hexagon.value == "Q":
                    self.draw_circle(cr, x, y, hex_size * 0.4, (1, 1, 1))
                    self.draw_image(cr, x, y, hex_size * 0.4, 1)
                elif hexagon.value == "X":
                    self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0))
                elif hexagon.value == "q":
                    self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0))
                    self.draw_image(cr, x, y, hex_size * 0.4, 1)

    def on_mouse_move(self, widget, event):
        """
        Handles mouse movement over the hexagonal grid and detects which hexagon is being hovered.

        :param widget: The widget that received the event (HexagonGrid).
        :type widget: Gtk.Widget
        :param event: The event containing the mouse position.
        :type event: Gdk.EventMotion
        """
        width = self.get_allocated_width()
        height = self.get_allocated_height()
        hex_size = width / (BOARD_SIZE * HEX_SIZE_RATIO)
        hex_width = hex_size * HEX_SIZE_RATIO
        hex_height = hex_size * HEX_HEIGHT_FACTOR

        hovered_hexagon = None
        for row_idx, row in enumerate(self.game_matrix):
            playable_hexagons = [hexagon for hexagon in row if hexagon.is_playable]
            if not playable_hexagons:
                continue
            y_offset = (height / 8) + row_idx * hex_height * HEX_ROW_OFFSET
            x_offset = (width / 1.85) - (len(playable_hexagons) * hex_width / 2)

            for hexagon in playable_hexagons:
                x = x_offset + playable_hexagons.index(hexagon) * hex_width
                y = y_offset

                dx = event.x - x
                dy = event.y - y
                distance = math.hypot(dx, dy)
                if distance <= hex_size:
                    hovered_hexagon = (hexagon.row, hexagon.col)
                    break

        if hovered_hexagon != self.hovered_hexagon:
            self.hovered_hexagon = hovered_hexagon
            self.queue_draw()

    def on_mouse_click(self, widget, event):
        """
        Handles mouse click events on the hexagonal grid. Detects the clicked hexagon and manages piece selection and movement.

        - First click selects a piece (if it's a valid piece).
        - Second click attempts to move the selected piece to a new position.
        - If a different piece is clicked instead of an empty space, selection updates to the new piece.

        :param widget: The widget that received the event (HexagonGrid).
        :type widget: Gtk.Widget
        :param event: The event containing the mouse click data.
        :type event: Gdk.EventButton
        """
        if not self.win.controller.game_model.is_game_over():
            if event.button == 1 and self.hovered_hexagon:
                row, col = self.hovered_hexagon
                hexagon = self.game_matrix[row][col]

                if self.first_click_position is None:
                    if hexagon.value in ["O", "Q", "X", "q"]:
                        self.first_click_position = (row, col)
                        print(f"Premier clic sur : {hexagon.coordinate()}")
                        print(hexagon.__information__())
                else:
                    if hexagon.value in ["O", "Q", "X", "q"]:
                        self.first_click_position = (row, col)
                        print(f"Premier clic sur : {hexagon.coordinate()}")
                        print(hexagon.__information__())
                    else:
                        start_hex = self.game_matrix[self.first_click_position[0]][self.first_click_position[1]]
                        end_hex = hexagon
                        self.move_str = f"{start_hex.coordinate()} {end_hex.coordinate()}"
                        self.win.controller.handle_move(self.move_str)
                        self.first_click_position = None

    def get_user_move(self):
        """
        Gets the move string and resets it.

        :return: The last move string
        :rtype: str or None
        """
        result = self.move_str
        self.move_str = None
        return result

    def get_file_name(self, default : str = None) -> str:
        """
        Delegates the user input to the window.
        """
        return self.win.get_file_name(default)

    def confirm_overwrite(self, file_name : str = None) -> bool:
        """
        Delegates the confirmation of file overwrite to the window.
        """
        return self.win.confirm_overwrite(file_name)

    def display_message(self, message):
        """
        Displays a message in the main window.

        :param message: The message to display
        :type message: str
        """
        message_splitted = [p.strip() for p in message.split('\n')]
        if self.win:
            if len(message_splitted)==2:
                self.win.update_message(message_splitted[0])
                self.win.update_turn_display(message_splitted[1])
            else: self.win.update_message(message)
        print(message)

    def display_current_player(self, message):
        """
        Displays the current player in the main window."""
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
        Uses the history of moves to update the message in the main window.
        :param history: List of moves played
        :type history: list[str]
        :return: None
        """
        if history:
            history_text = "\n".join(f"Turn {i + 1}: {move}" for i, move in enumerate(history))
        else:
            history_text = "No moves played yet."
        
        if self.win:
            self.win.update_message(history_text)

    def update_game_state(self, message):
        if self.win and self.win.game_state_label:
            self.win.update_game_state(message)

    def display_board(self, new_board_string):
        """
        Updates the board display with a new board string.

        :param new_board_string: The updated board state as a string
        :type new_board_string: str
        """
        self.board_string = new_board_string
        self.game_matrix = self.create_game_matrix()
        self.queue_draw()

class MainWindow(Gtk.Window):
    """
    Main application window for the game. It sets up the graphical interface.
    This class initializes the window, creates the layout, and integrates the HexagonGrid component.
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

        self.hex_grid = HexagonGrid(self)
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

        # Ajouter un label pour afficher le joueur actuel
        self.game_state_label = Gtk.Label(label="In progress")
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
        self.game_state_label.set_text(message)

    def update_turn_display(self, message):
        """
        Updates the message label on the right panel to display player turn information.

        :param message: The text message to display.
        :type message: str
        """
        self.current_player_label.set_text(message)

    def on_new_game(self, widget):
        """
        Starts a new game by calling the controller's new_game method.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        """
        if self.controller:
            self.controller.restart_game()

    def on_load_game(self, widget):
        """
        Loads a game by calling the controller's load_game method.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        """
        if self.controller:
            self.controller.load_game()

    def on_save_game(self, widget):
        """
        Saves the current game state by calling the controller's save_game method.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        """
        if self.controller:
            self.controller.save_game()

    def on_quit_game(self, widget):
        """
        Displays a confirmation dialog before quitting the game.
        If the user chooses to save, it calls the save_game method.
        If the user chooses not to save, it quits the application without saving.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        """
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.QUESTION,
            buttons=Gtk.ButtonsType.YES_NO,
            message_format="Voulez-vous sauvegarder avant de quitter ?"
        )
        response = dialog.run()

        if response == Gtk.ResponseType.YES:
            self.controller.save_game()  # Sauvegarde le jeu
            Gtk.main_quit()
        elif response == Gtk.ResponseType.NO:
            Gtk.main_quit()

        dialog.destroy()

    def on_display_help(self, widget):
        """
        Displays a dialog with game instructions.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        :return: None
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

    def on_display_settings(self, widget):
        """
        Displays a dialog with game settings.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
        """
        # Lire les paramètres depuis .checkersrc
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.INFO,
            buttons=Gtk.ButtonsType.OK,
            message_format="Settings will be implemented here.\n\n"
        )
        dialog.run()
        dialog.destroy()

    def on_display_hint(self, widget):
        if self.controller:
            hint = self.controller.display_hint()

    def on_undo_move(self, widget):
        if self.controller:
            self.controller.undo_move()

    def on_redo_move(self, widget):
        if self.controller:
            self.controller.redo_move()

    def on_display_version(self, widget):
        """
        Displays a dialog with the project version.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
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

    def on_display_authors(self, widget):
        """
        Displays a dialog with the project authors.
        :param widget: The button that triggered the event.
        :type widget: Gtk.Button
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

    def found_file(self,path):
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
    
    def confirm_overwrite(self, file_name):
        """
        Opens a confirmation dialog to ask if the user wants to overwrite an existing file.
        
        :param file_name: The name of the file to be overwritten.
        :type file_name: str
        :return: True if the user confirms, False otherwise.
        :rtype: bool
        """
        dialog = Gtk.MessageDialog(
            parent=self,
            flags=Gtk.DialogFlags.MODAL,
            type=Gtk.MessageType.QUESTION,
            buttons=Gtk.ButtonsType.YES_NO,
            message_format=f"The file '{file_name}' already exists. Do you want to overwrite it?"
        )
        response = dialog.run()
        dialog.destroy()
        return response == Gtk.ResponseType.YES
