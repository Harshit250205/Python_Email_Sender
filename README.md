# ✉️ Python Email Sender with Voice Confirmation

This project is a **Python-based email sender** that can send emails to **multiple recipients** and provides **voice confirmation** using `pyttsx3`.  
It’s ideal for beginners and college projects.

 ----------- 

## ⚡ Features

- 📧 Send emails to multiple recipients  
- 📝 Customize the subject and body of emails  
- 🔊 Voice confirmation using `pyttsx3`  
- 🔒 Safe for GitHub push (uses placeholders for email and App Password)  
- 🛠 Easy to configure and run  

--------

## 🛠 Requirements

- Python 3.x  
- Libraries:  
```bash
pip install pyttsx3

** Gmail account with App Password (2-Step Verification required)

 ----------- 

⚙️ Setup
    -Generate a Gmail App Password
        .Google Account → Security → Turn ON 2-Step Verification
        .App Passwords → Select App: Mail → Select Device: Other → Generate
        .Copy the 16-character App Password

    -Update placeholders in the code
        .server.login('Sender Email Id', 'App Password') 
        .server.sendmail('Sender Email Id', listadd, message)

        Sender Email Id → Your Gmail address
        App Password → 16-digit generated password
        listadd → Receiver email addresses

    -Optional: Add multiple recipients in the listadd list

 ----------- 

▶️ How to Run
        Open the project folder in Terminal/Command Prompt
        Run the command:
        python main.py

        -Output:
            Console prints "Send Email Successful"
            Voice confirmation 🔊 is played    

 ----------- 

⚠️ Safety Tips
        Never push real credentials to a public GitHub repository
        Use a .env file to store credentials securely
        Always use placeholders in public repos            

 ----------- 
          
## Recommended Folder Structure
    
EmailSenderProject/
│
├─ main.py            # Python code
├─ README.md          # Project description
├─ requirement.txt    # requirement library    



---------

📄 License

MIT License

This version is **ready-to-copy**, contains all the setup instructions, safety notes, features, folder structure, and environment variable guidance.  

If you want, I can also make a **complete ready-to-push GitHub folder** with `main.py`, `.env template`, `.gitignore`, and this README.md, fully safe and functional.  

Do you want me to do that?

    ---------------
    ---------------

Author..

Harshit(BCA Student)..!