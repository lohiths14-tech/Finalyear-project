# Linting commands for agricultural disease detection project

# Show all violations with statistics
Write-Host "Running comprehensive linting analysis..."
ruff check backend/app --statistics

# Check specific file or directory
# ruff check backend/app/api/routes/field.py

# Show violations that can be auto-fixed
# ruff check backend/app --fix --dry-run

# Apply auto-fixes (use with caution)
# ruff check backend/app --fix

# Show configuration being used
# ruff check --show-settings

# Generate detailed report
# ruff check backend/app --output-format=json > linting_report.json