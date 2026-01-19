"""
Agent Cowork - Agent LangGraph avec Python REPL et Bash
Capable d'exécuter du code Python et des commandes système de manière sécurisée
"""

import os
import sys
import logging
import asyncio
import json
import traceback
from typing import TypedDict, Annotated, List, Dict, Any, Optional
from datetime import datetime
from io import StringIO
import contextlib

# FastAPI
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# LangChain et LangGraph
try:
    from langchain_openai import ChatOpenAI
    LANGCHAIN_AVAILABLE = True
except ImportError as e:
    logging.warning(f"LangChain OpenAI non disponible: {e}")
    LANGCHAIN_AVAILABLE = False

# Import bash executor
try:
    from bash_executor import execute_bash_command, bash_tool
    BASH_AVAILABLE = True
except ImportError:
    BASH_AVAILABLE = False
    logging.warning("Bash executor non disponible")

# Import web browser tools
try:
    from web_browser import web_browser, WebBrowserTool
    WEB_BROWSER_AVAILABLE = True
except ImportError:
    WEB_BROWSER_AVAILABLE = False
    logging.warning("Web browser tools non disponibles")

# Data libraries
import pandas as pd
import numpy as np

try:
    import openpyxl
    OPENPYXL_AVAILABLE = True
except ImportError:
    OPENPYXL_AVAILABLE = False

try:
    import xlsxwriter
    XLSXWRITER_AVAILABLE = True
except ImportError:
    XLSXWRITER_AVAILABLE = False

try:
    import pandasql
    PANDASQL_AVAILABLE = True
except ImportError:
    PANDASQL_AVAILABLE = False

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("agent-cowork")

# Router FastAPI
router = APIRouter(prefix="/agent-cowork", tags=["Agent Cowork"])

# ============================================
# CONFIGURATION API - SYNTHETIC (DeepSeek V3.1)
# ============================================
SYNTHETIC_API_KEY = "syn_02f6c98cf1e6267ffadb3da50ee16534"
SYNTHETIC_BASE_URL = "https://api.synthetic.new/openai/v1"
DEEPSEEK_MODEL = "hf:deepseek-ai/DeepSeek-V3.1"

# ============================================
# PYTHON REPL SÉCURISÉ
# ============================================

class SecurePythonREPL:
    """Python REPL avec restrictions de sécurité"""
    
    def __init__(self):
        self.globals_dict = {
            # Librairies autorisées
            'pd': pd,
            'np': np,
            'pandas': pd,
            'numpy': np,
            'json': json,
            'datetime': datetime,
        }
        
        # Ajouter openpyxl si disponible
        if OPENPYXL_AVAILABLE:
            import openpyxl
            self.globals_dict['openpyxl'] = openpyxl
        
        # Ajouter xlsxwriter si disponible
        if XLSXWRITER_AVAILABLE:
            import xlsxwriter
            self.globals_dict['xlsxwriter'] = xlsxwriter
        
        # Ajouter les outils web si disponibles
        if WEB_BROWSER_AVAILABLE:
            self.globals_dict['web_browser'] = web_browser
            self.globals_dict['fetch'] = web_browser.fetch_url
            self.globals_dict['fetch_async'] = web_browser.fetch_url_async
            import requests
            import httpx
            self.globals_dict['requests'] = requests
            self.globals_dict['httpx'] = httpx
        
        # Ajouter pandasql si disponible
        if PANDASQL_AVAILABLE:
            import pandasql
            self.globals_dict['pandasql'] = pandasql
            self.globals_dict['sqldf'] = pandasql.sqldf
        
        self.locals_dict = {}
        
        # Modules interdits
        self.forbidden_imports = [
            'os.system',
            'subprocess',
            'eval',
            'exec',
            '__import__',
            'open',  # Restreindre l'accès aux fichiers
            'compile',
        ]
    
    def run(self, code: str) -> str:
        """Exécute du code Python de manière sécurisée"""
        try:
            # Vérifier les imports interdits
            for forbidden in self.forbidden_imports:
                if forbidden in code:
                    return f"❌ Erreur de sécurité: '{forbidden}' n'est pas autorisé"
            
            # Capturer stdout
            stdout_capture = StringIO()
            
            with contextlib.redirect_stdout(stdout_capture):
                # Exécuter le code
                exec(code, self.globals_dict, self.locals_dict)
            
            output = stdout_capture.getvalue()
            
            # Si pas de sortie, essayer d'évaluer la dernière expression
            if not output:
                try:
                    lines = code.strip().split('\n')
                    last_line = lines[-1]
                    if not last_line.startswith((' ', '\t')) and '=' not in last_line:
                        result = eval(last_line, self.globals_dict, self.locals_dict)
                        if result is not None:
                            output = str(result)
                except:
                    pass
            
            return output if output else "✅ Code exécuté avec succès (pas de sortie)"
            
        except Exception as e:
            error_msg = f"❌ Erreur d'exécution:\n{str(e)}\n{traceback.format_exc()}"
            logger.error(error_msg)
            return error_msg

# ============================================
# AGENT COWORK STATE
# ============================================

class CoworkState(TypedDict):
    """État de l'agent Cowork"""
    messages: List[str]
    user_request: str
    python_code: Optional[str]
    python_output: Optional[str]
    bash_commands: List[str]
    bash_outputs: List[str]
    final_response: Optional[str]
    errors: List[str]
    data_context: Dict[str, Any]  # Pour stocker DataFrames, etc.

# ============================================
# AGENT COWORK
# ============================================

class AgentCowork:
    """Agent intelligent avec Python REPL et Bash"""
    
    def __init__(self):
        self.llm = None
        self.python_repl = SecurePythonREPL()
        
        if LANGCHAIN_AVAILABLE:
            try:
                # Utiliser ChatOpenAI avec l'API Synthetic (compatible OpenAI)
                from langchain_openai import ChatOpenAI
                
                self.llm = ChatOpenAI(
                    model=DEEPSEEK_MODEL,
                    api_key=SYNTHETIC_API_KEY,
                    base_url=SYNTHETIC_BASE_URL,
                    temperature=0.2
                )
                logger.info(f"✅ LLM DeepSeek V3.1 (via Synthetic) initialisé pour Agent Cowork")
            except Exception as e:
                logger.warning(f"⚠️ Erreur init LLM: {e}")
    
    def execute_python(self, code: str) -> str:
        """Exécute du code Python"""
        logger.info(f"🐍 Exécution Python:\n{code}")
        result = self.python_repl.run(code)
        logger.info(f"📤 Résultat: {result[:200]}...")
        return result
    
    def execute_bash(self, command: str) -> str:
        """Exécute une commande bash"""
        if not BASH_AVAILABLE:
            return "❌ Bash executor non disponible"
        
        logger.info(f"💻 Exécution Bash: {command}")
        result = execute_bash_command(command)
        
        if result['success']:
            output = result['stdout'] or "✅ Commande exécutée"
            logger.info(f"📤 Résultat: {output[:200]}...")
            return output
        else:
            error = f"❌ Erreur: {result['stderr']}"
            logger.error(error)
            return error
    
    async def process_request(self, user_request: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Traite une requête utilisateur"""
        
        state = CoworkState(
            messages=[],
            user_request=user_request,
            python_code=None,
            python_output=None,
            bash_commands=[],
            bash_outputs=[],
            final_response=None,
            errors=[],
            data_context=context or {}
        )
        
        try:
            # Étape 1: Analyser la requête avec le LLM
            if self.llm:
                web_tools_info = ""
                if WEB_BROWSER_AVAILABLE:
                    web_tools_info = """
- Web Browser (Playwright): navigate, click, fill, screenshot, execute_js
- Web Browser (Selenium): navigate, click, fill
- HTTP Requests: fetch (GET/POST), async fetch"""
                
                analysis_prompt = f"""Tu es un assistant expert en Python, analyse de données et automatisation web.

Requête utilisateur: {user_request}

Contexte disponible:
- Librairies: pandas, numpy, openpyxl, xlsxwriter, pandasql
- Outils: Python REPL, Bash executor{web_tools_info}
- DataFrames disponibles: {list(context.keys()) if context else 'Aucun'}

Analyse la requête et détermine:
1. Si du code Python est nécessaire
2. Si des commandes bash sont nécessaires
3. Si une manipulation de navigateur web est nécessaire
4. Quelle approche utiliser

Réponds en JSON:
{{
    "needs_python": true/false,
    "needs_bash": true/false,
    "needs_web": true/false,
    "approach": "description de l'approche",
    "python_code": "code Python si nécessaire",
    "bash_commands": ["commande1", "commande2"] si nécessaire
}}
"""
                
                response = self.llm.invoke(analysis_prompt)
                analysis_text = response.content
                
                # Extraire le JSON de la réponse
                try:
                    # Chercher le JSON dans la réponse
                    import re
                    json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
                    if json_match:
                        analysis = json.loads(json_match.group())
                    else:
                        analysis = {"needs_python": False, "needs_bash": False, "approach": analysis_text}
                except:
                    analysis = {"needs_python": False, "needs_bash": False, "approach": analysis_text}
                
                state['messages'].append(f"📋 Analyse: {analysis.get('approach', 'Analyse en cours')}")
                
                # Étape 2: Exécuter le code Python si nécessaire
                if analysis.get('needs_python') and analysis.get('python_code'):
                    python_code = analysis['python_code']
                    state['python_code'] = python_code
                    state['messages'].append(f"🐍 Exécution Python...")
                    
                    python_output = self.execute_python(python_code)
                    state['python_output'] = python_output
                    state['messages'].append(f"📤 Résultat Python: {python_output[:500]}")
                
                # Étape 3: Exécuter les commandes bash si nécessaire
                if analysis.get('needs_bash') and analysis.get('bash_commands'):
                    for cmd in analysis['bash_commands']:
                        state['bash_commands'].append(cmd)
                        state['messages'].append(f"💻 Exécution Bash: {cmd}")
                        
                        bash_output = self.execute_bash(cmd)
                        state['bash_outputs'].append(bash_output)
                        state['messages'].append(f"📤 Résultat Bash: {bash_output[:500]}")
                
                # Étape 4: Générer la réponse finale
                final_prompt = f"""Génère une réponse finale pour l'utilisateur.

Requête: {user_request}

Résultats:
- Code Python exécuté: {state.get('python_code', 'Aucun')}
- Sortie Python: {state.get('python_output', 'Aucune')}
- Commandes Bash: {state.get('bash_commands', [])}
- Sorties Bash: {state.get('bash_outputs', [])}

Fournis une réponse claire et concise avec les résultats obtenus.
"""
                
                final_response = self.llm.invoke(final_prompt)
                state['final_response'] = final_response.content
            
            else:
                # Mode sans LLM - exécution directe si le code est fourni
                state['final_response'] = "Agent Cowork prêt. LLM non disponible - mode manuel."
        
        except Exception as e:
            error_msg = f"❌ Erreur: {str(e)}"
            state['errors'].append(error_msg)
            logger.error(f"Erreur Agent Cowork: {e}\n{traceback.format_exc()}")
        
        return {
            "success": len(state['errors']) == 0,
            "messages": state['messages'],
            "python_code": state.get('python_code'),
            "python_output": state.get('python_output'),
            "bash_commands": state.get('bash_commands', []),
            "bash_outputs": state.get('bash_outputs', []),
            "final_response": state.get('final_response'),
            "errors": state['errors']
        }

# Instance globale
agent_cowork = AgentCowork()

# ============================================
# MODÈLES PYDANTIC
# ============================================

class CoworkRequest(BaseModel):
    """Requête pour l'agent Cowork"""
    request: str = Field(..., description="Requête utilisateur")
    context: Optional[Dict[str, Any]] = Field(default=None, description="Contexte additionnel")

class CoworkResponse(BaseModel):
    """Réponse de l'agent Cowork"""
    success: bool
    messages: List[str]
    python_code: Optional[str]
    python_output: Optional[str]
    bash_commands: List[str]
    bash_outputs: List[str]
    final_response: Optional[str]
    errors: List[str]

class PythonExecuteRequest(BaseModel):
    """Requête d'exécution Python directe"""
    code: str = Field(..., description="Code Python à exécuter")

class PythonExecuteResponse(BaseModel):
    """Réponse d'exécution Python"""
    success: bool
    output: str
    error: Optional[str]

# ============================================
# ENDPOINTS API
# ============================================

@router.post("/process", response_model=CoworkResponse)
async def process_cowork_request(request: CoworkRequest):
    """
    Traite une requête avec l'agent Cowork
    
    L'agent analyse la requête et détermine automatiquement
    s'il faut exécuter du code Python ou des commandes bash.
    """
    try:
        result = await agent_cowork.process_request(
            request.request,
            request.context
        )
        return CoworkResponse(**result)
    except Exception as e:
        logger.error(f"Erreur endpoint process: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/execute-python", response_model=PythonExecuteResponse)
async def execute_python_code(request: PythonExecuteRequest):
    """
    Exécute du code Python directement
    
    Utile pour exécuter du code sans passer par l'analyse LLM.
    """
    try:
        output = agent_cowork.execute_python(request.code)
        
        return PythonExecuteResponse(
            success=not output.startswith("❌"),
            output=output,
            error=output if output.startswith("❌") else None
        )
    except Exception as e:
        logger.error(f"Erreur exécution Python: {e}")
        return PythonExecuteResponse(
            success=False,
            output="",
            error=str(e)
        )

@router.get("/status")
async def get_cowork_status():
    """Statut de l'agent Cowork"""
    return {
        "agent": "Cowork",
        "status": "ready",
        "llm_available": agent_cowork.llm is not None,
        "bash_available": BASH_AVAILABLE,
        "libraries": {
            "pandas": True,
            "numpy": True,
            "openpyxl": OPENPYXL_AVAILABLE,
            "xlsxwriter": XLSXWRITER_AVAILABLE,
            "pandasql": PANDASQL_AVAILABLE,
        }
    }

@router.get("/test")
async def test_cowork():
    """Test simple de l'agent Cowork"""
    # Test Python
    python_result = agent_cowork.execute_python("print('Hello from Agent Cowork!'); 2 + 2")
    
    # Test Bash
    bash_result = agent_cowork.execute_bash("echo Hello from Bash")
    
    # Test LLM
    llm_status = "available" if agent_cowork.llm is not None else "not available"
    llm_error = None
    
    # Essayer d'initialiser le LLM si pas disponible
    if agent_cowork.llm is None:
        try:
            from langchain_openai import ChatOpenAI
            test_llm = ChatOpenAI(
                model=DEEPSEEK_MODEL,
                api_key=SYNTHETIC_API_KEY,
                base_url=SYNTHETIC_BASE_URL,
                temperature=0.2
            )
            llm_status = "can be initialized"
            # Test d'invocation
            response = test_llm.invoke("Say hello in one word")
            llm_status = f"working - response: {response.content}"
        except Exception as e:
            llm_error = str(e)
            import traceback
            llm_error += "\n" + traceback.format_exc()
    
    return {
        "message": "Agent Cowork test",
        "python_test": python_result,
        "bash_test": bash_result,
        "llm_status": llm_status,
        "llm_error": llm_error
    }

# Export
__all__ = ['router', 'agent_cowork', 'AgentCowork', 'SecurePythonREPL']
