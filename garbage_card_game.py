import argparse
import json
import random

class Card:
    """Initializes a singular playing card based on its rank and suit.
    
    Attributes:
    - ranks (str): The rank for a playing card (i.e. KING)
    - suits (str): The suit for a playing card (i.e. DIAMONDS)
    
    Side effects:
    - Sets the rank and suit attirbutes for each individual playing card
    
    """
    def __init__(self, ranks, suits):
        """Creates and initializes the ranks and suits for the cards"""
        self.ranks = ranks
        self.suits = suits
        
    def __str__(self):
        """Creates a informal representation of each playing card for readability
        and for the user to make sense of (i.e. KING of DIAMONDS)
        
        """
        return f"{self.ranks} of {self.suits}"

    def __repr__(self):
        """Creates a formal representation of each playing card for debugging 
        purposes (i.e. Card(rank = "KING", suit = "DIAMONDS"))
        
        """
        return f"Card(rank = {self.ranks}, suit = {self.suits})"
    
class Deck:
    """Creates the 52 card playing deck for the game itself, shuffles the deck
    before the game if desired, and deals cards to each player.
    
    Attributes:
    - ranks (list): The list of possible numbers and faces for each playing card
    in the deck
    - suits (list): The list of possible suits for each playing card in the deck
    
    Side effects:
    - Sets the rank and suit attributes for the deck of 52 playing cards
    
    """
    ranks = ['TWO', 'THREE', 'FOUR', 'FIVE', 'SIX', 'SEVEN', 'EIGHT', 'NINE', 
             'TEN', 'JACK', 'QUEEN', 'KING', 'ACE']
    
    suits = ["HEARTS", "CLUBS", "DIAMONDS", "SPADES"]

    def __init__(self, deck_num=1, shuffle=True):
        """Initializes the deck object"""
        self.cards = []
        self.create_deck(deck_num, shuffle)
    
    def create_deck(self, deck_num=1, shuffle=True):
        """Creates the 52 deck of playing cards and shuffles the deck if needed.
        
        Args:
        - deck_num (int): The number of decks that will be used in the game 
        (will ideally be 1, but could be more)
        - shuffle (bool): A True or False value determining if the deck is to 
        be shuffled prior to the start of a new game
        
        Returns:
        - self.cards (list): The list of the 52 playing cards within the deck
        
        """
        self.cards = [Card(rank, suit) for rank in self.ranks for suit in self.suits] * deck_num
        if shuffle:
            random.shuffle(self.cards)
        return self.cards 

    def deal(self, num_cards=1):
        """Deals cards from the playing card deck to each player
        
        Args:
        - card_num (int): The number of cards dealt to each player
        
        Returns:
        - distributed_cards (list): The list of distributed cards given to each 
        player

        """
        distributed_cards = []
        for _ in range(num_cards):
            if self.cards:
                distributed_cards.append(self.cards.pop())
        if num_cards == 1:
            return distributed_cards[0]
        return distributed_cards

    def reshuffle_from_discard(self, discard_pile):
        """Reshuffle the discard pile into the deck.
        
        Args:
        - discard_pile (list): The list of cards that have been discarded and 
        need to be put back into the deck
        
        Raises:
        - ValueError: If there are no cards left in the discard pile to be re-added
        into the deck
        
        """
        if discard_pile:
            self.cards.extend(discard_pile)
            random.shuffle(self.cards)
            discard_pile.clear()
            print("The discard pile has been reshuffled into the deck.")   
        if not discard_pile:
            raise ValueError("No cards left to reshuffle!") 

class Player:
    """Creates an instance of a player object. 
    
    Attributes:
    - name (string): The name of a player.
    - discard_pile (list): A list of discarded cards.
    - hand (list): A list containing the player's cards, initialized as None
    - flipped (list): A list of booleans indicating whether a card in a player's hand has been flipped
    
    """
    def __init__(self, name):
        """Initializes a Player object with the given name and empty attributes for the game state.
        
        Args:
            name (str): The name of the player.
            
        Side effects:
            - Initializes the player's discard pile as an empty list.
            - Initializes the player's hand as a list of 10 `None` values, representing an empty board.
            - Initializes the player's flipped status as a list of 10 `False` values, indicating no cards are flipped.
        """
        self.name = name
        self.discard_pile = []
        self.hand = [None] * 10
        self.flipped = [False] * 10
   
    def turn(self, hand):
        """Completes a player's turn within the game.

        Args: 
            hand (list): A list containing a player's cards.
        
        Side effects: 
            - Places a card in the correct position of a player's hand if it matches.
            - Adds a card to the discard pile if the card is garbage.
        """
        for card in hand:
            try:
                position = Deck.ranks.index(card.rank)
            except ValueError:
                continue
            if 0 <= position < 10 and self.hand[position] is None:
                self.hand[position] = card
                
            else: self.discard_pile.append(card)
            
class Game:
    """A class to manage the Garbage/Trash card game.
    
    Attributes:
        parser (ArgumentParser): Command-line argument parser
        args (Namespace): Parsed command-line arguments
        players (list): List of Player objects in the game
        deck (Deck): The game's deck of cards
        discard_pile (list): List of discarded Card objects
        current_player_index (int): Index of the current player
        game_over (bool): Flag indicating if game has ended
        winner (Player): Reference to winning Player object
        rounds (int): Number of rounds played
    """

    def __init__(self):
        """Initialize a new Garbage card game.
        
        Sets up command-line argument parsing and initializes game state variables.
        
        Side effects:
            - Creates ArgumentParser object
            - Sets up command-line arguments for players and save options
            - Initializes all game state attributes to default values
        """
        # Using argument parser; this sets it up for command-line options
        self.parser = argparse.ArgumentParser(description='Garbage Card Game')
        self.parser.add_argument('--players', type=int, default=2, help='Number of players (2-4)')
        self.parser.add_argument('--save', action='store_true', help='Save game statistics')
        self.args = self.parser.parse_args()
        
        # Game state variables
        self.players = []               # List that stores player objects
        self.deck = None                # Variable to store deck object
        self.discard_pile = []          # List that stores discarded cards
        self.current_player_index = 0   # Tracks which player's turn it is
        self.game_over = False          # Signals the game's end
        self.winner = None              # Stores the game's winner
        self.rounds = 0                 # Counts how many rounds were played


    def setup_game(self, player_names):
        """Initialize the game with the provided player names.
        
        Args:
            player_names (list): List of strings containing player names
            
        Side effects:
            - Creates new Deck object with appropriate number of decks
            - Creates Player objects for each name
            - Deals initial cards to all players
            
        Notes:
            Uses 2 decks for 4+ players, 1 deck otherwise
        """
        deck_count = 2 if len(player_names) >= 4 else 1
        self.deck = Deck(deck_num=deck_count)
        self.players = [Player(name) for name in player_names]
        self.deal_initial_cards()

    def deal_initial_cards(self):
        """Deal 10 face-down cards to each player at game start.
        
        Side effects:
            - Removes cards from deck
            - Adds cards to each player's hand
            - Sets all cards as face-down (not flipped)
            
        Raises:
            IndexError: If deck runs out of cards during dealing
        """
        for player in self.players:
            for i in range(10):
                card = self.deck.deal()
                if card:
                    player.hand[i] = card

    def display_board(self, player):
        """Display a player's board showing face-up and face-down cards.
        
        Args:
            player (Player): Player whose board should be displayed
            
        Side effects:
            - Prints player's name
            - Prints two rows of 5 cards each
            - Shows 'X' for face-down cards, card details for face-up cards
        """
        print(f"\n{player.name}'s Board:")
        print("Row 1:", end=" ")
        for i in range(5):
            card = player.hand[i]
            print(f"[{str(card) if player.flipped[i] else 'X'}]", end=" ")
        print("\nRow 2:", end=" ")
        for i in range(5, 10):
            card = player.hand[i]
            print(f"[{str(card) if player.flipped[i] else 'X'}]", end=" ")
        print("\n")
   
    def is_card_flipped(self, player, position):
        """Determine if a card at a position should be revealed.

        Args: 
            - player (Player): the current player.
            - position: The position of the card.

        Returns:
            - bool: returns True if the position matches or is a KING, if not returns False
        
        """
        card = player.hand[position]
        if not card:
            return False
        expected_rank = Deck.ranks[position]
        return card.ranks == expected_rank or card.ranks == 'KING'

    def draw_card(self, player):
        """Handle card drawing from deck or discard pile.
        
        Args:
            player (Player): Player who is drawing a card
            
        Returns:
            Card: The drawn card object, or None if no cards available
            
        Side effects:
            - May reshuffle discard pile into deck
            - Removes card from deck or discard pile
            - Prompts player for draw choice if discard pile available
            - May end game if no cards available
        """
        if not self.deck.cards:
            if self.discard_pile:
                self.deck.reshuffle_from_discard(self.discard_pile)
            else:
                print("No cards left to draw! Ending the game.")
                self.game_over = True
                return None
        if self.discard_pile:
            while True:
                choice = input(f"{player.name}, draw from (D)eck or (P)ile? ").upper()
                if choice in ['D', 'P']:
                    if choice == 'P':
                        return self.discard_pile.pop()
                    break
        else:
            input(f"{player.name}, press Enter to draw a card...")
        return self.deck.deal()

    def get_card_position(self, card_rank):
        """Convert card rank to board position index.
        
        Args:
            card_rank (str): Rank of the card (e.g., 'ACE', 'TWO', 'KING')
            
        Returns:
            int: Position index (0-9) where card should be placed, or -1 if invalid
            
        Side effects:
            - Prompts for position choice if card is a King
            
        Notes:
            ACE=0, TWO=1, ..., TEN=9, KING=player's choice
        """
        if card_rank == 'ACE':
            return 0
        if card_rank == 'KING':
            while True:
                try:
                    pos = int(input("King is wild! Choose position (1-10): "))
                    if 1 <= pos <= 10:
                        return pos - 1
                except ValueError:
                    pass
                print("Please enter a number between 1 and 10")
                
        # New position mapping for number cards
        rank_to_position = {
            'TWO': 1,
            'THREE': 2,
            'FOUR': 3,
            'FIVE': 4,
            'SIX': 5,
            'SEVEN': 6,
            'EIGHT': 7,
            'NINE': 8,
            'TEN': 9
        }
    
        return rank_to_position.get(card_rank, -1)


    def play_turn(self, player_index):
        """Execute a single player's complete turn.
        
        Args:
            player_index (int): Index of current player in players list
            
        Side effects:
            - Displays board state
            - Handles card drawing and placement
            - Updates player's hand and board
            - Manages discard pile
            - May end game if winner found
            
        Returns:
            None: Implicitly returns None
            
        Notes:
            Turn continues until player cannot place a card or draws garbage
        """
        current_player = self.players[player_index]
        continue_turn = True
    
        while continue_turn and not self.game_over:
            self.display_board(current_player)
            if self.discard_pile:
                print(f"Top of discard pile: {self.discard_pile[-1]}")
        
            card = self.draw_card(current_player)
            print(f"\nDrew: {card}")
        
            if card.ranks in ['JACK', 'QUEEN']:
                print(f"{card} is garbage! Discarding...")
                self.discard_pile.append(card)
                continue_turn = False
            else:
                position = self.get_card_position(card.ranks)
                if 0 <= position < 10:
                    # Check if position already has correct card
                    current_card = current_player.hand[position]
                    if current_card and current_card.ranks == card.ranks:
                        print(f"Position {position + 1} already has a {card.ranks}. Discarding drawn card...")
                        self.display_board(current_player)
                        self.discard_pile.append(card)
                        continue_turn = False
                    else:
                        old_card = current_player.hand[position]
                        current_player.hand[position] = card
                        current_player.flipped[position] = True
                        print(f"Placed {card} at position {position + 1}")
                    
                        if old_card:
                            print(f"Flipped: {old_card}")
                            if old_card.ranks == 'KING':
                                print("\nKing was flipped! You can move it to a new position.")
                                self.display_board(current_player)
                                new_position = self.get_card_position('KING')
                                if 0 <= new_position < 10:
                                    current_player.hand[new_position] = old_card
                                    print(f"Moved King to position {new_position + 1}")
                                    card = None
                                else:
                                    self.discard_pile.append(old_card)
                                    continue_turn = False
                            else:
                                card = old_card
                        else:
                            continue_turn = False
                else:
                    print("Card cannot be placed. Discarding...")
                    self.discard_pile.append(card)
                    continue_turn = False
        if self.check_winner(current_player):
            self.game_over = True
            self.winner = current_player
            print(f"\nCongratulations {current_player.name}, you've won the game!")
            return

    def check_winner(self, player):
        """Check if player has completed their sequence.
        
        Args:
            player (Player): Player to check for winning condition
            
        Returns:
            bool: True if player has won, False otherwise
            
        Notes:
            Winning requires:
            - Position 0: ACE or KING
            - Positions 1-9: Matching number or KING
            - No empty positions
        """
        required_sequence = ['ACE'] + [Deck.ranks[i] for i in range(9)]
        for i, required in enumerate(required_sequence):
            card = player.hand[i]
            if not card or (card.ranks != required and card.ranks != 'KING'):
                return False
        return True

    def save_game_statistics(self, path="game_statistics.txt"):
        """Save game statistics and prints them. Saves statistics to a file if --save argument is passed.
        Side effects: 
            - Prints game statistics to the console.
            - Saves game statistics to a txt file if --save is passed.
        """
        game_stats = {
            "players": [player.name for player in self.players],
            "rounds_played": self.rounds,
            "player_boards": {
                player.name: [str(card) if card else 'X' for card in player.hand] for player in self.players
            }
        }

        if self.args.save:
            print("\nGame Statistics:")
            print(f"Total rounds played: {self.rounds}")
            print(f"Players: {', '.join(game_stats['players'])}")
            for player in self.players:
                print(f"{player.name}'s Board: {', '.join(game_stats['player_boards'][player.name])}")

            self.save_file(game_stats, path)

    def save_file(self, game_stats, path):
        """Save the game statistics to a specified file in JSON format.

        Args:
            - game_stats (dict): A dictionary containing the game statistics with the statistics as the keys.
            - path (string): A string containing the path to a file where the game statistics will be saved.

        Side effects:
            - Saves game statistics to a file in JSON format.
            - Prints the game statistics and a confirmation message to the console
        
        """
        with open(path, "w") as json_file:
            json.dump(game_stats, json_file, indent=4)
        print(f"\nGame statistics have been saved to {path}")

    def run_game(self):
        """Main game loop controlling overall game flow.
        
        Side effects:
            - Executes player turns
            - Updates round counter
            - Handles game ending
            - Saves game statistics
            - Allows final turns for other players
            - Displays winner
            
        Notes:
            Game continues until a player wins or deck is depleted
        """
        while not self.game_over:
            self.play_turn(self.current_player_index)
            self.rounds += 1
            
            if self.game_over or self.args.save:
                self.save_game_statistics()
            if not self.game_over:
                self.current_player_index = (self.current_player_index + 1) % len(self.players)
            elif len(self.players) > 1:
                print("\nFinal turns for other players...")
                original_winner = self.current_player_index
                self.current_player_index = (self.current_player_index + 1) % len(self.players)
                while self.current_player_index != original_winner:
                    self.play_turn(self.current_player_index)
                    self.current_player_index = (self.current_player_index + 1) % len(self.players)

        print(f"\nGame Over! {self.winner.name} wins!")
        self.save_game_statistics()
        
if __name__ == "__main__":
    game = Game()
    player_names = []
    for i in range(game.args.players):
        name = input(f"Enter name for Player {i+1}: ")
        player_names.append(name)
    
    game.setup_game(player_names)
    game.run_game()
