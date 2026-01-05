winner = 0

i = 0
while i < 3:
    while winner == 0:
        user1 = input("choose r,p,s ??")
        user2 = input("choose r,p,s ??")

    # if user1 == user2:
    #     print("try again")

    # elif user1 == "r":
    #     user2 == "p"
    #     winner = user1

    # elif user1 == "r":
    #     user2 == "s"
    #     winner = user1

    # elif user1 == "p":
    #     user2 == "r"
    #     winner = user1

    # elif user1 == "p":
    #     user2 == "s"
    #     winner = user2

        if user1 == user2:
            print("try again")
            winner = 0
        elif user1 == 'r':
            if user2 == 'p':
                winner = 2
            else:
                winner = 1
        elif user1 == 'p':
            if user2 == 's':
                winner = 2
            else:
                winner = 1
        elif user1 == 's':
            if user2 == 'r':
                winner = 2
            else:
                winner = 1

    if winner == 1:
        print("*******************")
        print("*** User 1 Wins ***")
        print("*******************")

    elif winner == 2:
        print("*******************")
        print("*** User 2 Wins ***")
        print("*******************")
    break
i += 1
