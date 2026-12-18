import tkinter as tk
from tkinter import messagebox
from tkinter import NORMAL, DISABLED
import socket
import json
import threading

HOST = '127.0.0.1'
PORT = 9090

class ChatClient:

    def __init__(self):

        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.socket.connect((HOST, PORT))

        self.root = tk.Tk()

        self.label = tk.Label(self.root, text="Chat Room",font=('Arial', 20))
        self.label.pack(pady=10)

        self.usernameFrame = tk.Frame(self.root)
        self.usernameFrame.pack(pady=10)

        self.nameLabel = tk.Label(self.usernameFrame, font=('Arial', 16), text="Username", width=10)
        self.nameLabel.pack(pady=10, side="left")
        
        self.nameTextBox = tk.Text(self.usernameFrame, font=('Arial', 16), height=1, width=20)
        self.nameTextBox.pack(pady=10, side="left")

        self.chatTextBox = tk.Text(self.root, font=('Arial', 16), height=10, state='disabled')
        self.chatTextBox.pack(padx=5, pady=10)

        
        self.messageFrame = tk.Frame(self.root)
        self.messageFrame.pack(pady=10)

        self.messageTextBox = tk.Text(self.messageFrame, font=('Arial', 16), height=2)
        self.messageTextBox.pack(padx=5, pady=10, side='left')

        self.sendButton = tk.Button(self.messageFrame, font=('Arial', 16), text="Send", command=self.handleSend)
        self.sendButton.pack(padx=5, pady=10, side='left')

        self.root.protocol("WM_DELETE_WINDOW", self.onClosing)

        t = threading.Thread(target=self.handleReceivingMessages, daemon=True)
        t.start()

        self.root.mainloop()

    def handleReceivingMessages(self):
        try:
            while True:
                recv = self.socket.recv(1024).decode()

                if not recv:
                    break

                msg = json.loads(recv)

                self.chatTextBox["state"] = NORMAL
                self.chatTextBox.insert(tk.END, f"{msg['user']}: {msg['message']}\n")
                self.chatTextBox["state"] = DISABLED
        except:
                print(f"{self.socket} disconnected")
                
                

    def handleSend(self):
        message = self.messageTextBox.get('1.0', tk.END).strip('\n')
        username = self.nameTextBox.get('1.0', tk.END).strip('\n')

        if (message == ''):
            messagebox.showinfo(title="Error Sending Message", message="Message Field empty")
            return

        if (username == ''):
            messagebox.showinfo(title="Error Sending Message", message="username Field empty")
            return

        msg = {"user": username, "message": message}

        msg_str = json.dumps(msg)

        self.socket.send(msg_str.encode('utf-8'))
        self.messageTextBox.delete(1.0 , tk.END)


    def onClosing(self):
        self.socket.close()
        self.root.destroy()


c = ChatClient()