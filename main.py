'''Game/Program Summary and Instructions for Input/Output:
This program is used to create a two-player tic-tac-toe tournament style game. The game will start by populating a screen with a tic-tac-toe board and labeling each square with their corresponding numbers. The turn of the first player will be displayed, and that player will use keyboard input (number keys 1-9) to make their selection of where to place their shape (depending if they are o or x). Each player takes turns making selections during the game on the same computer keyboard. After a user has won by getting three in a row, the win is recorded as one point for that player, otherwise a half a point is given for both players during a tie. Then the board clears and a new round is started with the other player starting first this time. After playing as much games as the players desire, they can press the "q" key to end the entire tournament, and the final scores of both players will be displayed, along with the number of games they played.'''



#Import Turtle module for drawing
import turtle as ttl

#Initialize all turtle objects
board_drawer = ttl.Turtle()
shape_drawer = ttl.Turtle()
shape_drawer.hideturtle()
player_indicator = ttl.Turtle()
player_indicator.hideturtle()
win_drawer = ttl.Turtle()
win_drawer.hideturtle()
score_writer = ttl.Turtle()


#Initialize the screen
wn = ttl.Screen()
wn.bgcolor("green")

#Initialize lists and dictionaries for keeping track of placements and wins
positions = {1: [-140, 140], 2: [0, 140], 3: [140, 140], 4: [-140, 0], 5: [0,0], 6: [140,0], 7: [-140,-140], 8: [0,-140], 9: [140, -140]}
shape_position = {1: '', 2: '', 3: '', 4: '', 5: '', 6: '', 7: '', 8: '', 9: ''}
win_combinations = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [1, 4, 7], [2, 5, 8], [3, 6, 9], [1, 5, 9], [3, 5, 7]]

#Register image files and set initial turn
x = 'cross.gif'
o = 'circle.gif'
for i in range(1, 10):
  wn.register_shape(str(i) + '.gif')
wn.register_shape(x)
wn.register_shape(o)
user = o

#Initialize player scores and number of games played
o_score = 0
x_score = 0
games_played = 0

#Label the game board squares with numbers
for position in positions:
  board_drawer.teleport(positions[position][0], positions[position][1])
  board_drawer.shape(str(position) + '.gif')
  board_drawer.stamp()

#Draw the game board
board_drawer.shape('turtle')
board_drawer.hideturtle()
board_drawer.width(10)
board_drawer.teleport(-70, 210)
board_drawer.goto(-70, -210)
board_drawer.teleport(70, 210)
board_drawer.goto(70, -210)
board_drawer.teleport(-210, 70)
board_drawer.goto(210, 70)
board_drawer.teleport(-210, -70)
board_drawer.goto(210, -70)
win_drawer.width(15)
board_drawer.teleport(0, -300)
board_drawer.color("black")
board_drawer.write("Type 'q' to quit", font=("Minecraft", 20, "bold"), align='center')



#Function definitions
'''The function turn_indicator is used to display the text that indicates the turn of the appropriate player.'''
def turn_indicator(user):
  global player_indicator
  player_indicator.clear()
  player_indicator.teleport(0, -275)
  if user == 'o':
    player_indicator.color("blue")
    player_indicator.write("Player O's Turn", font=("Minecraft", 20, "bold"), align='center')
  else:
    player_indicator.clear()
    player_indicator.color("red")
    player_indicator.write("Player X's Turn", font=("Minecraft", 20, "bold"), align='center')  
turn_indicator('o')

'''The draw_shape function has multiple purposes. First of all, it stamps the appropriate shape in the user selected square. Second, based on the user's current shape, it also performs the switch to the next player's turn, keeping track of which squares have been occupied by which player/shape.'''
def draw_shape(location):
  global user

  #Stamp the shape onto the game board on the selected location
  shape_drawer.teleport(positions[location][0], positions[location][1])
  shape_drawer.shape(user)
  shape_drawer.stamp()

  #Update shape_position dictionary with selected values (where user placed their x or o)
  if str(user) == 'circle.gif':
    shape_position[location] = 'o'
  elif str(user) == 'cross.gif':
    shape_position[location] = 'x'

  #Switch the the x or o to the next user's turn
  if user == o:
    if win_status('o') == True:
      end_game('win', 'o')
    elif tie_status() == True:
      end_game('tie', 'o')
    else:
      user = x
      turn_indicator('x')
  elif user == x:
    if win_status('x') == True:
      end_game('win', 'x')
    elif tie_status() == True:
      end_game('tie', 'x')
    else:
      user = o
      turn_indicator('o')

'''The clear_board function is responsible for clearing the board after the user decides to end the game. It also displays the game's final score (out of all the tic-tac-toe games played) and an ending message, along with the number of games played.'''
def clear_board():
  global player_indicator
  global board_drawer
  global shape_drawer
  global score_writer
  
  #Clear the board
  board_drawer.clear()
  shape_drawer.clear()
  player_indicator.clear()
  score_writer.clear()

  #Write the final score and message
  score_writer.teleport(0,40)
  score_writer.write("Game Over", font=("Minecraft", 30, "bold"), align='center')
  score_writer.teleport(0,0)
  score_writer.write("(O) " + str(o_score) + ' ~ ' + str(x_score) + ' (X)', font=("Minecraft", 30, "bold"), align='center')
  score_writer.teleport(0,-40)
  score_writer.write(str(games_played) + ' games played', font=("Minecraft", 30, "bold"), align='center')

'''The square_selection function is solely responsible for listening to user input, and calling the draw_shape function based on the corresponding number key that the user pressed.'''
def square_selection():
  for x in range(0,10):
    wn.onkeypress(lambda y=x: draw_shape(y), str(x))
    wn.listen()
    
'''The quit_game function is solely responsible for calling the clear_board function if the user presses the 'q' key'''
def quit_game():
  wn.onkeypress(clear_board, "q")
  wn.listen()

'''The win_status function checks if a winning three-in-a-row combination has been made. It does this by referring to the win_combinations list, and checking the placements of the user's shapes.'''
def win_status(player):
  decision = False
  for combo in win_combinations:
    if shape_position[combo[0]] == player and shape_position[combo[1]] == player and shape_position[combo[2]] == player:
      decision = True
      win_drawer.teleport(positions[combo[0]][0], positions[combo[0]][1])
      if player == 'o':
        win_drawer.color("blue")
      else:
        win_drawer.color("red")
      win_drawer.goto(positions[combo[2]][0], positions[combo[2]][1])
      win_drawer.clear()
      break
    else:
      decision = False
  return decision

'''The tie_status function checks if there has been a tie, if the game board is full and none of the win combinations have been met'''
def tie_status():
  for position in shape_position:
    if shape_position[position] == '':
      return False
      break
  return True

'''The end_game function counts the win or tie based on the result of one round of tic-tac-toe. It then updates the total score for each player and switches the first turn of the next round to the next player.'''
def end_game(result, player):
  global shape_position
  global games_played
  global user
  global player_indicator
  global o_score
  global x_score
  games_played += 1
  score_writer.clear()
  score_writer.teleport(0, 275)
  score_writer.color("black")

  #Add the score to the player who won
  if result == 'win':
    if player == 'o':
      o_score += 1
      score_writer.color("black")
      score_writer.write("(O) " + str(o_score) + ' ~ ' + str(x_score) + ' (X)', font=("Minecraft", 20, "bold"), align='center')
    elif player == 'x':
      x_score += 1
      score_writer.color("black")
      score_writer.write("(O) " + str(o_score) + ' ~ ' + str(x_score) + ' (X)', font=("Minecraft", 20, "bold"), align='center')
  if result == 'tie':
    o_score += 0.5
    x_score += 0.5
    score_writer.color("black")
    score_writer.write("(O) " + str(o_score) + ' ~ ' + str(x_score) + ' (X)', font=("Minecraft", 20, "bold"), align='center')
  shape_drawer.clear()
  score_writer.hideturtle()

  #Reset the game
  shape_position = {1: '', 2: '', 3: '', 4: '', 5: '', 6: '', 7: '', 8: '', 9: ''}
  if games_played % 2 == 0:
    user = o
    turn_indicator('o')
  else:
    user = x
    turn_indicator('x')



#Function calls and screen initialization/persistence
square_selection()
quit_game()
wn.screensize(700, 500)
wn.bgcolor("green")
wn.mainloop()