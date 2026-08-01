# 2) Develop a Chat Bot related to your biodata with 10 conditions


print ("*"*10, "Welcome To My Bio_Data_Chatbot!", "*"*10)
while True:
    question = input("You: ").lower().strip().replace("?", "")

    if question == "hi" or question == "hello":
        print("Hello!")


    elif question == "what is your name":
        print("My Name is Jabin Memon.")

    elif question == "what is your education":
        print("I have done Masters in Education and Economics.")

    elif question == "where do you live":
        print("I live in Jamshoro Sindh")

    elif question == "what is your profession":
        print("My Profession is Teaching.")


    elif question == "what is your favorite color":
        print("My Favorite Color is Purple")

    elif question == "what are your hobbies":
        print("Reading, Coding and Watching Movies and Swimming")

    elif question == "what is your favorite food":
        print("Biryani and Pasta")

    elif question == "what is your nationality":
        print("Pakistani")

    elif question == "bye" or question == "goodbye":
        print("Goodbye!")
        break

    else:
        print("Sorry I don't understand that question.")


    

    
    

