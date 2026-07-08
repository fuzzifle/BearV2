import requests
import threading
import queue
import time
from dataclasses import dataclass, field


@dataclass(order=True)
class LLMRequest:

    priority: int

    request_id: int = field(compare=False)

    prompt: str = field(compare=False)

    callback: object = field(compare=False, default=None)

    source: str = field(compare=False, default="unknown")

    created: float = field(compare=False, default_factory=time.time)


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

        self.thread = threading.Thread(

            target=self.worker,

            daemon=True

        )

        self.thread.start()


    def submit(

        self,

        prompt,

        callback=None,

        priority=50,

        source="unknown"

    ):

        self.request_counter += 1

        request = LLMRequest(

            priority=-priority,

            request_id=self.request_counter,

            prompt=prompt,

            callback=callback,

            source=source

        )

        self.queue.put(request)

        return request.request_id


    def worker(self):

        while self.running:

            request = self.queue.get()

            self.busy = True

            started = time.time()

            success = False

            try:

                result = self.ask(

                    request.prompt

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

                    "id": request.request_id,

                    "source": request.source,

                    "priority": -request.priority,

                    "duration": round(

                        finished - started,

                        3

                    ),

                    "success": success

                }

            )

            if len(self.history) > self.max_history:

                self.history.pop(0)

            self.busy = False

            self.queue.task_done()


    def ask(

        self,

        prompt

    ):

        response = requests.post(

            "http://localhost:11434/api/chat",

            json={

                "model": self.model,

                "messages": [

                    {

                        "role": "user",

                        "content": prompt

                    }

                ],

                "stream": False

            },

            timeout=120

        )

        response.raise_for_status()

        data = response.json()

        return data["message"]["content"]


    def queue_size(self):

        return self.queue.qsize()


    def stop(self):

        self.running = False