Write-Host "Ensuring pip..."
.venv311\Scripts\python.exe -m ensurepip
Write-Host "Installing requirements..."
.venv311\Scripts\python.exe -m pip install -r backend\requirements.txt
Write-Host "Running experiments..."
.venv311\Scripts\python.exe run_experiments.py
