
queue = [
    ("Tony Stark", "Back In Black"),
    ("Thor", "Immigrant Song"),
    ("Peter Parker", "Sunflower"),
    ("Steve Rogers", "Fortunate Son"),
    ("Natasha Romanoff", "Bad Reputation"),
    ("Peter Quill", "Come and Get Your Love"),
    ("Loki", "The Devil Went Down to Georgia"),
    ("Wanda Maximoff", "Running Up That Hill"),
    ("Deadpool", "Bye Bye Bye"),
    ("Rocket Raccoon", "Hooked on a Feeling")
]

def show_queue(queue):

    if len(queue) == 0:
        print("The queue is currently empty.")

    else:
        print("[The queue goes here]")
        print()
        print("Current queue:")
        print()

        for x, singer in enumerate(queue):
            name, song = singer
            print(f"{x + 1}. {name} - {song}")


def prompt_for_singer():

    name = input("Name: ").strip().title()
    song = input("Song: ").strip().title()

    return name, song


def add_singer(queue):

    name, song = prompt_for_singer()

    if name == "" or song == "":
        print("Oops! I need a name and a song to add someone to the queue.")
        return

    queue.append((name, song))

    print()
    print(f"Added {name} to the queue.")


def next_singer(queue):

    if len(queue) == 0:
        print("Oops! There's no one left to call up!")
        return

    name, song = queue.pop(0)

    print(f"Now up: {name} - {song}")


def move_to_top(queue):

    if len(queue) <= 1:
        print("You need at least two singers in the queue to move someone to the top.")
        return

    try:
        x = int(input("Who do you want to move to the top? Enter a number: "))

    except ValueError:
        print()
        print("Please enter a valid number.")
        return

    if x < 1 or x > len(queue):
        print(f"There's no singer at position {x}.")
        return

    print()

    singer = queue.pop(x - 1)
    queue.insert(0, singer)

    print(f"Moved {singer[0]} to the top of the queue!")


def remove_singer(queue):

    name = input("Who do you want to remove? ").strip().title()

    print()

    for singer in queue:

        if singer[0] == name:
            queue.remove(singer)
            print(f"Removed {name} from the queue.")
            return

    print(f"There is no name {name} in the queue.")


def run_app(queue):

    print("=" * 44)
    print("Welcome to Sing Out: A Karaoke Queue Manager")
    print("=" * 44)

    is_running = True

    while is_running:

        show_queue(queue)

        print()
        print("Options: add/next/top/remove/quit")

        command = input("> ").strip().lower()

        if command == "quit":
            is_running = False
            print("Goodnight!")

        elif command == "add":
            add_singer(queue)

        elif command == "next":
            next_singer(queue)

        elif command == "top":
            move_to_top(queue)

        elif command == "remove":
            remove_singer(queue)

        else:
            print(f"Sorry, I don't know the command '{command}'")


run_app(queue)
