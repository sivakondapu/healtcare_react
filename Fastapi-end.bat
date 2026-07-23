@echo off

REM Project name
set PROJECT_NAME=Back-End

echo Creating project: %PROJECT_NAME%

REM Create root folder
mkdir %PROJECT_NAME%
cd %PROJECT_NAME%

REM Initialize UV project
echo Initializing UV...
uv init

REM Create virtual environment
echo Creating virtual environment...
uv venv

REM Create folders
mkdir app
mkdir app\api
mkdir app\schemas
mkdir app\services
mkdir app\core
mkdir app\utils
mkdir app\dependencies
mkdir tests

REM Create empty Python files
type nul > app\__init__.py
type nul > app\main.py

type nul > app\api\__init__.py
type nul > app\api\routes.py

type nul > app\schemas\__init__.py
type nul > app\schemas\visit.py

type nul > app\services\ai_service.py

type nul > app\core\__init__.py
type nul > app\core\config.py

type nul > app\utils\helpers.py

type nul > app\dependencies\auth.py

type nul > tests\test_api.py

echo.
echo ✅ Setup complete!
echo.
echo Next steps:
echo 1. Activate venv: .venv\Scripts\activate


pause