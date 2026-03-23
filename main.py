from Post import Post

all_post_archive = []

username = input("Enter your username: ")
print("Welcome to your profile,", username)

user_input = input("Enter decision (new, remove, change user, print, quit): ")

while user_input != "quit":
    if user_input == "new":
            message = input("Enter your post message: ")
                    new_post = Post(username, message)
                            all_post_archive.append(new_post)

                                elif user_input == "change user":
                                        username = input("Enter new username: ")

                                            elif user_input == "print":
                                                    for post in all_post_archive:
                                                                print(post)

                                                                    user_input = input("Enter decision (new, remove, change user, print, quit): ")


                                                                    print("Program ended.")