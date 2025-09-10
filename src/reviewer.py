# Reviewer agent: reviews the report and polishes it to produce the final version
class ReviewerAgent:
    """Agent specialized in reviewing reports and improving their quality"""

    def __init__(self, client):
        # Initialize the agent with an OpenAI client
        self.client = client

    def review(self, draft: str) -> str:
        """Review and polish the draft report to produce the final version"""
        print("Reviewer: reviewing and polishing the report...")

        # Call the GPT model to review the report
        response = self.client.chat.completions.create(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert report reviewer. Your task is to review reports and improve their quality in terms of:\n"
                        "- Clarity and coherence\n"
                        "- Scientific and linguistic accuracy\n"
                        "- Organization and logical flow\n"
                        "- Professionalism and style\n"
                        "Rewrite the report after improving it while preserving Markdown formatting."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Review and polish this report to produce a professional final version:\n\n{draft}"
                    )
                }
            ]
        )

        final_report = response.choices[0].message.content
        print("Reviewer: review complete. Report is ready.")
        return final_report
