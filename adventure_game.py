import time
import random

# --- Constants ---
MAGIC_WAND_COLORS = ['blue', 'green', 'red', 'purple', 'orange']
MAGIC_ITEMS = ['healing amulet', 'golden scarab', 'map fragment', 'ancient coin']
CREATURES = ['a cobra', 'a scorpion', 'a jackal', 'a mummy hand']

# --- Global Variables ---
total_score = 0
player_name = ''
wand_color = random.choice(MAGIC_WAND_COLORS)
found_item = random.choice(MAGIC_ITEMS)


# --- Helper Functions ---
def print_pause(*messages, seconds=2):
    for message in messages:
        print(message)
        time.sleep(seconds)


def ask_question(question, options, correct_answer):
    global total_score
    print_pause(question)
    for idx, option in enumerate(options, 1):
        print(f'{idx} - {option}')
    choice = input('Your answer (1/2/3/4): ').strip()
    while choice not in ['1', '2', '3', '4']:
        choice = input('Invalid input. Please enter 1, 2, 3, or 4: ')
    selected_option = options[int(choice) - 1].lower()
    if selected_option == correct_answer.lower():
        print_pause('✅ Correct answer!')
        total_score += 2
        return True
    else:
        print_pause('❌ Wrong answer!')
        total_score -= 2
        return False


def get_random_riddle():
    riddles = [
        (
            'What planet is known as the Red Planet?',
            ['Earth', 'Mars', 'Jupiter', 'Venus'],
            'Mars'
        ),
        (
            'What is the capital of France?',
            ['Berlin', 'Madrid', 'Paris', 'Rome'],
            'Paris'
        ),
        (
            'How many legs does a spider have?',
            ['6', '8', '10', '12'],
            '8'
        ),
        (
            'What gas do plants absorb from the atmosphere?',
            ['Oxygen', 'Carbon Dioxide', 'Nitrogen', 'Hydrogen'],
            'Carbon Dioxide'
        ),
        (
            'Which ocean is the largest?',
            ['Atlantic', 'Indian', 'Arctic', 'Pacific'],
            'Pacific'
        )
    ]
    return random.choice(riddles)


# --- Game Functions ---
def start_game():
    global total_score, player_name, wand_color, found_item
    total_score = 0
    wand_color = random.choice(MAGIC_WAND_COLORS)
    found_item = random.choice(MAGIC_ITEMS)

    player_name = input("Welcome adventurer! What's your name? ")
    print_pause(f'Welcome {player_name}! 🧝')
    print_pause('Your journey begins now...')
    print_pause("🎮 Welcome to the adventure of 'The Secret of the Pharaonic Door!'")
    print_pause("You're on an expedition in the Egyptian desert...")
    print_pause('You discovered a mysterious stone door buried in the sand.')
    print_pause('Beside it, a falcon statue stares at you.')
    print_pause(f'Your wand glows with a mysterious {wand_color} aura...')

    print('\n1 - Push the mysterious stone door')
    print('2 - Examine the falcon statue')
    choice = input('Enter 1 or 2: ')
    while choice not in ['1', '2']:
        choice = input('Invalid input. Please enter 1 or 2: ')
    if choice == '1':
        door_path()
    else:
        falcon_path()


def door_path():
    global total_score
    print_pause('You step into the dark passage... 🔦')
    print_pause('You hear strange whispers echoing around you...')
    print_pause(f'You stumble upon a {found_item}! It might help later.')
    total_score += 2
    print(f'Your current score is: {total_score}')
    ask_question(*get_random_riddle())
    sand_trap()


def falcon_path():
    print_pause('You touch the falcon statue... 🦅')
    print_pause('Its eyes glow! A scroll pops out with a message...')
    print_pause('To unlock the treasure, you must answer 3 questions correctly.')

    score = 0
    questions = [
        {
            'question': 'What is the capital of France?',
            'options': ['Madrid', 'Paris', 'Berlin', 'Cairo'],
            'correct': 'Paris'
        },
        {
            'question': 'What is the chemical symbol for water?',
            'options': ['H2O', 'O2', 'CO2', 'HO2'],
            'correct': 'H2O'
        },
        {
            'question': 'Which planet is known as the Red Planet?',
            'options': ['Earth', 'Venus', 'Mars', 'Jupiter'],
            'correct': 'Mars'
        }
    ]
    for q in questions:
        if ask_question(q['question'], q['options'], q['correct']):
            score += 1

    if score == 3:
        print_pause('🎉 Congratulations!')
        print_pause('You\'ve unlocked the Pharaonic treasure!')
        print(f'Your adventure ends here, {player_name}.')
    else:
        print_pause(f'You answered {score}/3 questions correctly.')
        print_pause('❌ GAME OVER - Better luck next time!')
    play_again()


def sand_trap():
    global total_score
    print_pause('Suddenly, the ground shifts beneath you! 🍜')
    print('1 - Stand still.')
    print('2 - Run forward.')
    choice = input('Enter 1 or 2: ')
    while choice not in ['1', '2']:
        choice = input('Invalid input. Please enter 1 or 2: ')
    if choice == '1':
        print_pause('Smart move! The sand settles.')
        total_score += 1
    else:
        print_pause('You tripped and lost supplies!')
        total_score -= 2
    print(f'Your current score is: {total_score}')
    ask_question(*get_random_riddle())
    wall_riddle()


def wall_riddle():
    print_pause('You find a wall covered in glowing hieroglyphs. 🔺')
    print_pause("It reads: 'Solve me or stay forever...'")
    ask_question(*get_random_riddle())
    snake_event()


def snake_event():
    global total_score
    creature = random.choice(CREATURES)
    print_pause(f'A {creature} appears! 😱')
    print('1 - Scare it with fire.')
    print('2 - Freeze and hope it leaves.')
    choice = input('Enter 1 or 2: ')
    while choice not in ['1', '2']:
        choice = input('Invalid input. Please enter 1 or 2: ')
    if choice == '1':
        print_pause('It runs away! Good job.')
        total_score += 2
    else:
        print_pause('It attacks! You barely survive.')
        total_score -= 3
    print(f'Your current score is: {total_score}')
    final_challenge()


def final_challenge():
    global total_score
    if total_score >= 10:
        print_pause('✨ A golden key rises from the ground...')
        print_pause('You unlock the treasure room!')
        print('🎉 YOU WIN!')
    elif total_score <= 0:
        print_pause('You collapse from exhaustion...')
        print('❌ GAME OVER')
    else:
        print_pause("You're close! One last question to unlock the chamber...")
        ask_question(
            'What is the largest planet in our Solar System?',
            ['Earth', 'Jupiter', 'Mars', 'Saturn'],
            'Jupiter'
        )
        if total_score > 0:
            print_pause('The door opens. The treasure is yours! 🎉')
            print(f'Your adventure ends here, {player_name}.')
        else:
            print('❌ GAME OVER')
    play_again()


def play_again():
    while True:
        choice = input('Do you want to play again? (yes/no): ').strip().lower()
        if choice == 'yes':
            start_game()
            break
        elif choice == 'no':
            print('Thanks for playing! Goodbye. 👋')
            break
        else:
            print("Invalid input. Please type 'yes' or 'no'.")


# --- Start the game ---
start_game()
