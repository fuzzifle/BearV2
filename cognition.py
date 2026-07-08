from datetime import datetime



class CognitiveCycle:


    def __init__(self, runtime):

        self.runtime = runtime



    def run(self):

        print(
            "\n--- Cognitive Cycle ---"
        )


        focus = self.choose_focus()


        if focus:

            self.runtime.focus.set_focus(

                focus["name"],

                focus["reason"],

                focus["score"]

            )


        else:

            print(
                "No important focus found."
            )

        self.runtime.self_reflection.evaluate()



    def choose_focus(self):


        candidates = []


        # 1. Attention items

        attention = self.runtime.attention.top(5)


        for item in attention:


            candidates.append(

                {

                "name":
                    item.name,


                "reason":
                    "attention priority",


                "confidence":
                    item.importance / 100,


                "score":
                    item.score

                }

            )



        if not candidates:

            return None



        candidates.sort(

            key=lambda x:x["score"],

            reverse=True

        )


        return candidates[0]