import json


class CognitiveCycle:

    """
    Mars' cognition.

    Responsibilities:

    - Understand the newest experience.

    - Update internal understanding.

    - Choose what deserves attention.

    - Hand decisions to the Decision Engine.

    Cognition NEVER decides actions.

    It only thinks.
    """

    def __init__(self, runtime):

        self.runtime = runtime


    # ==========================================================
    # Main Loop
    # ==========================================================

    def run(self):

        print("\n--- Cognitive Cycle ---")

        context = self.collect_context()
        print("\nCOGNITION CONTEXT")
        print(json.dumps(context, indent=2))

        prompt = self.build_prompt(context)

        self.runtime.llm.submit(

            prompt,

            callback=self.process,

            priority=40,

            source="cognition"

        )


    # ==========================================================
    # Collect Context
    # ==========================================================

    def collect_context(self):

        experience = getattr(
            self.runtime,
            "current_experience",
            None
        )

        # Only expose what Mars could actually perceive.
        perceived_experience = None

        if experience:

            perceived_experience = {

                "speaker": experience.get("speaker"),

                "message": experience.get("message"),

                "type": experience.get("type")

            }

        context = {

            "experience":

                perceived_experience,

            "beliefs":

                self.runtime.beliefs.beliefs[-5:],

            "relevant_memories":

                self.runtime.working_memory.latest(5),

            "open_questions":

                self.runtime.uncertainty.get_open_questions(),

            "goal":

                getattr(
                    self.runtime,
                    "active_goal",
                    None
                )

        }

        return context


    # ==========================================================
    # Prompt
    # ==========================================================

    def build_prompt(self, context):

        context_text = json.dumps(context, indent=2)

        prompt = """
            You are Mars.

            You are privately thinking.

            You are NOT speaking.

            You are NOT responding.

            You are updating your own understanding.

            The newest experience is the reason this thinking cycle exists.

            Always begin with the newest experience.

            Only use memories when they help explain the newest experience.

            The information below is everything you currently perceive.

            The first object ("experience") is the newest event.

            Start there.

            Do not analyze anything that is not present in the experience, memories, beliefs, or open questions.
            --------------------------------------------------

            <<CONTEXT>>

            --------------------------------------------------

                Think in this order:

            1. What just happened?

            2. What facts were directly observed?

            3. Which memories are actually relevant?

            4. Did any beliefs become stronger?

            5. Did any beliefs become weaker?

            6. What is still genuinely uncertain?

            7. Is that uncertainty important enough to investigate?

            Rules:

            - Never invent facts.
            - Never invent hidden meanings.
            - Every thought must be supported by evidence.
            - Every observation must come directly from evidence.
            - Every question must arise from evidence.
            - Small experiences should produce small thoughts.
            - If there is not enough evidence, remain uncertain.

                Return ONLY valid JSON.

            {
                "thoughts":[
                    "..."
                ],

                "observations":[
                    "..."
                ],

                "questions":[
                    {
                        "question":"",
                        "importance":0.0,
                        "reason":""
                    }
                ],

                    "contradictions":[
                    "..."
                ],

                "priority_topics":[
                    {
                        "name":"",
                        "importance":0.0,
                        "reason":""
                    }
                ],

                "important_focus":"",

                "focus_reason":"",

                "focus_strength":50,

                "curiosity":0.5,

                "confidence":0.5
                }
        """

        return prompt.replace(
            "<<CONTEXT>>",
            context_text
        )


    # ==========================================================
    # Process Cognition
    # ==========================================================

    def process(self, result):

        print()

        print("INTERNAL COGNITION:")

        print(result)

        try:

            state = json.loads(result)

        except Exception as e:

            print()

            print("Cognition parse error")

            print(e)

            return


        # ------------------------------------------
        # Update internal state
        # ------------------------------------------

        self.runtime.internal_state.update(

            state

        )
        self.runtime.working_memory.add(
            {
                "thoughts": state.get("thoughts", []),
                "observations": state.get("observations", []),
                "questions": state.get("questions", []),
                "focus": state.get("important_focus")
            }
        )


        # ------------------------------------------
        # Update focus
        # ------------------------------------------

        focus = state.get(

            "important_focus"

        )

        if focus:

            strength = state.get(

                "focus_strength",

                50

            )

            reason = state.get(

                "focus_reason",

                "cognition"

            )

            self.runtime.current_focus = focus

            self.runtime.focus.consider(

                focus,

                reason,

                strength

            )


        # ------------------------------------------
        # Reinforce attention
        # ------------------------------------------

        if focus:

            self.runtime.attention.touch(

                name=focus,

                amount=max(

                    strength / 20,

                    1

                ),

                importance=strength,

                source="cognition"

            )


        # ------------------------------------------
        # Decision Engine
        # ------------------------------------------

        decision = self.runtime.decision.decide()

        if decision is None:

            return

        print()

        print("ACTION")

        print(

            decision.action,

            "-",

            decision.name

        )
        # ------------------------------------------
        # Execute Decision
        # ------------------------------------------

        if decision.action == "RESPOND":

            if hasattr(
                self.runtime.conversation,
                "respond"
            ):

                self.runtime.conversation.respond(
                    decision
                )

            elif hasattr(
                self.runtime.conversation,
                "decide_response"
            ):

                # Compatibility with older conversation.py
                self.runtime.conversation.decide_response()


        elif decision.action == "ASK":

            if hasattr(
                self.runtime.conversation,
                "ask"
            ):

                self.runtime.conversation.ask(
                    decision
                )

            elif hasattr(
                self.runtime.conversation,
                "decide_response"
            ):

                # Compatibility with older conversation.py
                self.runtime.conversation.decide_response()


        elif decision.action == "THINK":

            print()

            print("Continuing internal reasoning.")

            # No external action.


        elif decision.action == "WAIT":

            print()

            print("Waiting for additional experience.")

            # Do nothing.


        elif decision.action == "CONSOLIDATE":

            try:

                self.runtime.memory_consolidator.consolidate()

            except Exception as e:

                print()

                print("Memory consolidation skipped:")

                print(e)


        # ------------------------------------------
        # Save brain state
        # ------------------------------------------

        try:

            self.runtime.persistence.save_brain_state(

                {

                    "current_focus":

                        getattr(

                            self.runtime,

                            "current_focus",

                            None

                        ),

                    "active_goal":

                        getattr(

                            self.runtime,

                            "active_goal",

                            None

                        ),

                    "curiosity":

                        state.get(

                            "curiosity",

                            0.5

                        ),

                    "confidence":

                        state.get(

                            "confidence",

                            0.5

                        ),

                    "timestamp":

                        getattr(

                            self.runtime,

                            "time",

                            None

                        )

                }

            )

        except Exception as e:

            print()

            print("Unable to save brain state:")

            print(e)

        # ------------------------------------------
        # End of cognition cycle
        # ------------------------------------------

        print()

        print("Cognition cycle complete.")