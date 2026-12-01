"""Solve the Tower of Hanoi and print each move in order."""


def hanoi(disks, source, auxiliary, destination):
    """Yield each move as (disk number, source peg, destination peg)."""
    if disks == 0:
        return

    # Move the smaller disks from the source to the auxiliary peg.
    yield from hanoi(disks - 1, source, destination, auxiliary)

    # Move the largest disk in this call to the destination peg.
    yield disks, source, destination

    # Move the smaller disks from the auxiliary peg to the destination.
    yield from hanoi(disks - 1, auxiliary, source, destination)


def main():
    try:
        disks = int(input("Enter the number of disks: "))
    except ValueError:
        print("Error: Enter a positive whole number.")
        return

    if disks < 1:
        print("Error: Enter a positive whole number.")
        return

    for step, (disk, source, destination) in enumerate(
        hanoi(disks, "A", "B", "C"), start=1
    ):
        print(f"Step {step}: Move disk {disk} from {source} to {destination}.")

    print(f"Total moves: {2 ** disks - 1}")


if __name__ == "__main__":
    main()