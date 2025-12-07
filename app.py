import sqlite3

auth_con = sqlite3.connect("app.db")
auth_con_exe = auth_con.cursor()

#auth_con.execute("Create Table User_data(sur_name TEXT, last_name TEXT, email_address TEXT, phone_number INT, date Of Birth INT,pass_word TEXT) ")

#this functions creates when called allows users to signup by entering their credentials and 
#automaically enter the information in to the database table

# for signup
def signup():
    sur_name = str(input("Enter Your Surname_____"))
    last_name = str(input("Enter Your Last Name_____"))
    email_add = str(input("Enter Email Address______"))
    phone_no = int(input("Enter Phone Number_____"))
    Date_O_B = int(input("Enter Your Date of Birth(YY-MM-DD)_____"))
    pass_word = str(input("Enter a Strong Password_____"))

    auth_con_exe.execute("Insert Into User_data Values(?,?,?,?,?,?)",(sur_name,
                                                                  last_name,
                                                                  email_add,
                                                                  phone_no,
                                                                  Date_O_B,
                                                                  pass_word,))
    auth_con.commit()

    print(f"You are Signed Up\nWelcome {last_name} To The Most Secure Auth Network On the Planet !!!!")


# for login
def login():
    
    log_email_add = input("Enter Your Details to Login to the most Secure Authentication App\n" \
                        "Enter Your Email Address to LogIn_____")
    log_pass_word = input("Enter Your Password_____")
    try:
        show_pass = auth_con_exe.execute("Select * From User_data Where pass_word = ?",(log_pass_word,))
        pass_word_conf = show_pass.fetchone()
        pass_word_conf_1 = pass_word_conf[5]

        show_email = auth_con_exe.execute("Select * From User_data  Where email_address = ?", (log_email_add,))
        email_conf = show_email.fetchone()
        email_conf_1 = email_conf[2]
        mail_name = email_conf[1]
    except TypeError:
        print("Incorrect login credentials !!!! ")
    else:
        print(f"Welcome Back {mail_name} ")
        
# for forget password
def forgot_password():
    try:
        enter_email = input("Enter the email address associated with your account______")
        email_check = auth_con_exe.execute("Select * From User_data Where email_address = ? ", (enter_email,))
        fetch_check_mail = email_check.fetchone() 
        fetch_mail_1 = fetch_check_m
        ail[2]
    except TypeError:
        print("Thee email address you entered is not associated with any account")
    else:
        enter_pass = input("enter your new password_____ ")
        update = auth_con_exe.execute("Update User_data Set pass_word = ? Where email_address = ?",(enter_pass,enter_email, ))
        auth_con.commit()
        print("Your Password Has Been Changed Successfully")

    
    
auth = int(input("Welcome To Auth APP " \
                "\nThe No.1 Authentication Network On The Planet !-::-!"\
                "\n 1. Sign Up_____" \
                "\n 2. Log In_____" \
                "\n 3. Forgot Password________"))  

if auth == 1:
    signup()
elif auth == 2:
    login()
elif auth == 3:
    forgot_password()
else:
   print("you did not make a choice")


    























