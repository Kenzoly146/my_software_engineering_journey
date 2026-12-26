# A program to pratice nested if statement
gender = input("What's your gender? ")

if gender == 'boy':
    print("you are lucky you are a boy")
    height = input("Your height pls? ")
    if height == 'tall':
        print("you are a long man")
        wears = input("Do you like wears sneakers")
        if wears == 'yes':
            print("YOU ARE A BIG BOY")
        else:
            print("You are close to being big boy \nTry wearing sneakers")
    else:
        print("you are too short for this")
else:
    print("then you are a girl")