# Analyst agent: analyzes collected information and extracts patterns and insights
class AnalystAgent:
    """Agent specialized in analyzing data and extracting patterns and insights"""

    def __init__(self, client):
        # Initialize the agent with an OpenAI client
        self.client = client

    def analyze(self, query: str, research: str) -> str:
        """Analyze research findings and extract key patterns and insights"""
        print("Analyst: analyzing collected data...")

        # Call the GPT model to analyze the data
        response = self.client.chat.completions.create(
            model="qwen2.5:7b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert data analyst. Your task is to extract patterns, insights, and important conclusions "
                        "from the provided information. Focus on critical and comparative analysis."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Topic: {query}\n\n"
                        f"Research information:\n{research}\n\n"
                        "Analyze this information and extract:\n"
                        "1. Key patterns and trends\n"
                        "2. Core points and important insights\n"
                        "3. Strengths and weaknesses if applicable\n"
                        "4. Conclusions and recommendations"
                    )
                }
            ]
        )

        analysis = response.choices[0].message.content
        print("Analyst: analysis complete.")
        return analysis
