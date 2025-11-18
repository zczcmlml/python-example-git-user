"""Example script demonstrating usage of emoji-printer from GitHub."""

from emoji_printer import print_random_emoji
from emoji_printer.emoji_printer import get_random_emoji


def main():
    """Demonstrate using the emoji-printer package installed from GitHub."""
    print("=" * 50)
    print("Using emoji-printer from GitHub!")
    print("=" * 50)

    print("\n1. Print some random emojis:")
    for i in range(3):
        emoji = print_random_emoji()
        print(f"   Random emoji #{i+1}: {emoji}")

    print("\n2. Create a message with random emojis:")
    emoji1 = get_random_emoji()
    emoji2 = get_random_emoji()
    emoji3 = get_random_emoji()
    print(f"   {emoji1} Hello from python-example-git-user! {emoji2}{emoji3}")

    print("\n3. Generate an emoji collection:")
    collection = [get_random_emoji() for _ in range(15)]
    print(f"   {' '.join(collection)}")

    print("\n" + "=" * 50)
    print("Package successfully installed from GitHub!")
    print("=" * 50)


if __name__ == "__main__":
    main()
