from Post import Post

all_post_archive = []

username = input("Enter your username: ")
print("Welcome to your profile,", username)

user_input = input("Enter decision (new, remove, change user, print, quit): ")

while user_input != "quit":
    user_input = input("Enter decision (new, remove, change user, print, quit): ")