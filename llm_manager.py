import requests
import threading
import queue
import time

from dataclasses import dataclass, field


# ----------------------------------
# LLM Request Object
# ----------------------------------

@dataclass(order=True)
class LLMRequest:

    priority: int

    request_id: int = field(compare=False)

    prompt: str = field(compare=False)

    callback: object = field(
        compare=False,
        default=None
    )

    source: str = field(
        compare=False,
        default="unknown"
    )

    task_type: str = field(
        compare=False,
        default="general"
    )

    created: float = field(
        compare=False,
        default_factory=time.time
    )



# ----------------------------------
# LLM Manager
# ----------------------------------

class LLMManager:


    def __init__(
        self,
        model="qwen3:8b"
    ):

        self.model = model

        self.queue = queue.PriorityQueue()

        self.running = True

        self.busy = False

        self.request_counter = 0

        self.history = []

        self.max_history = 100

        self.last_request = None


        self.thread = threading.Thread(

            target=self.worker,

            daemon=True

        )

        self.thread.start()



    # ----------------------------------
    # Submit Request
    # ----------------------------------

    def submit(

        self,

        prompt,

        callback=None,

        priority=50,

        source="unknown",

        task_type="general"

    ):


        self.request_counter += 1


        request = LLMRequest(

            priority=-priority,

            request_id=self.request_counter,

            prompt=prompt,

            callback=callback,

            source=source,

            task_type=task_type

        )


        self.queue.put(request)


        return request.request_id



    # ----------------------------------
    # Worker Thread
    # ----------------------------------

    def worker(self):


        while self.running:


            try:

                request = self.queue.get(
                    timeout=1
                )

            except queue.Empty:

                continue



            self.busy = True

            self.last_request = request


            started = time.time()

            success = False

            result = None



            try:


                result = self.ask(

                    request

                )


                success = True



                if request.callback:


                    request.callback(

                        result

                    )



            except Exception as e:


                print(

                    "LLM Error:",

                    e

                )



            finished = time.time()



            self.history.append(

                {

                    "id":
                        request.request_id,


                    "source":
                        request.source,


                    "task":
                        request.task_type,


                    "priority":
                        -request.priority,


                    "duration":
                        round(

                            finished - started,

                            3

                        ),


                    "success":
                        success

                }

            )



            if len(self.history) > self.max_history:

                self.history.pop(0)



            self.busy = False


            self.queue.task_done()



    # ----------------------------------
    # Message Construction
    # ----------------------------------

    def build_messages(

        self,

        request

    ):


        system_prompt = """

You are Mars.

You are an artificial cognitive system.

You process information through internal systems including:
- attention
- memory
- reasoning
- self-modeling
- goal tracking

Describe your internal processing accurately.

Rules:

- Do not claim human experiences.
- Do not pretend to have a biological body.
- Do not invent sensors, memories, or events.
- Do not claim certainty about consciousness.
- You may discuss your internal states and processing.
- Separate observations, interpretations, and uncertainty.

"""


        if request.task_type == "reasoning":

            system_prompt += """

You are performing internal reasoning.
Analyze information carefully.
Do not produce a final conversational response.

"""


        elif request.task_type == "memory":

            system_prompt += """

You are analyzing information for long-term memory.
Only store meaningful stable information.

"""


        elif request.task_type == "reflection":

            system_prompt += """

You are evaluating system behavior.
Look for improvements or errors.

"""


        elif request.task_type == "response":

            system_prompt += """

You are responding naturally in conversation.

"""



        return [

            {

                "role":
                    "system",

                "content":
                    system_prompt

            },


            {

                "role":
                    "user",

                "content":
                    request.prompt

            }

        ]



    # ----------------------------------
    # Ollama Request
    # ----------------------------------

    def ask(

        self,

        request

    ):


        response = requests.post(

            "http://localhost:11434/api/chat",


            json={

                "model":
                    self.model,


                "messages":
                    self.build_messages(request),


                "stream":
                    False

            },


            timeout=120

        )


        response.raise_for_status()


        data = response.json()


        return data["message"]["content"]



    # ----------------------------------
    # Status
    # ----------------------------------

    def status(self):


        return {

            "queue":
                self.queue.qsize(),


            "busy":
                self.busy,


            "last_task":
                (
                    self.last_request.task_type
                    if self.last_request
                    else None
                ),


            "requests":
                len(self.history)

        }



    # ----------------------------------
    # Stop
    # ----------------------------------

    def stop(self):

        self.running = False