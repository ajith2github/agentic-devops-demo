from app.main import run

def test_run():
   result = run()
   assert "App works fine" in result
