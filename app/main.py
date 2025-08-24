def run():
  version = "demo"
  #Structural pattern matching (python 3.10+ only)
  
  match version:
     case "demo":
        return "App works fine on python 3.10+"
     case _:
        return "Unknown case"

if __name__ == '__main__':
   print(run())
