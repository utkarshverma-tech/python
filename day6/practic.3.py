spam1 ="Make a lot of money" 
spam2 ="buy now"
spam3 ="click this"  
spam4 = "limited time offer"
spam5 = "act fast"
spam6 = "winner"
spam7 ="congratulations" 
spam8 ="free gift" 
message = input("Enter your message: ").lower()
if spam1 in message or spam2 in message or spam3 in message or spam4 in message or spam5 in message or spam6 in message or spam7 in message or spam8 in message:
    print("This message is spam")
else:
    print("This message is not spam")