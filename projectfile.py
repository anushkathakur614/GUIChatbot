import tkinter as tk
from datetime import datetime
#entry :- input box hai
#chat:-output box hai
#Function to send message
def send_message(event=None):
  user_msg=entry.get().lower().strip() #entry.get() se hum inputbox se user ka input leke yaha user_msg variable mai store kr rahe hai.
  if not user_msg.strip():
       return
  user_msg = user_msg.lower().strip()
  print("usertyped:",user_msg)
  chat.insert(tk.END,"You:"+ user_msg +"\n") #chat.insert() se hum user ka input outpu box(text widge) mai add kr rahe hai.
  if "hello"in user_msg:
        bot_response = "Hello!👋 How can I help you?"
  elif "how are you"in user_msg:
       bot_response = "i am fine😊,how about you🤗"
  elif "who are you"in user_msg:
        bot_response = "I am you chatbot🤖."
  elif "which courses you provide"in user_msg:
        bot_response = "You can learn Python,C++,HTML,CSS😊."
  elif "what time is it now"in user_msg:
        bot_response = "current time is⌚" + datetime.now().strftime("%H:%M:%S")
  elif "bye"in user_msg:
        bot_response = "Goodbye!👋"
  else:
        bot_response = "Sorry, I don't understand😓."
  chat.insert(tk.END,"Bot:"+ bot_response +"\n") # yaha hum chat.insert() se ab bot ka respose bhi output box(text widge) mai add kr rahe hai
  chat.yview(tk.END) #auto scroll in y axis that's why yview
  entry.delete(0,tk.END) #entry.delete(start_index,end_index) se hum input box ko empty kr rahe hai.

#Clear chat function...(yeh function pure chat box(text widge) ko clear krne ke liye hai.)
def clear_chat():
     chat.delete("1.0",tk.END) # yaha chat.delete(start_index,end_index) or"1.0" ka matalb hai line=1 and column=0 se end tak

#GUI...
root=tk.Tk() # yeh line ki humare GUI window ko create krti hai jata hum iska naam root rkh rahe hai
root.title("Advanced Chatbot🤖")
root.geometry("400x500")
#Chat area...
chat=tk.Text(root,height=20,width=45) # yeh line hi hamare chatbox(text widge) ko create krti hai.
chat.pack(pady=10) # yeh line humare chatbox ko window pr place krti hai ya keh skte hai display krti hai.
#Entry box...
entry=tk.Entry(root,width=30) # yeh line humare input box ko create krti hai.
font=("Arial",12) # yeh humare input text ke font or size ko set krta hai
entry.pack(pady=5) # yeh line humare input box ko window pr place krta hai
#Bind Entry key...
entry.bind("<Return>",send_message)
#Button Frame...
frame = tk.Frame(root,bg="#1e1e1e")
frame.pack()
#Send button
send_btn=tk.Button(frame,text="Send",width=10,bg="#4CAF50",fg="white",command=send_message)
send_btn.grid(row=0,column=0,padx=5)

#Clear Button
clear_btn=tk.Button(frame,text="Clear",width=10,bg="#f44336",fg="white",command=clear_chat)
clear_btn.grid(row=0,column=0,padx=5)

root.mainloop()