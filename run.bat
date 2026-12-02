@echo off
chcp 65001 >nul
echo Запуск всех тестов...
python -m pytest tests/ -v -s
echo.
echo Тестирование завершено.
pause