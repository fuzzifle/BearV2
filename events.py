from queue import Queue


class EventQueue:

    def __init__(self):

        self.queue = Queue()



    def post(self, event):

        self.queue.put(event)



    def next(self):

        return self.queue.get()



    def empty(self):

        return self.queue.empty()