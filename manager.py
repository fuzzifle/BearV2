import threading
import time

from brain.runtime import Runtime


class BrainManager:

    def __init__(self, debug=False):

        self.runtime = Runtime(debug)

        self.running = False

        self.threads = []



    # -------------------------
    # Startup
    # -------------------------

    def start(self):

        if self.running:
            return

        self.running = True

        self.runtime.status = "Initializing"

        print("Initializing Mars...")

        # Build memory index

        self.runtime.loader.build_index()
        self.runtime.scheduler.start()

        print(
            f"Indexed {len(self.runtime.loader.index)} memory files."
        )

        # Start background systems

        self.start_thread(
            self.event_loop,
            "Event Loop"
        )

        self.start_thread(
            self.scheduler_loop,
            "Scheduler"
        )

        self.runtime.status = "Ready"

        print("Mars is online.")



    def stop(self):

        self.running = False



    # -------------------------
    # Thread Helper
    # -------------------------

    def start_thread(
        self,
        target,
        name
    ):

        thread = threading.Thread(
            target=target,
            daemon=True,
            name=name
        )

        thread.start()

        self.threads.append(thread)



    # -------------------------
    # Event Interface
    # -------------------------

    def post_event(
        self,
        event
    ):

        self.runtime.events.post(event)



    # -------------------------
    # Event Loop
    # -------------------------

    def event_loop(self):

        while self.running:

            event = self.runtime.events.next()

            try:

                self.process_event(
                    event
                )

            except Exception as e:

                print(
                    "Event Error:",
                    e
                )



    # -------------------------
    # Scheduler
    # -------------------------

    def scheduler_loop(self):

        while self.running:

            time.sleep(5)

            self.runtime.status = "Idle"



    # -------------------------
    # Event Dispatcher
    # -------------------------

    def process_event(
        self,
        event
    ):


        if event.type == "USER_MESSAGE":


            self.runtime.conversation.receive(

                event.data["text"]

            )


        elif event.type == "BACKGROUND_CYCLE":


            self.background_cycle()



        else:

            print(
                "Unhandled event:",
                event.type
        )

        
    def background_cycle(self):
        self.runtime.cognition.run()
        print(
            "Brain cycle running..."
    )


        self.runtime.attention.decay()


        focus = self.runtime.attention.top(1)


        if focus:

            self.runtime.focus.set_focus(

            focus[0].name,

            "highest attention",

            focus[0].importance / 100

    )


        if focus:

            self.runtime.current_focus = focus[0].name


            print(
                "Current focus:",
                self.runtime.current_focus
        )
        else:

            self.runtime.current_focus = None
        
        self.runtime.persistence.save_brain_state(

    {

        "current_focus":
            self.runtime.current_focus,


        "active_goal":
            self.runtime.active_goal

    }

    )
        self.runtime.persistence.save_attention(

        self.runtime.attention.serialize()

)   
        
    