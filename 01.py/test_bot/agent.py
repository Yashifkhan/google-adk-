from google.adk.agents.llm_agent import Agent
from google.adk.models.Litellm import Litellm

root_agent = Agent(
    # model='gemini-3.5-flash',
    model=Litellm(model="openai/gpt-4o"),
    name='root_agent',
    # description='A helpful assistant for user questions.',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
