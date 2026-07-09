import os
import json
import uuid
from datetime import datetime


class EpisodicMemory:


    def __init__(self, runtime):

        self.runtime = runtime

        from config import DATA_DIR

        self.file = os.path.join(
            DATA_DIR,
            "episodic_memory.json"
        )

        self.memories = self.load()



    # -------------------------
    # Loading
    # -------------------------

    def load(self):

        os.makedirs(
            DATA_DIR,
            exist_ok=True
        )


        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    [],
                    f,
                    indent=4
                )

            return []


        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)


        except Exception as e:

            print(
                "Episodic memory load error:",
                e
            )

            return []



    # -------------------------
    # Saving
    # -------------------------

    def save(self):

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.memories,
                f,
                indent=4
            )



    # -------------------------
    # Store Experience
    # -------------------------

    def remember(
        self,
        content,
        importance=50,
        source="unknown",
        topics=None,
        metadata=None
    ):


        if not content:

            return None



        if topics is None:

            topics = []



        if metadata is None:

            metadata = {}



        # Prevent duplicates

        for memory in self.memories:

            if memory["content"].lower() == content.lower():

                memory["importance"] = max(
                    memory["importance"],
                    importance
                )

                memory["last_seen"] = str(
                    datetime.now()
                )

                self.save()

                return memory



        memory = {

            "id":
                str(uuid.uuid4()),


            "created":
                str(datetime.now()),


            "last_seen":
                str(datetime.now()),


            "content":
                content,


            "importance":
                importance,


            "source":
                source,


            "topics":
                topics,


            "metadata":
                metadata,


            "consolidated":
                False

        }


        self.memories.append(
            memory
        )


        self.save()


        print(
            "Episodic memory created:",
            content[:100]
        )


        return memory



    # -------------------------
    # Retrieval
    # -------------------------

    def recent(
        self,
        amount=10
    ):


        return self.memories[-amount:]



    def important(
        self,
        minimum=70
    ):


        return [

            memory

            for memory in self.memories

            if memory["importance"] >= minimum

        ]



    def search(
        self,
        keyword
    ):


        keyword = keyword.lower()


        results = []


        for memory in self.memories:


            text = (

                memory["content"]

                +

                " "

                +

                " ".join(
                    memory.get(
                        "topics",
                        []
                    )
                )

            ).lower()



            if keyword in text:

                results.append(
                    memory
                )


        return results



    # -------------------------
    # Consolidation Tracking
    # -------------------------

    def mark_consolidated(
        self,
        memory_id
    ):


        for memory in self.memories:


            if memory["id"] == memory_id:

                memory["consolidated"] = True

                memory["consolidated_date"] = str(
                    datetime.now()
                )

                break


        self.save()



    def get_unconsolidated(self):


        return [

            memory

            for memory in self.memories

            if not memory["consolidated"]

        ]