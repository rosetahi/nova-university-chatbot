def chatbot():
    print(" Welcome to Nova University Chatbot!")
    print("Type 'exit' or 'bye' to end the conversation.\n")

    while True:
        user_input = input("You: ").lower()

        # 1. Greeting Intent
        if user_input in [ "hello", "hey"]:
            print("Bot: Hello  Welcome to Nova University!")
            print("Bot: I’m here to help you with the courses offered , admissions, fees, and location.")

        # 2. Courses Intent
        elif "course" in user_input or "program" in user_input:
            print("Bot: Nova University offers a variety of programs ")
            print("Bot: These include Information Technology, Business Administration, Education, and Nursing.")
        

        # 3. Admission Intent (WITH CONTACT INFORAMTION)
        elif "apply" in user_input or "admission" in user_input:
            print("Bot: You need to fill out the online application form and upload your academic documents.")
            print("Bot: If you need help,you may feel free to contact us at:")
            print("Bot: call +254 700 000 000")

        # 4. Fees Intent
        elif "fee" in user_input or "cost" in user_input:
            print("Bot: Fees depend on the course you choose ")

        # 5. Location Intent
        elif "location" in user_input or "where" in user_input:
            print("Bot: Nova University is located in Nairobi, Kenya ")

        # Exit Condition
        elif user_input in ["bye", "exit"]:
            print("Bot: Thank you for chatting with Nova University! ")
            print("Bot: We hope to see you soon. Goodbye ")
            break

        # Fallback Response
        else:
            print("Bot: Hmm  I didn’t quite understand that.")
            print("Bot: You can ask me about courses, admissions, fees, or location.")

# Run the chatbot
chatbot()