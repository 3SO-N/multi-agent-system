# Writer agent: composes a structured report from research and analysis
class WriterAgent:
    """Agent specialized in writing structured and professional reports"""

    def __init__(self, client):
        # Initialize the agent with an OpenAI client
        self.client = client

    def write(self, query: str, research: str, analysis: str) -> str:
        """Write a structured and professional report based on research and analysis"""
        print("Writer: composing report...")

        # Call the GPT model to write the report
        response = self.client.chat.completions.create(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a professional report writer. Your task is to compose structured, clear, and compelling reports "
                        "in an academic and professional style. Use Markdown formatting."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Topic: {query}\n\n"
                        f"Research findings:\n{research}\n\n"
                        f"Analysis:\n{analysis}\n\n"
                        "Write a comprehensive and structured report that includes:\n"
                        "# Main Title\n"
                        "## Executive Summary\n"
                        "## Introduction\n"
                        "## Key Findings\n"
                        "## Analysis and Discussion\n"
                        "## Conclusion and Recommendations\n"
                        "## References and Sources"
                    )
                }
            ]
        )

        draft = response.choices[0].message.content
        print("Writer: report draft complete.")
        return draft
