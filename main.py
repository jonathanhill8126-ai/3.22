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

    elif user_input == "remove":
        print("Your posts:")

        index = 0
        for post in all_post_archive:
            print(index, post)
            index = index + 1

        choice = int(input("Enter the index of the post to remove: "))

        if choice >= 0 and choice < len(all_post_archive):
            del all_post_archive[choice]
            print("Post removed.")
        else:
            print("Invalid index.")

    elif user_input == "change user":
        username = input("Enter new username: ")

    elif user_input == "print":
        for post in all_post_archive:
            print(post)

    user_input = input("Enter decision (new, remove, change user, print, quit): ")

print("Program ended.")