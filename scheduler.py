import time
import threading

from brain.event_types import Event



class Scheduler:


    def __init__(
        self,
        runtime
    ):

        self.runtime = runtime

        self.running = False

        self.thread = None



    def start(self):

        if self.running:
            return


        self.running = True


        self.thread = threading.Thread(

            target=self.loop,

            daemon=True

        )


        self.thread.start()



    def stop(self):

        self.running = False



    def loop(self):

        while self.running:


            time.sleep(10)


            self.runtime.events.post(

                Event(

                    type="BACKGROUND_CYCLE",

                    data={}

                )

            )