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


        #
        # No current focus
        #

        if self.current is None:

            self.set_focus(
                name,
                reason,
                importance
            )

            return



        #
        # Same focus
        #

        if self.current == name:

            self.strength = min(

                self.strength + 3,

                100

            )

            self.save()

            return



        #
        # Natural focus decay
        #

        elapsed = now - self.last_change


        decay = elapsed / 120


        self.strength = max(

            self.strength - decay,

            0

        )


        #
        # Switching threshold
        #

        if importance > self.strength + 10:


            self.set_focus(

                name,

                reason,

                importance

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

        self.strength = min(

            strength,

            100

        )

        self.confidence = self.strength / 100

        self.last_change = time.time()



        if old != name:

            if self.runtime.monitor.debug:

                print()

                print(
                    "FOCUS CHANGED:",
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

        self.runtime.persistence.save_brain_state(

            {

                "current_focus":
                    self.current,

                "focus_reason":
                    self.reason,

                "focus_strength":
                    self.strength

            }

        )