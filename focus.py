import time



class FocusManager:


    def __init__(self, runtime):

        self.runtime = runtime

        self.current = None

        self.reason = None

        self.confidence = 0

        self.strength = 0

        self.last_change = time.time()



    def consider(
        self,
        name,
        reason,
        importance
    ):


        now = time.time()


        # No current focus
        if self.current is None:

            self.set_focus(

                name,

                reason,

                importance

            )

            return



        # Same focus reinforces it

        if self.current == name:

            self.strength = min(

                self.strength + 5,

                100

            )

            self.save()

            return



        # Current focus slowly weakens

        elapsed = now - self.last_change


        decay = elapsed / 300


        current_strength = max(

            self.strength - decay,

            0

        )


        # Switching rule

        if importance > current_strength + 20:


            self.set_focus(

                name,

                reason,

                importance

            )


        else:

            print(

                "Maintaining focus:",

                self.current

            )



    def set_focus(
        self,
        name,
        reason,
        strength
    ):


        old = self.current


        self.current = name

        self.reason = reason

        self.strength = strength

        self.confidence = strength / 100

        self.last_change = time.time()



        if old != name:

            print()

            print(
                "FOCUS CHANGED:"
            )

            print(
                old,
                "->",
                name
            )

            print(
                "Reason:",
                reason
            )



        self.save()
        self.runtime.self_model.update_focus(

            {

                "name":
                self.current,

                "strength":
                self.strength

    }

)



    def get_focus(self):

        return {

            "name":
                self.current,

            "strength":
                self.strength,

            "reason":
                self.reason

        }



    def save(self):

        state = {

            "current_focus":
                self.current,

            "focus_reason":
                self.reason,

            "focus_strength":
                self.strength

        }


        self.runtime.persistence.save_brain_state(
            state
        )