from crewai import Agent

class DevOpsAgent(Agent):
   def suggest_fix(self, ci_file: str, analysis: str) -> str:
       prompt = f"""
       
       You are a DevOps Engineer.
       The CI/CD pipeline failed with the following issue:
       {analysis}

       Current pipeline YAML:
       {ci_file}

       If the failure is due to Python version mismatch,
       suggest the correct version to use (e.g., 3.10, 3.11, etc.).

       If that Python version is not installed on the system,
       say so explicitly and stop.

       Return the corrected YAML file content if fixable.
       """
      
       return self.run(prompt)
