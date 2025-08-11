"""
This is a script that runs a game of Rock, Paper, Scissors

Author: Jamie Mclees
Date 8/10/2025
"""

import random
import time
import pygame



def play_the_game(user_input):
    """
    Return: User's score as an int

    Take the user's input and deliver them the results.

    Parameter:
        user_input (str): user's choice for game round
    """
    assert type(user_input) == int, 'USER INPUT IS NOT A AN INT'

    score = 0
    computer_play = generate_random_int()
    computer_chooses = str(computer_play)
    print(f'COMPUTER CHOOSES:')
    time.sleep(1)
    print('THINKING...HOLD YOUR HORSES')
    time.sleep(1)
    print(f'\nCOMPUTER SAYS:  {computer_chooses.replace("0", "ROCK").replace("1", "PAPER").replace("2", "SCISSORS")}\n\n')
    print(f'SUSPENSEFUL MUSIC DURING BATTLE!!!\n')
    time.sleep(1.5)
    print('\nRESULTS...\n')
    time.sleep(1)
    if user_input == 0:
        if computer_play == 0:
            print('DRAW')
        elif computer_play == 1:
            print('YOU LOSE - PAPER BEATS ROCK!')
            score -= 1
        elif computer_play == 2:
            print('YOU WIN - ROCK BEATS SCISSORS!')
            score += 1
    elif user_input == 1:
        if computer_play == 0:
            print('YOU WIN - PAPER BEATS ROCK!')
            score += 1
        elif computer_play == 1:
            print('DRAW')
        elif computer_play ==  2:
            print('YOU LOSE - SCISSORS CUT PAPER!')
            score -= 1
    elif user_input == 2:
        if computer_play == 0:
            print('YOU LOSE - ROCK BEATS SCISSORS!')
            score -= 1
        elif computer_play == 1:
            print('YOU WIN - SCISSORS CUTS PAPER!')
            score += 1
        elif computer_play ==  2:
            print('DRAW')
    return score

def generate_random_int(first=0, second=2):
    """
    Return: Random integer between 0 and 2

    Parameter:
        first - use 0 by default but method will allow other numbers
        second - use 2  by default but method will allow other numbers
    """
    return random.randint(first, second)

def get_user_input():
    """
    Return: Request user to choose what they'd like to play for game round

    Make sure that user's input matches a letter 'r,p, or s' upper or lowercase
    If user fails to choose one of these, use random in generator to get one for them.

    Parameter:
        None
    """
    user_play = input('\n\nRock, Paper or Scissors?  ')
    user_must_choose = True
    while user_must_choose:
        if user_play == '':
            print('WHOA - WANT DO TRY THAT AGAIN?!?!?!')
            user_play = 'start over'
        elif 'R' in user_play[0].upper():
            user_play = 0
            user_must_choose = False
        elif 'P' in user_play[0].upper():
            user_play = 1
            user_must_choose = False
        elif 'S' in user_play[0].upper():
            user_play = 2
            user_must_choose = False
        elif 'Q' in user_play[0].upper():
            user_play = 'to quit'
            user_must_choose = False
        else:
            print('YOUR CHOICE MAKES NO SENSE - LET ME CHOOSE FOR YOU!')
            time.sleep(1)
            user_play = generate_random_int()
            user_must_choose = False
    return user_play

if __name__ == '__main__':
    pygame.init()
    win_sound = pygame.mixer.Sound('wave.wav')
    lose_sound = pygame.mixer.Sound('wave.wav')
    draw_sound = pygame.mixer.Sound('wave.wav')
    user_score = 0
    draw = 0
    computer_wins = 0
    gameplay = True
    gameplay_dict = {
        'Rock Wins': 0,
        'Paper Wins': 0,
        'Scissors Wins': 0,
    }
    while gameplay:
        # rock_paper_or_scissors = get_user_input()
        rock_paper_or_scissors = generate_random_int()
        string = str(rock_paper_or_scissors)
        if 'start over' in string:
            continue
        print(f'YOU CHOSE: ' f'\n{string.replace("0", "ROCK").replace("1", "PAPER").replace("2", "SCISSORS").upper()}')
        if rock_paper_or_scissors == 'to quit':
            input('Thank You - Please Come Again')
            gameplay = False
            break
        result_of_game = play_the_game(rock_paper_or_scissors)
        if result_of_game == 1:
            user_score += 1
            win_sound.play(loops=1, maxtime=600)
        elif result_of_game == 0:
            draw += 1
            draw_sound.play(loops=1, maxtime=600)
        elif result_of_game == -1:
            computer_wins += 1
            lose_sound.play(loops=1, maxtime=600)

        print(f'Wins:   {user_score} \nLosses: {computer_wins} \nDraws:  {draw}')


