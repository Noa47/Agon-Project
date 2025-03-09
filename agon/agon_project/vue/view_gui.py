import gi
import math
import os
from pathlib import Path
gi.require_version('Gtk', '3.0')
from gi.repository import Gtk, Gdk
BOARD_SIZE = 11 #Définition de la taille de la matrice pour le plateau de jeu (ne doit pas être changé)


class HexagonGrid(Gtk.DrawingArea):

    def __init__(self, win,controller=None):
        super().__init__()
        self.board_string = "#####_X__O_####O_____X###________##X_______O#__________Q_________q__________#X_______O##________###O_____X####_X__O_#####"
        self.controller = controller
        self.win = win
        self.game_matrix = self.create_game_matrix()  # Matrice basée dynamiquement sur la chaîne de caract
        self.connect("draw", self.on_draw)
        self.connect("motion-notify-event", self.on_mouse_move)
        self.connect("button-press-event", self.on_mouse_click)
        self.set_events(Gdk.EventMask.POINTER_MOTION_MASK | Gdk.EventMask.BUTTON_PRESS_MASK)
        self.hovered_hexagon = None
        self.first_click_position = None
        self.move_str = None 

    #Creation de la matrice dynamique selon la chaine de caractères
    def create_game_matrix(self):
        game_matrix = []
        for row in range(BOARD_SIZE):
            # On extraits BOARD_SIZE caractères de la chaîne pour chaque ligne
            start_index = row * BOARD_SIZE
            end_index = start_index + BOARD_SIZE
            row_string = self.board_string[start_index:end_index]
            row_list = list(row_string)
            game_matrix.append(row_list)
        return game_matrix

    def draw_hexagon(self, cr, x, y, size, angle, fill_color):
        cr.save()
        cr.translate(x, y)
        cr.rotate(math.radians(angle))  # Rotation à 30° de l'hexagone pour correspondre au modèle d'hexagone du plateau

        # Schéma abstrait et Remplissage de l'hexagone
        cr.set_source_rgb(*fill_color)
        cr.move_to(size, 0)
        for i in range(1, 7):
            angle_rad = math.radians(i * 60)
            cr.line_to(size * math.cos(angle_rad), size * math.sin(angle_rad))
        cr.close_path()
        cr.fill_preserve()

        # Contour de l'hexagone
        cr.set_source_rgb(0, 0, 0)  
        cr.set_line_width(size * 0.05) 
        cr.stroke()

        cr.restore()
    
    #Dessin du cercle selon sa Position et le Joueur
    def draw_circle(self, cr, x, y, radius, color, special):
        cr.save()
        cr.set_source_rgb(*color)  
        cr.arc(x, y, radius, 0, 2 * math.pi)  
        cr.fill_preserve() 
        cr.set_source_rgb(0, 0, 0)  
        cr.set_line_width(radius * 0.2)  
        cr.stroke() 

        if special == 1: #est-ce que c'est une Reine ?
            cr.set_source_rgb(1, 1, 1) 
            cr.set_font_size(radius * 0.8)  
            text_x, text_y = x - radius * 0.3, y + radius * 0.3  
            cr.move_to(text_x, text_y)
            cr.show_text("Q")  # Afficher la lettre Q

        cr.restore()



    #Creation des hexagones
    def on_draw(self, widget, cr):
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
                if self.game_matrix[row][col] != '#':  # Assurez-vous que le contenu est une chaîne
                    x = x_offset + hex_count * hex_width
                    y = y_offset

                    # Couleur de l'hexagone
                    if self.hovered_hexagon == (row, col):
                        fill_color = (0.5, 0.7, 1)  # Survol
                    else:
                        fill_color = (0.2, 0.6, 1)  # Normal

                    self.draw_hexagon(cr, x, y, hex_size, 30, fill_color)

                    # Dessiner un cercle si nécessaire
                    cell_value = self.game_matrix[row][col]
                    if cell_value == "O":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (1, 0, 0), 0)  # Rouge
                    elif cell_value == "Q":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (1, 0, 0), 1)  # Rouge
                    elif cell_value == "X":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0), 0)  # Noir
                    elif cell_value == "q":
                        self.draw_circle(cr, x, y, hex_size * 0.4, (0, 0, 0), 1)  # Noir

                    hex_count += 1

    def on_mouse_move(self, widget, event):
        width = self.get_allocated_width()
        height = self.get_allocated_height()

        num_rows = len(self.game_matrix)
        num_cols = len(self.game_matrix[0])

        hex_size = width / (num_cols * 1.8)

        hex_width = hex_size * 1.8  
        hex_height = hex_size * math.sqrt(3)  

        x_start = width / 1.85 
        y_start = height / 8

        # Coordonnées de la souris
        mouse_x, mouse_y = event.x, event.y

        # Trouver l'hexagone survolé
        hovered_hexagon = None
        for row in range(num_rows):
            y_offset = y_start + row * hex_height * 0.9
            x_offset = x_start - (sum(1 for cell in self.game_matrix[row] if cell != '#') * hex_width) / 2 #on compte le nombre d'hexagone sur la ligne pour pouvoir centrer graphiquement

            hex_count = 0
            for col in range(num_cols):
                if self.game_matrix[row][col] != '#':
                    x = x_offset + hex_count * hex_width
                    y = y_offset

                    # Vérifier si la souris est dans cet hexagone
                    dx = mouse_x - x
                    dy = mouse_y - y
                    distance = math.hypot(dx, dy)
                    if distance <= hex_size:
                        hovered_hexagon = (row, col)
                        break
                    hex_count += 1

        # Mettre à jour l'hexagone survolé et redessiner
        if hovered_hexagon != self.hovered_hexagon:
            self.hovered_hexagon = hovered_hexagon
            self.queue_draw()  # Redessiner la zone

    # Event clic pour avoir les coordonnées
    def on_mouse_click(self, widget, event):
        if event.button == 1 and self.hovered_hexagon:
            row, col = self.hovered_hexagon
            cell_value = self.game_matrix[row][col]

            if self.first_click_position is None:
                # Premier clic : vérifier si l'hexagone contient un cercle
                if cell_value in ["O", "Q", "X", "q"]:
                    self.first_click_position = (row, col)
                    print(f"Premier clic sur l'hexagone : {self.CoordinatesConverter(self.hovered_hexagon)}")
                else:
                    print("Veuillez cliquer sur un hexagone contenant un cercle.")
            else:
                # Deuxième clic : vérifier si l'hexagone est vide
                if cell_value in ["O", "Q", "X", "q"]:
                    # Mettre à jour le premier clic avec les nouvelles coordonnées
                    self.first_click_position = (row, col)
                    print(f"Premier clic sur l'hexagone : {self.CoordinatesConverter(self.hovered_hexagon)}")
                else:
                    # Récupérer les coordonnées du premier et deuxième clic
                    first_row, first_col = self.first_click_position
                    second_row, second_col = row, col

                    # Convertir les coordonnées en notation de type "a1", "b2", etc.
                    first_coord = self.CoordinatesConverter((first_row, first_col))
                    second_coord = self.CoordinatesConverter((second_row, second_col))

                    self.move_str = first_coord+' '+second_coord
                    self.controller.handle_move()
                    # Réinitialiser la variable temporaire
                    self.first_click_position = None
                    

    # récupère le premier élément du tuple des coordoonnées pour le convertir en lettre (max 'K' car plateau de taille 11)
    def CoordinatesConverter(self,n):
        letter = str(chr(75 - n[0]).lower())  # 75 correspond à 'K'
        return letter+str(n[1]+1)


    def get_user_move(self):
        result = self.move_str
        self.move_str = None
        return result

    def display_message(self, message):
        """Affiche un message en utilisant la méthode de MainWindow."""
        if self.win:
            self.win.update_message(message)
            print(message)
        else:
            print(message) 

    def display_board(self, new_board_string):
        #Met à jour l'affichage du plateau avec une nouvelle chaîne de caractères
        self.board_string = new_board_string
        self.game_matrix = self.create_game_matrix()  # Recrée la matrice
        self.queue_draw()  # redessine le plateau

class MainWindow(Gtk.Window):
    def __init__(self):
        super().__init__(title="Agone")
        self.set_default_size(1280, 720)
        self.set_size_request(1280, 720)
        self.set_resizable(False)

        # Création du conteneur principal avec Gtk.Grid
        main_grid = Gtk.Grid()
        self.add(main_grid)

        # Création des espaces d'affichages
        left_panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        right_panel1 = Gtk.Box()
        self.right_panel2 = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)

        # Label pour afficher les messages
        self.message_label = Gtk.Label(label="Bienvenue dans Agone !")
        self.right_panel2.pack_start(self.message_label, False, False, 10)

        # Passer la chaîne de caractères à HexagonGrid
        self.hex_grid = HexagonGrid(self) 
        left_panel.pack_start(self.hex_grid, True, True, 0)

        # Chargement du fichier CSS
        base_dir = Path(__file__).parent.resolve()
        css_path = os.path.join(base_dir, "style.css")
        style_provider = Gtk.CssProvider()
        style_provider.load_from_path(css_path)
        Gtk.StyleContext.add_provider_for_screen(
            Gdk.Screen.get_default(),
            style_provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        # Ajout des classes CSS
        main_grid.get_style_context().add_class("main-grid")
        left_panel.get_style_context().add_class("left-panel")
        right_panel1.get_style_context().add_class("right-panel1")
        self.right_panel2.get_style_context().add_class("right-panel2")

        # Placement des panneaux dans la grille principale
        main_grid.attach(left_panel, 0, 0, 1, 2)
        main_grid.attach(right_panel1, 1, 0, 1, 1)
        main_grid.attach(self.right_panel2, 1, 1, 1, 1)

    def update_message(self, message):
        self.message_label.set_text(message)

