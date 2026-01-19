"""
Module pour exécuter des commandes bash/shell depuis les agents LangGraph
Permet aux agents d'interagir avec le système d'exploitation
"""

import os
import subprocess
import logging
import asyncio
from typing import Dict, Any, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

logger = logging.getLogger("bash-executor")

router = APIRouter(prefix="/bash", tags=["Bash Executor"])

class BashCommand(BaseModel):
    """Modèle pour une commande bash"""
    command: str
    working_dir: Optional[str] = None
    timeout: int = 30
    shell: bool = True

class BashResult(BaseModel):
    """Résultat d'exécution d'une commande"""
    success: bool
    stdout: str
    stderr: str
    return_code: int
    command: str

def execute_bash_command(
    command: str,
    working_dir: Optional[str] = None,
    timeout: int = 30,
    shell: bool = True
) -> Dict[str, Any]:
    """
    Exécute une commande bash/shell de manière sécurisée
    
    Args:
        command: Commande à exécuter
        working_dir: Répertoire de travail (optionnel)
        timeout: Timeout en secondes
        shell: Utiliser le shell (True par défaut)
    
    Returns:
        Dictionnaire avec stdout, stderr, return_code, success
    """
    try:
        logger.info(f"🔧 Exécution commande: {command}")
        
        # Sécurité: liste de commandes interdites
        forbidden_commands = [
            'rm -rf /',
            'format',
            'del /f /s /q',
            'shutdown',
            'reboot',
            'mkfs',
            'dd if='
        ]
        
        for forbidden in forbidden_commands:
            if forbidden.lower() in command.lower():
                raise ValueError(f"Commande interdite détectée: {forbidden}")
        
        # Exécuter la commande
        result = subprocess.run(
            command,
            shell=shell,
            cwd=working_dir,
            capture_output=True,
            text=True,
            timeout=timeout
        )
        
        success = result.returncode == 0
        
        logger.info(f"✅ Commande terminée - Code retour: {result.returncode}")
        
        return {
            "success": success,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "return_code": result.returncode,
            "command": command
        }
        
    except subprocess.TimeoutExpired:
        logger.error(f"⏱️ Timeout: commande dépassé {timeout}s")
        return {
            "success": False,
            "stdout": "",
            "stderr": f"Timeout: commande dépassé {timeout} secondes",
            "return_code": -1,
            "command": command
        }
    except Exception as e:
        logger.error(f"❌ Erreur exécution: {e}")
        return {
            "success": False,
            "stdout": "",
            "stderr": str(e),
            "return_code": -1,
            "command": command
        }

async def execute_bash_command_async(
    command: str,
    working_dir: Optional[str] = None,
    timeout: int = 30,
    shell: bool = True
) -> Dict[str, Any]:
    """Version asynchrone de execute_bash_command"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(
        None,
        execute_bash_command,
        command,
        working_dir,
        timeout,
        shell
    )

@router.post("/execute", response_model=BashResult)
async def execute_command_endpoint(cmd: BashCommand):
    """
    Endpoint pour exécuter une commande bash
    
    POST /bash/execute
    {
        "command": "ls -la",
        "working_dir": "/path/to/dir",
        "timeout": 30,
        "shell": true
    }
    """
    try:
        result = await execute_bash_command_async(
            command=cmd.command,
            working_dir=cmd.working_dir,
            timeout=cmd.timeout,
            shell=cmd.shell
        )
        return BashResult(**result)
    except Exception as e:
        logger.error(f"❌ Erreur endpoint: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/test")
async def test_bash():
    """Test simple de l'exécuteur bash"""
    # Test avec une commande simple selon l'OS
    if os.name == 'nt':  # Windows
        test_cmd = "echo Hello from Windows"
    else:  # Unix/Linux
        test_cmd = "echo 'Hello from Unix'"
    
    result = await execute_bash_command_async(test_cmd)
    return {
        "message": "Test bash executor",
        "os": os.name,
        "result": result
    }

# Fonctions utilitaires pour les agents LangGraph

def bash_tool(command: str, working_dir: Optional[str] = None) -> str:
    """
    Outil bash pour les agents LangGraph
    Retourne stdout ou stderr en cas d'erreur
    """
    result = execute_bash_command(command, working_dir)
    if result["success"]:
        return result["stdout"]
    else:
        return f"ERREUR: {result['stderr']}"

def get_bash_tools():
    """
    Retourne les outils bash pour LangChain/LangGraph
    """
    from langchain.tools import Tool
    
    return [
        Tool(
            name="bash_execute",
            func=bash_tool,
            description="""Exécute une commande bash/shell.
            Utile pour:
            - Lister des fichiers (ls, dir)
            - Lire des fichiers (cat, type)
            - Créer des répertoires (mkdir)
            - Copier/déplacer des fichiers (cp, mv, copy, move)
            - Obtenir des informations système (date, whoami, hostname)
            
            Input: commande bash à exécuter (string)
            Output: stdout de la commande ou message d'erreur
            
            Exemples:
            - "ls -la" (Unix) ou "dir" (Windows)
            - "cat file.txt" (Unix) ou "type file.txt" (Windows)
            - "pwd" (Unix) ou "cd" (Windows)
            """
        )
    ]

# Export pour utilisation dans les agents
__all__ = [
    'execute_bash_command',
    'execute_bash_command_async',
    'bash_tool',
    'get_bash_tools',
    'router'
]
