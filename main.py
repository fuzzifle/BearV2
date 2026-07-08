import sys
import time

from brain.manager import BrainManager


def main():

    debug = "--debug" in sys.argv


    mars = BrainManager(
        debug=debug
    )


    mars.start()


    try:

        while True:

            user_input = input("\nYou: ")


            if user_input.lower() == "exit":

                break


            mars.runtime.conversation.receive(
                user_input
            )


    except KeyboardInterrupt:

        print("\nMars shutting down...")


    finally:

        mars.stop()



if __name__ == "__main__":

    main()