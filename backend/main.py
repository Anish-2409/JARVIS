assistant= "JARVIS"
from assistant import get_response
from memory import init_db ,save_message, get_recent_messages , clear_history
print("Welcome Back Sir\nWhere should we start")
short_mem=[]
init_db()
records = get_recent_messages(10)
for record in records:
    sql_stor={}
    sql_stor["role"]=record[1]
    sql_stor["content"]=record[2]
    short_mem.append(sql_stor)

while True:
    user_input = input("You: ").strip()
    if user_input.lower() == "exit":
        print(" shutting down.....")
        break
    if not user_input:
        continue 
    if user_input.lower() == "clear":
            clear_history()
            short_mem.clear()
            print("memory cleared")
            continue
    dic_user={"role" : "user" , "content": user_input}
    short_mem.append(dic_user)
    save_message("user", user_input)
    response=get_response(user_input , short_mem)
    dic_jarvis={"role": "assistant","content": response}
    short_mem.append(dic_jarvis)
    save_message("assistant", response)
    print(f"{assistant}: {response}")

    while len(short_mem)>10:
        removed=False
        for i in range(len(short_mem)-1):
            if short_mem[i]["role"]=="user" and short_mem[i+1]["role"]=="assistant":
                del short_mem[i:i+2]
                removed=True
                break
        if not removed:
            break 