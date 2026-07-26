# Context Chaining


from src.agents.base_agent import run_agent
from src.prompts.researcher import RESEARCH_SYSTEM_PROMPT
from src.prompts.analyst import ANALYST_SYSTEM_PROMPT
from src.prompts.writer import WRITER_SYSTEM_PROMPT

def run_research_agent(topic: str) -> str:
    print(f"[1/3] Search and research about: {topic}")
    research_data = run_agent( RESEARCH_SYSTEM_PROMPT, f"Research about: {topic}")    
    
    print(f"[2/3] Analyze the research data and create a strategic analysis outline about: {topic}")
    analyst_data = run_agent(ANALYST_SYSTEM_PROMPT, f"Based on the research{research_data}, create a strategic analysis outline about: {topic}")
    
    print(f"[3/3] Write the article based on the analysis: {topic}")
    article = run_agent(WRITER_SYSTEM_PROMPT, f"Write the article based on the {analyst_data} ")
    
    
    return article