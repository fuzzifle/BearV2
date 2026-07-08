from brain.working_memory import WorkingMemory
from brain.events import EventQueue
from brain.loader import MemoryLoader
from brain.cache import Cache
from brain.attention import AttentionManager
from brain.scheduler import Scheduler
from brain.persistence import Persistence
from brain.llm_manager import LLMManager
from brain.conversation import ConversationManager
from brain.experience import ExperienceProcessor
from brain.focus import FocusManager
from brain.cognition import CognitiveCycle
from brain.topic_extractor import TopicExtractor
from brain.belief_evaluator import BeliefEvaluator
from brain.beliefs import BeliefManager
from brain.self_model import SelfModel
from brain.self_reflection import SelfReflection
from brain.knowledge_graph import KnowledgeGraph
from brain.graph_builder import GraphBuilder
from brain.logger import BrainLogger
from brain.monitor import BrainMonitor

class Runtime:

    def __init__(self, debug=False):
        self.monitor = BrainMonitor(debug)

        self.logger = BrainLogger()

        self.graph_builder = GraphBuilder(self)

        self.knowledge = KnowledgeGraph(self)
        
        self.self_reflection = SelfReflection(self)

        self.self_model = SelfModel(self)

        self.beliefs = BeliefManager(self)

        self.topic_extractor = TopicExtractor(self)

        self.cognition = CognitiveCycle(self)

        self.running = True

        self.working_memory = WorkingMemory()

        self.loader = MemoryLoader()

        self.events = EventQueue()

        self.cache = Cache()

        self.attention = AttentionManager()

        self.experience = ExperienceProcessor(self)
        
        self.scheduler = Scheduler(self)

        self.focus = FocusManager(self)

        self.status = "Starting"

        self.current_focus = None

        self.belief_evaluator = BeliefEvaluator(self)

        self.active_goal = None

        self.persistence = Persistence()
        

        saved_attention = self.persistence.load_attention()

        self.attention.load(
            saved_attention
        )
        saved_state = self.persistence.load_brain_state()


        self.current_focus = saved_state.get(
            "current_focus"
        )


        self.active_goal = saved_state.get(
            "active_goal"
        )
        self.llm = LLMManager()

        self.conversation = ConversationManager(self)
        


        self.knowledge.add_node(

            "Christian",

            "person"

        )


        self.knowledge.add_node(

            "Aerospace Engineering",

            "concept"

        )


        self.knowledge.connect(

            "Christian",

            "interested_in",

            "Aerospace Engineering"

        )

        

      

        