import gi
import math
import os
from pathlib import Path
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
BOARD_SIZE = 11  # Defines the size of the board matrix (should not be changed)


class HexagonGrid(Gtk.DrawingArea):
        """
        This class represents the hexagonal grid for the game board.
        It handles the drawing of the board, mouse events, and interaction logic.
        
        :param win: Reference to the main window
        :type win: MainWindow
        :param controller: Reference to the game controller
        :type controller: game_controller
        """
    def __init__(self, win,controller=None):
        super().__init__()
        self.board_string = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
        self.controller = controller
        self.win = win
        self.game_matrix = self.create_game_matrix()
        self.connect("draw", self.on_draw)
        self.connect("motion-notify-event", self.on_mouse_move)
        self.connect("button-press-event", self.on_mouse_click)
        self.set_events(Gdk.EventMask.POINTER_MOTION_MASK | Gdk.EventMask.BUTTON_PRESS_MASK)
        self.hovered_hexagon = None
        self.first_click_position = None
        self.move_str = None 

    def create_game_matrix(self):
        """
        Creates a dynamic game matrix from the board string.

        :return: A 2D list representing the game board
        :rtype: list
        """
        game_matrix = []
        for row in range(BOARD_SIZE):
            start_index = row * BOARD_SIZE
            end_index = start_index + BOARD_SIZE
            row_string = self.board_string[start_index:end_index]
            row_list = list(row_string)
            game_matrix.append(row_list)
        return game_matrix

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
    
    def draw_circle(self, cr, x, y, radius, color, special):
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
        :param special: Indicates if the piece is a "queen" (1 for queen, 0 for a guard)
        :type special: int
        """
        cr.save()
        cr.set_source_rgb(*color)  
        cr.arc(x, y, radius, 0, 2 * math.pi)  
        cr.fill_preserve() 
        cr.set_source_rgb(0, 0, 0)  
        cr.set_line_width(radius * 0.2)  
        cr.stroke() 

        if special == 1:
            cr.set_source_rgb(1, 1, 1) 
            cr.set_font_size(radius * 0.8)  
            text_x, text_y = x - radius * 0.3, y + radius * 0.3  
            cr.move_to(text_x, text_y)
            cr.show_text("Q") 

        cr.restore()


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

        num_rows = len(self.game_matrix)
        num_cols = len(self.game_matrix[0])

        hex_size = width / (num_cols * 1.8)
        hex_width = hex_size * 1.8  
        hex_height = hex_size * math.sqrt(3)  
        x_start = width / 1.85 
        y_start = height / 8

        for row in range(num_rows):
            y_offset = y_start + row * hex_height * 0.9
            x_offset = x_start - (sum(1 for cell in self.game_matrix[row] if cell != '#') * hex_width) / 2
            hex_count = 0
            for col in range(num_cols):
                if self.game_matrix[row][col] != '#':
                    x = x_offset + hex_count * hex_width
                    y = y_offset

                   
                    if self.hovered_hexagon == (row, col):
                        fill_color = (0.5, 0.7, 1)  
                    else:
                        fill_color = (0.2, 0.6, 1) 

                    self.draw_hexagon(cr, x, y, hex_size, 30, fill_color)

                    
                    cell_value = self.game_matrix[row][col]
                    if cell_value == "O":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (1, 0, 0), 0) 
                    elif cell_value == "Q":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (1, 0, 0), 1) 
                    elif cell_value == "X":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0), 0)  
                    elif cell_value == "q":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0), 1) 

                    hex_count += 1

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

        num_rows = len(self.game_matrix)
        num_cols = len(self.game_matrix[0])

        hex_size = width / (num_cols * 1.8)

        hex_width = hex_size * 1.8  
        hex_height = hex_size * math.sqrt(3)  

        x_start = width / 1.85 
        y_start = height / 8

        mouse_x, mouse_y = event.x, event.y

        hovered_hexagon = None
        for row in range(num_rows):
            y_offset = y_start + row * hex_height * 0.9
            x_offset = x_start - (sum(1 for cell in self.game_matrix[row] if cell != '#') * hex_width) / 2

            hex_count = 0
            for col in range(num_cols):
                if self.game_matrix[row][col] != '#':
                    x = x_offset + hex_count * hex_width
                    y = y_offset

                    dx = mouse_x - x
                    dy = mouse_y - y
                    distance = math.hypot(dx, dy)
                    if distance <= hex_size:
                        hovered_hexagon = (row, col)
                        break
                    hex_count += 1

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
        if event.button == 1 and self.hovered_hexagon:
            row, col = self.hovered_hexagon
            cell_value = self.game_matrix[row][col]

            if self.first_click_position is None:
                if cell_value in ["O", "Q", "X", "q"]:
                    self.first_click_position = (row, col)
                    print(f"Premier clic sur l'hexagone : {self.CoordinatesConverter(self.hovered_hexagon)}")
                else:
                    print("Veuillez cliquer sur un hexagone contenant un cercle.")
            else:
                if cell_value in ["O", "Q", "X", "q"]:
                    self.first_click_position = (row, col)
                    print(f"Premier clic sur l'hexagone : {self.CoordinatesConverter(self.hovered_hexagon)}")
                else:
                    first_row, first_col = self.first_click_position
                    second_row, second_col = row, col

                    first_coord = self.CoordinatesConverter((first_row, first_col))
                    second_coord = self.CoordinatesConverter((second_row, second_col))

                    self.move_str = first_coord+' '+second_coord
                    self.controller.handle_move()
                    self.first_click_position = None
                    

    def CoordinatesConverter(self,n):
        """
        Converts board coordinates to notation expected by the game_controller like "a1", "b2", etc. 

        :param n: Tuple of board coordinates (row, col)
        :type n: tuple(int, int)
        :return: Notation string
        :rtype: str
        """
        letter = str(chr(75 - n[0]).lower()) 
        return letter+str(n[1]+1)


    def get_user_move(self):
        """
        Gets the move string and resets it.

        :return: The last move string
        :rtype: str or None
        """
        result = self.move_str
        self.move_str = None
        return result

    def display_message(self, message):
        """
        Displays a message in the main window.

        :param message: The message to display
        :type message: str
        """
        if self.win:
            self.win.update_message(message)
            print(message)
        else:
            print(message) 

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
        self.set_default_size(1280, 720)
        self.set_size_request(1280, 720)
        self.set_resizable(False)

        main_grid = Gtk.Grid()
        self.add(main_grid)

        left_panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        right_panel1 = Gtk.Box()
        self.right_panel2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        self.message_label = Gtk.Label(label="Bienvenue dans Agone !")
        self.right_panel2.pack_start(self.message_label, False, False, 10)

        self.hex_grid = HexagonGrid(self) 
        left_panel.pack_start(self.hex_grid, True, True, 0)

        base_dir = Path(__file__).parent.resolve()
        css_path = os.path.join(base_dir, "style.css")
        style_provider = Gtk.CssProvider()
        style_provider.load_from_path(css_path)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        main_grid.get_style_context().add_class("main-grid")
        left_panel.get_style_context().add_class("left-panel")
        right_panel1.get_style_context().add_class("right-panel1")
        self.right_panel2.get_style_context().add_class("right-panel2")

        main_grid.attach(left_panel, 0, 0, 1, 2)
        main_grid.attach(right_panel1, 1, 0, 1, 1)
        main_grid.attach(self.right_panel2, 1, 1, 1, 1)

    def update_message(self, message):
        """
        Updates the message label on the right panel to display game-related information.

        :param message: The text message to display.
        :type message: str
        """
        self.message_label.set_text(message)

