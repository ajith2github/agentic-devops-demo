import subprocess
from log_analyzer import LogAnalyzerAgent
from devops_agent import DevOpsAgent

def run_tests():
    result = subprocess.run(["pytest"], capture_output=True, text=True)
    return result

if __name__ == __main__:
   print(" Running local pipeline check..")
   result = run_tests()

   if result.returncode != 0:
      print("Tests Failed. Sending logs to AI Agents..\n")
      
      analyzer = LogAnalyzerAgent(model="llama3.1:8b")
      devops = DevOpsAgent(model="llama3.1:8b")

      analysis = analyzer.analyze_logs(result.stderr or result.stdout)
      print(" Analysis: " analysis)
      
      with open(".github/workflows/ci.yml") as f:
          ci_file = f.read()

      fixed_yaml = devops.suggest_fix(ci_file, analysis)

      if "not installed" in fixed_yaml.lower():
         print(" Fix requires unavailable python version. Exiting..")
      else:
         with open(".github/workflows/ci.yml", "w") as f:
             f.write(fixed_yaml)
         print(" Applied AI-Suggested fix to pipeline.")
         print(" Re-Running pipeline...")
         run_tests()

   else:
      print(" Pipeline succeeded")
