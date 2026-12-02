def get_response(user_input , short_mem):
    if user_input.lower() == "hello":
        return "Hello , How can I help you Sir "
    elif user_input.lower() == "how are you" :
        return "I'm fine , How about you Sir? "
    elif user_input.lower()=="what did i say before":
        if short_mem!=[]:
            skipped_current=False
            for i in reversed(short_mem):
                if i['role']=="user" and not skipped_current:
                    skipped_current=True
                    continue
                if i['role']=="user" and skipped_current: 
                    return f"the previous message is {i['content']}"
            return f"there is no previous history"
        else:
            return f"there is no previous history"
    else:
        return f'I have received a message from you "{user_input}"'
