An explanation of the **purpose of each file** in your repository

* **The garbage\_card\_game.py is used to run the garbage card game in Python.**  
    
* **The README file is used to explain the documentation of our program, how to run the program, and clearly state what part of the program each person in the group did.**

Clear instructions on how to **run your program** from the command line

* **Command Line Input: *“python (or python3) garbage\_card\_game.py \--players 2”***  
    
* **2 is simply an example; the number represents how many people you want to play the game (could be more than 2).**


Clear instructions on how to **use your program** and/or interpret the output of the program, as applicable

* **Before the game starts, you must enter a name for each player in the game (can be anything).**  
    
* **Player 1 will be asked to press the enter button to draw a card.**  
    
  * **If the card is a number card, it will be placed into the appropriate position on their game board (Ex. if player 1 draws a “EIGHT of CLUBS”, then the card will be placed into the eighth spot on the board).**  
      
  * **If the card is a JACK or QUEEN, that card will immediately be placed on the top of the discard pile (aka. discarded as garbage).**  
       
  * **If the card is a KING, the player will be asked to place the card in any position on the board (1-10) and that card will be placed on that spot.**  
      
* **Player 1 will keep drawing until they draw “garbage”**  
    
  * **IMPORTANT TO NOTE: If a player draws an equivalent number card that has already been filled on the board (ex. A  player draws a “THREE of SPADES” but there is another card in the 3rd spot, that card will be placed on the top of the discard pile (aka. discarded as garbage).**  
* **Player 2 will then be asked to press the enter button to draw a card (same conditions apply as Player 1 and for all players playing the game).**  
     
* **Players will keep drawing cards until 1 player fills up their entire board (i.e. all 10 spots on the board are filled by a card). That person will be declared the winner of the game, the game statistics will be saved into a text file, and a new game can begin by typing the same command line input.**

  * **Assuming that there are cards in the discard pile, players will also be asked if they want to draw from either the deck or the top of the discard pile (they can simply type “d” if they want to draw from the deck and “p” if they want to draw from the top of the discard pile).**  
       
  * **If a player wants to replace a KING with a number card, the number card will replace the KING and the player will get the chance to move the KING to a new empty position on the board.**  
      
* **The player’s game board will also be visible for the player drawing a card so that they can track what positions on the board need to be filled.**

Annotated Bibliography:

Erica. (2020, December 11). *How to Play Garbage Card Game.* What Do We Do All Day. [https://www.whatdowedoallday.com/garbage-card-game/](https://www.whatdowedoallday.com/garbage-card-game/) 

**This source was used to explain the rules of the actual garbage card game so that we know what types of code and syntax we need to implement those rules into an effective Python program.**

Attribution Table:

| Method/Function | Primary Author | Techniques Demonstrated |
| :---- | :---- | :---- |
| \_\_str\_\_ | Jagger Yung | Magic Methods other than \_\_init\_\_ |
| create\_deck() | Jagger Yung | Comprehensions or generator expressions |
| display\_board() | Serena Alamina | F-strings containing expressions |
| \_\_init\_\_() | Serena Alamina | ArgumentParser class from argparse module |
| save\_game\_statistics | Nooshya Roshanian | Optional parameters and/or keyword arguments |
| save\_file | Nooshya Roshanian | json.dump() |

