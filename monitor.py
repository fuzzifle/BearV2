import datetime


class BrainMonitor:


    def __init__(self, debug=False):

        self.debug = debug



    def timestamp(self):

        return datetime.datetime.now().strftime(
            "%H:%M:%S"
        )



    def debug_log(self, system, message):

        if self.debug:

            print(
                f"[{self.timestamp()}] [{system}] {message}"
            )



    def event(self, system, message):

        print(
            f"\n[{self.timestamp()}] [{system}] {message}\n"
        )