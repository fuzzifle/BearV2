import queue


class EventQueue:


    def __init__(self):

        self.queue = queue.Queue()



    def post(
        self,
        event
    ):

        self.queue.put(
            event
        )



    def wait(self):

        return self.queue.get()



    def empty(self):

        return self.queue.empty()