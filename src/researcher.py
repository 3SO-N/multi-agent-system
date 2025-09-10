# Researcher agent: searches the web and summarizes information
from tools import web_search, format_results


class ResearcherAgent:
    """Agent specialized in researching and gathering information from the web"""

    def __init__(self, client):
        # Initialize the agent with an OpenAI client
        self.client = client

    def research(self, query: str) -> str:
        """Search for a given topic and summarize the results"""
        print(f"Researcher: searching for '{query}'...")

        # Search the web
        results = web_search(query)
        formatted = format_results(results)

        # Call the GPT model to summarize the results
        response = self.client.chat.completions.create(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a specialized researcher. Summarize information accurately and clearly, noting important sources."
                },
                {
                    "role": "user",
                    "content": f"Topic: {query}\n\nSearch results:\n{formatted}\n\nProvide a comprehensive and accurate summary of the available information."
                }
            ]
        )

        research_summary = response.choices[0].message.content
        print("Researcher: research complete.")
        return research_summary
