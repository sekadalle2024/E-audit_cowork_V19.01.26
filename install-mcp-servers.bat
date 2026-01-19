@echo off
echo ========================================
echo Installation des Serveurs MCP
echo ========================================
echo.

echo [1/2] Installation des dependances principales...
call npm install

echo.
echo [2/2] Installation des dependances MCP...
cd server\mcp
call npm install
cd ..\..

echo.
echo ========================================
echo ✅ Installation terminee!
echo ========================================
echo.
echo Serveurs MCP installes:
echo   • Shadcn MCP Server (6 outils)
echo   • D3.js MCP Server (5 outils)
echo   • Context7 MCP Server (3 outils)
echo.
echo Total: 17 outils MCP disponibles
echo.
echo Configuration: .kiro\settings\mcp.json
echo Documentation: MCP_SERVERS_GUIDE.md
echo.
pause
