import turtle, random, os, time

os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Card:
    """
    Represents a card in the memory game with front and back images.
    Each card can be flipped to reveal its front or hidden with its back.
    """
    def __init__(self, x, y, front_image, back_image):
        """
        Initialize a Card instance.

        Args:
            x (int): The x-coordinate of the card.
            y (int): The y-coordinate of the card.
            front_image (str): Path to the front image of the card.
            back_image (str): Path to the back image of the card.
        """
        self.front_image = front_image
        self.back_image = back_image
        self.card_turtle = turtle.Turtle()
        self.card_turtle.shape(back_image)
        self.card_turtle.penup()
        self.card_turtle.goto(x, y)
        self.is_flipped = False
        self.is_matched = False

    def flip(self):
        """
        Flip the card to show the front or back image.
        """
        if self.is_flipped:
            self.card_turtle.shape(self.back_image)
        else:
            self.card_turtle.shape(self.front_image)
        self.is_flipped = not self.is_flipped

    def match(self):
        """
        Mark the card as matched and hide it from the board.
        """
        self.is_matched = True
        self.card_turtle.hideturtle()

    def is_clicked(self, x, y):
        """
        Check if the card is clicked based on a given point.

        Args:
            x (float): x-coordinate of the click.
            y (float): y-coordinate of the click.

        Returns:
            bool: True if the card is clicked, False otherwise.
        """
        # Set the distances within the card's range
        half_width = 50
        half_height = 75

        # Get the card's coordinates
        card_x, card_y = self.card_turtle.pos()

        return (
                card_x - half_width <= x <= card_x + half_width and
                card_y - half_height <= y <= card_y + half_height
        )


class MemoryGame:
    """
    Represents the game board for the memory match game.
    Manages UI components, game logic, and user interactions.
    """
    def __init__(self):
        """
        Initialize the game board, set up the UI, and load default settings.
        """
        self.screen = turtle.Screen()
        self.screen.title("CS5001 Memory Game")
        self.screen.setup(width = 800, height = 800)

        # Load leaderboard
        self.leaderboard_file = "leaderboard.txt"
        self.leaderboard = self.load_leaderboard()

        # Prevent multiple clicks while two cards are selected
        self.click_lock = False

        # Get user input
        self.player_name = self.get_player_name()
        self.card_count = self.select_card_count()

        # Initialize variables
        self.moves = 0
        self.matches = 0
        self.selected_cards = []
        self.cards = []

        self.initialize_ui()
        self.create_cards()

    def initialize_ui(self):
        """
        Set up the game UI, including panels, buttons, and status bar.
        """
        self.draw_panels()
        self.create_quit_button()
        self.status_turtle = turtle.Turtle()
        self.status_turtle.hideturtle()
        self.status_turtle.penup()
        self.status_turtle.goto(-330, -310)
        self.update_status()

    def draw_area(self, x, y, color, width, height):
        """
       Draw a rectangular area on the screen.

       Args:
           x (int): Starting x-coordinate.
           y (int): Starting y-coordinate.
           color (str): Color of the rectangle.
           width (int): Width of the rectangle.
           height (int): Height of the rectangle.
       """
        drawer = turtle.Turtle()
        drawer.hideturtle()
        drawer.speed(0)
        drawer.penup()

        drawer.goto(x, y)
        drawer.pendown()
        drawer.pensize(5)
        drawer.color(color)
        for _ in range(2):
            drawer.forward(width)
            drawer.right(90)
            drawer.forward(height)
            drawer.right(90)

    def draw_panels(self):
        """
        Draw game panels: play area, leaderboard, and status area.
        """
        # Draw play area
        self.draw_area(-350, 350, "black", 500, 600)

        # Draw leaderboard area
        self.draw_area(200, 350, "blue", 160, 600)

        # Draw status area
        self.draw_area(-350, -275, "black", 500, 75)

        # Display the leaderboard
        self.display_leaderboard()

    def create_quit_button(self):
        """
        Add a 'Quit' button to the game.
        """
        self.screen.addshape("quitbutton.gif")
        quit_button = turtle.Turtle()
        quit_button.penup()
        quit_button.goto(250, -300)
        quit_button.shape("quitbutton.gif")
        quit_button.onclick(lambda x, y: self.quit_game())

    def load_leaderboard(self):
        """
        Load leaderboard data from a file.

        Returns:
            list: List of tuples containing player name and moves.
        """
        if not os.path.exists(self.leaderboard_file):
            return []

        leaderboard = []
        with open(self.leaderboard_file, "r") as file:
            for line in file:
                moves, name = line.strip().split(",")
                leaderboard.append((int(moves), name))
        return leaderboard

    def save_leaderboard(self):
        """
        Save leaderboard data to a file.
        """
        with open(self.leaderboard_file, "w") as file:
            for moves, name in self.leaderboard:
                file.write(f"{moves},{name}\n")

    def display_leaderboard(self):
        """
        Display the leaderboard in the right panel of the game board.
        """
        # Write the leaderboard title
        leaderboard_turtle = turtle.Turtle()
        leaderboard_turtle.hideturtle()
        leaderboard_turtle.penup()
        leaderboard_turtle.goto(220, 310)
        leaderboard_turtle.pendown()
        leaderboard_turtle.pencolor("blue")
        leaderboard_turtle.write("Leaders", align="left", font=("Arial", 16, "bold"))

        # Display top scores (limit to top 8 players)
        leaderboard_turtle.penup()
        y_offset = 50
        for index, (score, name) in enumerate(self.leaderboard[:8], start=1):
            leaderboard_turtle.goto(230, 270 - index * y_offset)
            leaderboard_turtle.write(
                f"{score} : {name}",
                align="left",
                font=("Arial", 14, "normal")
            )

    def update_leaderboard(self):
        """
        Update the leaderboard with the current player's score.
        Sort the leaderboard by moves (ascending) and display the top results.
        """
        # Add the current player's score to the leaderboard
        self.leaderboard.append((self.moves, self.player_name))

        # Sort the leaderboard by moves (ascending order)
        self.leaderboard.sort()

        # Save the updated leaderboard to the file
        self.save_leaderboard()

    def update_status(self):
        """
        Update the status bar with current moves and matches.
        """
        self.status_turtle.clear()
        status_text = f"Status: {self.moves} moves, {self.matches} matches"
        self.status_turtle.write(status_text, align="left", font=("Arial", 16, "normal"))

    def get_player_name(self):
        """
        Prompt the player to enter their name.

        Returns:
            str: Player's name or 'Anonymous' if not provided.
        """
        name = self.screen.textinput("CS5001 Memory", "Your name:")
        return name if name else "Anonymous"

    def select_card_count(self):
        """
        Prompt the player to select the number of cards to play with.

        Returns:
            int: Number of cards selected.
        """
        while True:
            count = self.screen.textinput("Set Up", "# of cards to play: (8, 10 or 12)")
            if not count:
                return 10
            elif not count.isdigit() or int(count) % 2 != 0:
                self.screen.addshape("card_warning.gif")
                errormsg = turtle.Turtle()
                errormsg.hideturtle()
                errormsg.shape("card_warning.gif")
                errormsg.penup()
                errormsg.goto(0, 0)
                errormsg.showturtle()
                self.screen.ontimer(lambda: errormsg.hideturtle(), 2000)
                time.sleep(2)
                continue
            else:
                count = int(count)
                if 8 <= count <= 12 and count % 2 == 0:
                    return count

    def show_winning_message(self):
        """
        Show a winning message when the player wins the game.
        """
        # Update leaderboard with the player's score
        self.update_leaderboard()

        # Show winning message
        self.screen.addshape("winner.gif")
        win = turtle.Turtle()
        win.hideturtle()
        win.shape("winner.gif")
        win.penup()
        win.goto(0, 0)
        win.showturtle()
        self.screen.ontimer(lambda: self.screen.bye(), 2000)

    def handle_card_click(self, x, y):
        """
        Handle user clicks on the screen, flip cards if applicable.

        Args:
            x (float): The x-coordinate of the mouse click.
            y (float): The y-coordinate of the mouse click.
        """
        # Ignore clicks while two cards are selected
        if self.click_lock:
            return

        # Find the clicked card
        for card in self.cards:
            if (card.is_clicked(x, y) and not card.is_flipped
                    and not card.is_matched):
                card.flip()
                self.selected_cards.append(card)
                # Check if two cards are selected
                if len(self.selected_cards) == 2:
                    self.click_lock = True
                    self.moves += 1
                    self.update_status()
                break


        # Update self.matches if matched, flip cards back if not
        
        if len(self.selected_cards) == 2:
            card1, card2 = self.selected_cards
            if card1.front_image == card2.front_image:
                # Cards match: mark them as matched
                card1.match()
                card2.match()
                self.matches += 1
            else:
                # Cards do not match: flip them back after a delay
                self.screen.ontimer(lambda: [card1.flip(), card2.flip()], 1000)

            # Clear selected cards after handling
            self.selected_cards = []
            self.update_status()

            # Check if all matches are complete
            if self.matches == self.card_count // 2:
                self.show_winning_message()

            self.click_lock = False

    def create_cards(self):
        """
        Create Card instances and arrange them on the board.
        Each card will have a unique front image, with pairs of matching cards.
        """
        card_path = os.path.join("memory_game_2024", "front_images_cards")
        front_images = [os.path.join(card_path, f) for f in os.listdir(card_path)]
        back_image = "card_back.gif"

        # Register shapes for images
        for img in front_images + [back_image]:
            self.screen.addshape(img)

        # Duplicate and shuffle the images
        random.shuffle(front_images)
        card_images = front_images[:self.card_count // 2] * 2
        random.shuffle(card_images)

        # Arrange cards on the board
        cols = 4
        start_x, start_y = -280, 250
        x_offset, y_offset = 120, 160

        for i in range(self.card_count // cols + 1):
            for j in range(cols):
                index = i * cols + j
                if index >= len(card_images):
                    break
                x = start_x + j * x_offset
                y = start_y - i * y_offset
                card = Card(x, y, card_images[index], back_image)
                self.cards.append(card)

        # Bind click events to the game board
        self.screen.onclick(self.handle_card_click)

    def quit_game(self):
        """
        Handle the quit button click by exiting the game.
        """
        self.screen.addshape("quitmsg.gif")
        quitmsg = turtle.Turtle()
        quitmsg.hideturtle()
        quitmsg.shape("quitmsg.gif")
        quitmsg.penup()
        quitmsg.goto(0, 0)
        quitmsg.showturtle()
        self.screen.ontimer(lambda: self.screen.bye(), 2000)



def main():
    """
    Main function to run the memory game.
    """
    game_board = MemoryGame()
    game_board.screen.mainloop()


if __name__ == "__main__":
    main()
