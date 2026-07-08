import datetime


class BrainLogger:


    def __init__(self, verbose=False):

        self.verbose = verbose



    def log(self, category, message):

        timestamp = datetime.datetime.now().strftime(
            "%H:%M:%S"
        )


        if self.verbose:

            print(
                f"[{timestamp}] [{category}] {message}"
            )



    def important(self, category, message):

        timestamp = datetime.datetime.now().strftime(
            "%H:%M:%S"
        )


        print(
            f"\n[{timestamp}] [{category}] {message}\n"
        )