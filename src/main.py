from src.pipeline.orchestrator import run_research_agent


if __name__ == "__main__":
    topic = "Geopolitical Cybersecurity & Autonomous AI Agents in Critical Infrastructure Protection"
    print(f"Running research agent for topic: {topic}")
    final_article = run_research_agent(topic)
    print(f"Final article:\n{final_article}")
    
    