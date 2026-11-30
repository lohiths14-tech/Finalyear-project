Set-Location "e:\projects\agri new\backend"
$env:PYTHONPATH = "e:\projects\agri new\backend"
& "C:\Users\lohit\AppData\Local\Programs\Python\Python311\Scripts\uvicorn.exe" "app.main:app" "--host" "0.0.0.0" "--port" "8000"
