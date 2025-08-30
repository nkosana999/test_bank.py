def main():

    #A program that check for "hello" in a greeting or at least an "h"
    greeting = input("Greeting: ")
    print (f"${value(greeting)}")


def value(greeting):

    # A function that takes in a greeting and tharoughly check for "hello" or an "h" and return the corresponding outcome amount.
    greeting = greeting.strip(" ").lower()

    if "hello" in greeting[:6]:
        return 0
    elif "h" in greeting[:1]:
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
