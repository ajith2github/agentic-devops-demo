from crewai import Agent

class LogAnalyzerAgent(Agent):
   def analyze_logs(self, log_text: str) -> str:
       return self.run(f"""
       You are a Devops debugging agent.
       Analyze the following CI/CD logs and explain the failure cause clearly:

       {log_text}
       """)
