import random

def play():
    user=input("Enter your choice (rock,paper,scissors):").lower()
    computer=random.choice(['rock','paper','scissors'])

    if user==computer:
        return f'You chose {user}, computer chose {computer}. It\'s a tie!'
    
    if is_win(user,computer):
        return f'You chose {user}, computer chose {computer}. You win!'
    
    
    return f'You chose {user}, computer chose {computer}. You lose!'


def is_win(player, opponent):
    # return true if player wins
    if (player == 'rock' and opponent == 'scissors') or \
       (player == 'paper' and opponent == 'rock') or \
       (player == 'scissors' and opponent == 'paper'):
        return True
    return False

print(play())