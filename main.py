from services.game_service import GameService
from utils.menu import menu

g = GameService()

while True:
    menu()
    ch = input("Choice: ")

    if ch == '1':
        g.play()
    elif ch == '2':
        break
    else:
        print("Invalid")