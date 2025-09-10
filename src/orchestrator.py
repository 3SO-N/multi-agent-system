# Orchestrator agent: manages workflow between all agents
import time
from utils import get_openai_client, ensure_dirs
from researcher import ResearcherAgent
from analyst import AnalystAgent
from writer import WriterAgent
from reviewer import ReviewerAgent
from tools import save_report


class OrchestratorAgent:
    """Main orchestrator agent that manages the workflow between all sub-agents"""

    def __init__(self):
        # Initialize OpenAI client and all sub-agents
        self.client = get_openai_client()
        self.researcher = ResearcherAgent(self.client)
        self.analyst = AnalystAgent(self.client)
        self.writer = WriterAgent(self.client)
        self.reviewer = ReviewerAgent(self.client)

    def run(self, query: str) -> str:
        """Run the full pipeline from research to final report"""
        # Ensure required directories exist
        ensure_dirs()

        print("\n" + "="*50)
        print(f"Processing query: {query}")
        print("="*50 + "\n")

        total_start = time.time()

        # Stage 1: Research
        print("[1/4] Researching...")
        t = time.time()
        research = self.researcher.research(query)
        print(f"      Done in {time.time() - t:.1f}s")

        # Stage 2: Analysis
        print("\n[2/4] Analyzing...")
        t = time.time()
        analysis = self.analyst.analyze(query, research)
        print(f"      Done in {time.time() - t:.1f}s")

        # Stage 3: Writing
        print("\n[3/4] Writing report...")
        t = time.time()
        draft = self.writer.write(query, research, analysis)
        print(f"      Done in {time.time() - t:.1f}s")

        # Stage 4: Review
        print("\n[4/4] Reviewing...")
        t = time.time()
        final = self.reviewer.review(draft)
        print(f"      Done in {time.time() - t:.1f}s")

        # Save final report
        safe_query = query[:20].replace(" ", "_").replace("/", "-")
        filename = f"report_{safe_query}.md"
        path = save_report(final, filename)

        print(f"\n{'='*50}")
        print(f"Total time: {time.time() - total_start:.1f}s")
        print(f"Report saved: {path}")
        print("="*50 + "\n")

        return final
