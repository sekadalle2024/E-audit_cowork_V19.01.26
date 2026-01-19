"""
Workflow LangGraph pour ClaraVerse
Agents: Pandas (analyse), Matplotlib (graphiques), Interpreter (interprétation)
Utilise Google AI Studio (Gemini) comme LLM
"""

import os
import sys
import json
import logging
import asyncio
import base64
import tempfile
from typing import TypedDict, Annotated, List, Dict, Any, Optional, Sequence
from datetime import datetime
from io import BytesIO

# FastAPI
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

# Data Analysis
import pandas as pd
import numpy as np

# Configuration du logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("langgraph-workflow")

# ============================================
# CONFIGURATION API KEYS GOOGLE AI STUDIO
# ============================================
GEMINI_API_KEYS = [
    "AIzaSyCR-LFkvj--6UtTz7_-HSnN2n9WE6b23k8",  # PROJET A
    "AIzaSyB9Pu_TIfo9XrkRrwSrqco-1fCZeBSqQc0",  # PROJET B
    "AIzaSyAC97qhhLcVytQ6H9KnnP3ILEmjCwjomuM",  # PROJET C
    "AIzaSyAOuno4__FJ-2uh-q1rvjZ5PrSJZqCfhMw",  # PROJET D
    "AIzaSyA5k_hX5-gwC1drguyJY_S-c00RbDVIf9w",  # PROJET E
]
CURRENT_KEY_INDEX = 0

def get_next_api_key() -> str:
    """Rotation des clés API pour éviter les limites de quota"""
    global CURRENT_KEY_INDEX
    key = GEMINI_API_KEYS[CURRENT_KEY_INDEX]
    CURRENT_KEY_INDEX = (CURRENT_KEY_INDEX + 1) % len(GEMINI_API_KEYS)
    return key

# ============================================
# IMPORTS CONDITIONNELS LANGGRAPH/LANGCHAIN
# ============================================
LANGGRAPH_AVAILABLE = False
MATPLOTLIB_AVAILABLE = False

try:
    from langgraph.graph import StateGraph, END
    from langgraph.checkpoint.memory import MemorySaver
    LANGGRAPH_AVAILABLE = True
    logger.info("✅ LangGraph disponible")
except ImportError as e:
    logger.warning(f"⚠️ LangGraph non disponible: {e}")

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    # Nouveaux imports pour LangChain >= 0.3
    try:
        from langchain_experimental.agents.agent_toolkits import create_pandas_dataframe_agent
    except ImportError:
        create_pandas_dataframe_agent = None
    LANGCHAIN_AVAILABLE = True
    logger.info("✅ LangChain + Gemini disponible")
except ImportError as e:
    LANGCHAIN_AVAILABLE = False
    logger.warning(f"⚠️ LangChain non disponible: {e}")

try:
    import matplotlib
    matplotlib.use('Agg')  # Backend non-interactif
    import matplotlib.pyplot as plt
    MATPLOTLIB_AVAILABLE = True
    logger.info("✅ Matplotlib disponible")
except ImportError as e:
    logger.warning(f"⚠️ Matplotlib non disponible: {e}")

# Import MCP Tools
MCP_TOOLS_AVAILABLE = False
try:
    from mcp_server import mcp_tools, execute_tool, get_langchain_tools
    MCP_TOOLS_AVAILABLE = True
    logger.info("✅ MCP Tools disponibles")
except ImportError as e:
    logger.warning(f"⚠️ MCP Tools non disponibles: {e}")

# ============================================
# ROUTER FASTAPI
# ============================================
router = APIRouter(prefix="/langgraph", tags=["LangGraph Workflow"])

# ============================================
# MODÈLES PYDANTIC
# ============================================

class WorkflowState(TypedDict):
    """État partagé entre les agents du workflow"""
    file_path: str
    file_name: str
    dataframe: Optional[Any]
    analysis_results: Dict[str, Any]
    charts: List[Dict[str, str]]
    interpretations: List[str]
    errors: List[str]
    current_step: str
    messages: List[str]

class AnalysisRequest(BaseModel):
    """Requête d'analyse"""
    question: Optional[str] = None
    analysis_type: str = "full"  # full, pandas_only, charts_only, interpret_only

class AnalysisResponse(BaseModel):
    """Réponse d'analyse"""
    success: bool
    file_name: str
    analysis: Dict[str, Any]
    charts: List[Dict[str, str]]
    interpretations: List[str]
    tables_html: List[str]
    messages: List[str]
    errors: List[str]

# ============================================
# AGENT PANDAS - ANALYSE DE DONNÉES
# ============================================

class PandasAnalysisAgent:
    """Agent pour l'analyse de données avec Pandas - Version améliorée"""
    
    def __init__(self):
        self.llm = None
        if LANGCHAIN_AVAILABLE:
            try:
                self.llm = ChatGoogleGenerativeAI(
                    model="gemini-1.5-flash",
                    google_api_key=get_next_api_key(),
                    temperature=0.1
                )
                logger.info("✅ LLM Gemini initialisé pour PandasAgent")
            except Exception as e:
                logger.warning(f"⚠️ Erreur init LLM: {e}")
    
    def analyze(self, df: pd.DataFrame, question: str = None) -> Dict[str, Any]:
        """Analyse un DataFrame et retourne les résultats avec insights détaillés"""
        results = {
            "summary": {},
            "statistics": {},
            "insights": [],
            "tables": [],
            "d3_data": {}  # Données pour D3.js
        }
        
        try:
            logger.info(f"📊 [PANDAS AGENT] Analyse du DataFrame: {df.shape}")
            
            # 1. Résumé général
            results["summary"] = {
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
                "memory_usage": f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB"
            }
            
            # 2. Statistiques descriptives
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            
            if numeric_cols:
                stats = df[numeric_cols].describe().to_dict()
                results["statistics"]["numeric"] = stats
                
                # ===== ANALYSE APPROFONDIE DES DONNÉES NUMÉRIQUES =====
                for col in numeric_cols:
                    col_data = df[col].dropna()
                    if len(col_data) == 0:
                        continue
                    
                    # Statistiques de base
                    mean_val = col_data.mean()
                    median_val = col_data.median()
                    std_val = col_data.std()
                    min_val = col_data.min()
                    max_val = col_data.max()
                    
                    # Insight: Écart entre moyenne et médiane (asymétrie)
                    if mean_val != 0:
                        skew_ratio = abs(mean_val - median_val) / abs(mean_val)
                        if skew_ratio > 0.2:
                            direction = "droite" if mean_val > median_val else "gauche"
                            results["insights"].append(
                                f"📊 '{col}': Distribution asymétrique vers la {direction} (moyenne={mean_val:.2f}, médiane={median_val:.2f})"
                            )
                    
                    # Insight: Coefficient de variation (variabilité)
                    if mean_val != 0:
                        cv = (std_val / abs(mean_val)) * 100
                        if cv > 50:
                            results["insights"].append(
                                f"📈 '{col}': Forte variabilité détectée (CV={cv:.1f}%)"
                            )
                    
                    # Insight: Plage de valeurs
                    range_val = max_val - min_val
                    results["insights"].append(
                        f"📏 '{col}': Plage [{min_val:.2f} - {max_val:.2f}], amplitude={range_val:.2f}"
                    )
                    
                    # Détection des anomalies (valeurs aberrantes)
                    q1 = col_data.quantile(0.25)
                    q3 = col_data.quantile(0.75)
                    iqr = q3 - q1
                    outliers = col_data[(col_data < q1 - 1.5*iqr) | (col_data > q3 + 1.5*iqr)]
                    if len(outliers) > 0:
                        pct_outliers = (len(outliers) / len(col_data)) * 100
                        results["insights"].append(
                            f"⚠️ '{col}': {len(outliers)} valeurs aberrantes ({pct_outliers:.1f}% des données)"
                        )
                    
                    # Insight: Valeurs nulles ou zéros
                    zeros = (col_data == 0).sum()
                    if zeros > 0:
                        pct_zeros = (zeros / len(col_data)) * 100
                        results["insights"].append(
                            f"🔢 '{col}': {zeros} valeurs nulles ({pct_zeros:.1f}%)"
                        )
                
                # ===== TOP/BOTTOM ANALYSIS =====
                for col in numeric_cols[:3]:  # Limiter à 3 colonnes
                    col_data = df[col].dropna()
                    if len(col_data) >= 5:
                        top5 = col_data.nlargest(5).tolist()
                        bottom5 = col_data.nsmallest(5).tolist()
                        results["insights"].append(
                            f"🔝 '{col}' - Top 5: {[round(v, 2) for v in top5]}"
                        )
                        results["insights"].append(
                            f"🔻 '{col}' - Bottom 5: {[round(v, 2) for v in bottom5]}"
                        )
            
            # 3. Analyse des valeurs manquantes
            missing = df.isnull().sum()
            missing_pct = (missing / len(df) * 100).round(2)
            results["statistics"]["missing_values"] = {
                col: {"count": int(missing[col]), "percentage": float(missing_pct[col])}
                for col in df.columns if missing[col] > 0
            }
            
            if results["statistics"]["missing_values"]:
                for col, info in results["statistics"]["missing_values"].items():
                    results["insights"].append(
                        f"❓ '{col}': {info['count']} valeurs manquantes ({info['percentage']}%)"
                    )
            else:
                results["insights"].append("✅ Aucune valeur manquante - Données complètes")
            
            # 4. Analyse des colonnes catégorielles
            if cat_cols:
                results["statistics"]["categorical"] = {}
                for col in cat_cols[:5]:
                    value_counts = df[col].value_counts()
                    results["statistics"]["categorical"][col] = value_counts.head(10).to_dict()
                    
                    # Insights sur les catégories
                    n_unique = df[col].nunique()
                    most_common = value_counts.index[0] if len(value_counts) > 0 else "N/A"
                    most_common_pct = (value_counts.iloc[0] / len(df) * 100) if len(value_counts) > 0 else 0
                    
                    results["insights"].append(
                        f"🏷️ '{col}': {n_unique} catégories uniques, plus fréquente='{most_common}' ({most_common_pct:.1f}%)"
                    )
            
            # 5. Corrélations (si colonnes numériques)
            if len(numeric_cols) >= 2:
                corr_matrix = df[numeric_cols].corr()
                results["statistics"]["correlations"] = corr_matrix.to_dict()
                
                # Trouver les fortes corrélations
                strong_corr = []
                for i, col1 in enumerate(numeric_cols):
                    for col2 in numeric_cols[i+1:]:
                        corr = corr_matrix.loc[col1, col2]
                        if abs(corr) > 0.7:
                            strong_corr.append((col1, col2, corr))
                            relation = "positive" if corr > 0 else "négative"
                            results["insights"].append(
                                f"🔗 Corrélation {relation} forte ({corr:.2f}) entre '{col1}' et '{col2}'"
                            )
                
                if not strong_corr:
                    results["insights"].append("📊 Aucune corrélation forte (>0.7) détectée entre les variables")
            
            # 6. Analyse temporelle (si colonne date détectée)
            date_cols = df.select_dtypes(include=['datetime64']).columns.tolist()
            for col in df.columns:
                if 'date' in col.lower() or 'time' in col.lower():
                    try:
                        df[col] = pd.to_datetime(df[col], errors='coerce')
                        if df[col].notna().sum() > 0:
                            date_cols.append(col)
                    except:
                        pass
            
            if date_cols:
                for col in date_cols[:1]:
                    date_data = df[col].dropna()
                    if len(date_data) > 0:
                        results["insights"].append(
                            f"📅 '{col}': Période du {date_data.min()} au {date_data.max()}"
                        )
            
            # 7. Données pour D3.js (visualisations interactives)
            results["d3_data"] = {
                "numeric_distributions": {},
                "categorical_counts": {},
                "correlations": [],
                "time_series": []
            }
            
            # Distributions pour D3.js
            for col in numeric_cols[:5]:
                col_data = df[col].dropna().tolist()
                results["d3_data"]["numeric_distributions"][col] = {
                    "values": col_data[:1000],  # Limiter pour performance
                    "min": float(df[col].min()) if not pd.isna(df[col].min()) else 0,
                    "max": float(df[col].max()) if not pd.isna(df[col].max()) else 0,
                    "mean": float(df[col].mean()) if not pd.isna(df[col].mean()) else 0
                }
            
            # Catégories pour D3.js
            for col in cat_cols[:5]:
                counts = df[col].value_counts().head(10)
                results["d3_data"]["categorical_counts"][col] = [
                    {"category": str(k), "count": int(v)} for k, v in counts.items()
                ]
            
            # Corrélations pour D3.js heatmap
            if len(numeric_cols) >= 2:
                for col1 in numeric_cols[:5]:
                    for col2 in numeric_cols[:5]:
                        corr = corr_matrix.loc[col1, col2]
                        results["d3_data"]["correlations"].append({
                            "x": col1, "y": col2, "value": float(corr) if not pd.isna(corr) else 0
                        })
            
            # 8. Générer des tables HTML pour l'affichage
            results["tables"].append({
                "title": "Aperçu des données (10 premières lignes)",
                "html": df.head(10).to_html(classes="min-w-full border border-gray-200 dark:border-gray-700 rounded-lg", index=False)
            })
            
            if numeric_cols:
                stats_df = df[numeric_cols].describe().round(2)
                results["tables"].append({
                    "title": "Statistiques descriptives",
                    "html": stats_df.to_html(classes="min-w-full border border-gray-200 dark:border-gray-700 rounded-lg")
                })
            
            # 9. Utiliser LLM pour analyse avancée si disponible et question fournie
            if self.llm and question and create_pandas_dataframe_agent:
                try:
                    logger.info(f"🤖 [PANDAS AGENT] Analyse LLM avec question: {question}")
                    agent = create_pandas_dataframe_agent(
                        self.llm,
                        df,
                        verbose=True,
                        allow_dangerous_code=True
                    )
                    llm_response = agent.invoke(question)
                    output = llm_response.get('output', '') if isinstance(llm_response, dict) else str(llm_response)
                    if output:
                        results["insights"].insert(0, f"🤖 Réponse IA: {output}")
                except Exception as e:
                    logger.warning(f"⚠️ Erreur analyse LLM: {e}")
                    results["insights"].append(f"⚠️ Analyse LLM non disponible: {str(e)[:100]}")
            
            logger.info(f"✅ [PANDAS AGENT] Analyse terminée: {len(results['insights'])} insights générés")
            
        except Exception as e:
            logger.error(f"❌ [PANDAS AGENT] Erreur: {e}")
            import traceback
            logger.error(traceback.format_exc())
            results["errors"] = [str(e)]
        
        return results

# ============================================
# AGENT MATPLOTLIB - GÉNÉRATION DE GRAPHIQUES
# ============================================

class MatplotlibAgent:
    """Agent pour la génération de graphiques"""
    
    def generate_charts(self, df: pd.DataFrame, analysis_results: Dict) -> List[Dict[str, str]]:
        """Génère des graphiques basés sur les données"""
        charts = []
        
        if not MATPLOTLIB_AVAILABLE:
            logger.warning("⚠️ Matplotlib non disponible")
            return charts
        
        try:
            logger.info(f"📈 [MATPLOTLIB AGENT] Génération des graphiques")
            
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
            
            # 1. Histogrammes pour colonnes numériques
            for col in numeric_cols[:3]:  # Limiter à 3
                try:
                    fig, ax = plt.subplots(figsize=(10, 6))
                    df[col].hist(ax=ax, bins=20, edgecolor='black', alpha=0.7)
                    ax.set_title(f'Distribution de {col}')
                    ax.set_xlabel(col)
                    ax.set_ylabel('Fréquence')
                    
                    # Convertir en base64
                    buffer = BytesIO()
                    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
                    buffer.seek(0)
                    img_base64 = base64.b64encode(buffer.getvalue()).decode()
                    plt.close(fig)
                    
                    charts.append({
                        "type": "histogram",
                        "title": f"Distribution de {col}",
                        "image": f"data:image/png;base64,{img_base64}"
                    })
                except Exception as e:
                    logger.warning(f"⚠️ Erreur histogramme {col}: {e}")
            
            # 2. Box plots pour détecter les outliers
            if len(numeric_cols) >= 1:
                try:
                    fig, ax = plt.subplots(figsize=(12, 6))
                    df[numeric_cols[:5]].boxplot(ax=ax)
                    ax.set_title('Box Plot - Détection des valeurs aberrantes')
                    plt.xticks(rotation=45)
                    
                    buffer = BytesIO()
                    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
                    buffer.seek(0)
                    img_base64 = base64.b64encode(buffer.getvalue()).decode()
                    plt.close(fig)
                    
                    charts.append({
                        "type": "boxplot",
                        "title": "Box Plot - Valeurs aberrantes",
                        "image": f"data:image/png;base64,{img_base64}"
                    })
                except Exception as e:
                    logger.warning(f"⚠️ Erreur boxplot: {e}")
            
            # 3. Matrice de corrélation
            if len(numeric_cols) >= 2:
                try:
                    fig, ax = plt.subplots(figsize=(10, 8))
                    corr = df[numeric_cols].corr()
                    im = ax.imshow(corr, cmap='coolwarm', aspect='auto')
                    ax.set_xticks(range(len(numeric_cols)))
                    ax.set_yticks(range(len(numeric_cols)))
                    ax.set_xticklabels(numeric_cols, rotation=45, ha='right')
                    ax.set_yticklabels(numeric_cols)
                    plt.colorbar(im)
                    ax.set_title('Matrice de Corrélation')
                    
                    buffer = BytesIO()
                    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
                    buffer.seek(0)
                    img_base64 = base64.b64encode(buffer.getvalue()).decode()
                    plt.close(fig)
                    
                    charts.append({
                        "type": "correlation",
                        "title": "Matrice de Corrélation",
                        "image": f"data:image/png;base64,{img_base64}"
                    })
                except Exception as e:
                    logger.warning(f"⚠️ Erreur corrélation: {e}")
            
            # 4. Graphique en barres pour colonnes catégorielles
            for col in cat_cols[:2]:
                try:
                    fig, ax = plt.subplots(figsize=(10, 6))
                    value_counts = df[col].value_counts().head(10)
                    value_counts.plot(kind='bar', ax=ax, color='steelblue', edgecolor='black')
                    ax.set_title(f'Distribution de {col}')
                    ax.set_xlabel(col)
                    ax.set_ylabel('Nombre')
                    plt.xticks(rotation=45, ha='right')
                    
                    buffer = BytesIO()
                    fig.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
                    buffer.seek(0)
                    img_base64 = base64.b64encode(buffer.getvalue()).decode()
                    plt.close(fig)
                    
                    charts.append({
                        "type": "bar",
                        "title": f"Distribution de {col}",
                        "image": f"data:image/png;base64,{img_base64}"
                    })
                except Exception as e:
                    logger.warning(f"⚠️ Erreur bar chart {col}: {e}")
            
            logger.info(f"✅ [MATPLOTLIB AGENT] {len(charts)} graphiques générés")
            
        except Exception as e:
            logger.error(f"❌ [MATPLOTLIB AGENT] Erreur: {e}")
        
        return charts


# ============================================
# AGENT INTERPRETER - INTERPRÉTATION DES RÉSULTATS
# ============================================

class InterpreterAgent:
    """Agent pour l'interprétation des résultats d'analyse"""
    
    def __init__(self):
        self.llm = None
        if LANGCHAIN_AVAILABLE:
            try:
                self.llm = ChatGoogleGenerativeAI(
                    model="gemini-1.5-flash",
                    google_api_key=get_next_api_key(),
                    temperature=0.3
                )
                logger.info("✅ LLM Gemini initialisé pour InterpreterAgent")
            except Exception as e:
                logger.warning(f"⚠️ Erreur init LLM Interpreter: {e}")
    
    def interpret(self, df: pd.DataFrame, analysis_results: Dict, charts: List) -> List[str]:
        """Interprète les résultats et génère des recommandations"""
        interpretations = []
        
        try:
            logger.info(f"🔍 [INTERPRETER AGENT] Interprétation des résultats")
            
            summary = analysis_results.get("summary", {})
            stats = analysis_results.get("statistics", {})
            insights = analysis_results.get("insights", [])
            
            # 1. Résumé exécutif
            interpretations.append(
                f"📊 **Résumé Exécutif**\n"
                f"Le fichier contient {summary.get('rows', 0)} lignes et {summary.get('columns', 0)} colonnes. "
                f"Utilisation mémoire: {summary.get('memory_usage', 'N/A')}."
            )
            
            # 2. Qualité des données
            missing = stats.get("missing_values", {})
            if missing:
                total_missing = sum(v["count"] for v in missing.values())
                interpretations.append(
                    f"⚠️ **Qualité des Données**\n"
                    f"Attention: {total_missing} valeurs manquantes détectées dans {len(missing)} colonnes. "
                    f"Colonnes concernées: {', '.join(missing.keys())}."
                )
            else:
                interpretations.append(
                    f"✅ **Qualité des Données**\n"
                    f"Aucune valeur manquante détectée. Les données sont complètes."
                )
            
            # 3. Analyse des risques (pour audit)
            numeric_stats = stats.get("numeric", {})
            if numeric_stats:
                risk_indicators = []
                for col, col_stats in numeric_stats.items():
                    if isinstance(col_stats, dict):
                        std = col_stats.get("std", 0)
                        mean = col_stats.get("mean", 1)
                        if mean != 0 and std / abs(mean) > 0.5:
                            risk_indicators.append(f"'{col}' (forte variabilité)")
                
                if risk_indicators:
                    interpretations.append(
                        f"🔴 **Indicateurs de Risque**\n"
                        f"Colonnes avec forte variabilité nécessitant attention: {', '.join(risk_indicators)}."
                    )
            
            # 4. Opportunités identifiées
            if insights:
                interpretations.append(
                    f"💡 **Insights Clés**\n" + "\n".join(f"- {i}" for i in insights[:5])
                )
            
            # 5. Recommandations
            recommendations = []
            if missing:
                recommendations.append("Traiter les valeurs manquantes avant analyse approfondie")
            if any("aberrante" in i.lower() for i in insights):
                recommendations.append("Investiguer les valeurs aberrantes identifiées")
            if any("corrélation" in i.lower() for i in insights):
                recommendations.append("Analyser les relations entre variables corrélées")
            
            if recommendations:
                interpretations.append(
                    f"📋 **Recommandations**\n" + "\n".join(f"- {r}" for r in recommendations)
                )
            
            # 6. Utiliser LLM pour interprétation avancée si disponible
            if self.llm:
                try:
                    prompt = f"""
                    En tant qu'expert en analyse de données et audit, interprète ces résultats:
                    
                    Résumé: {json.dumps(summary, indent=2)}
                    Statistiques: {json.dumps(numeric_stats, indent=2) if numeric_stats else 'N/A'}
                    Insights: {insights}
                    
                    Fournis une interprétation concise (3-4 phrases) sur:
                    1. Les tendances principales
                    2. Les risques potentiels
                    3. Les actions recommandées
                    """
                    
                    response = self.llm.invoke(prompt)
                    if response and response.content:
                        interpretations.append(
                            f"🤖 **Analyse IA**\n{response.content}"
                        )
                except Exception as e:
                    logger.warning(f"⚠️ Erreur interprétation LLM: {e}")
            
            logger.info(f"✅ [INTERPRETER AGENT] {len(interpretations)} interprétations générées")
            
        except Exception as e:
            logger.error(f"❌ [INTERPRETER AGENT] Erreur: {e}")
            interpretations.append(f"❌ Erreur d'interprétation: {str(e)}")
        
        return interpretations

# ============================================
# SMART PANDAS AGENT - ANALYSE INTELLIGENTE
# ============================================

class SmartPandasAgent:
    """
    Agent Pandas intelligent qui utilise le LLM pour générer et exécuter
    du code d'analyse de manière autonome, sans prebuilt functions.
    """
    
    def __init__(self):
        self.llm = None
        if LANGCHAIN_AVAILABLE:
            try:
                self.llm = ChatGoogleGenerativeAI(
                    model="gemini-1.5-flash",
                    google_api_key=get_next_api_key(),
                    temperature=0.2
                )
                logger.info("✅ LLM Gemini initialisé pour SmartPandasAgent")
            except Exception as e:
                logger.warning(f"⚠️ Erreur init LLM SmartPandas: {e}")
    
    def _generate_analysis_code(self, df_info: Dict, question: str = None) -> str:
        """Génère du code Python/Pandas pour analyser les données"""
        
        prompt = f"""Tu es un expert en analyse de données Python/Pandas.
Génère du code Python pour analyser ce DataFrame.

INFORMATIONS SUR LE DATAFRAME:
- Colonnes: {df_info['columns']}
- Types: {df_info['dtypes']}
- Nombre de lignes: {df_info['rows']}
- Aperçu des données: {df_info['sample']}

{"QUESTION SPÉCIFIQUE: " + question if question else "Effectue une analyse exploratoire complète."}

RÈGLES:
1. Le DataFrame est disponible dans la variable 'df'
2. Stocke tous les résultats dans un dictionnaire 'results'
3. Utilise pandas, numpy (disponibles comme pd, np)
4. Génère des insights textuels dans results['insights'] (liste de strings)
5. Génère des données pour graphiques dans results['chart_data']
6. Gère les erreurs avec try/except
7. NE PAS utiliser print(), retourne uniquement 'results'

EXEMPLE DE STRUCTURE:
```python
results = {{'insights': [], 'chart_data': {{}}, 'tables': []}}

# Analyse des colonnes numériques
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
for col in numeric_cols:
    stats = df[col].describe()
    results['insights'].append(f"{{col}}: moyenne={{stats['mean']:.2f}}, écart-type={{stats['std']:.2f}}")

# Ajoute tes analyses ici...

results
```

Génère UNIQUEMENT le code Python, sans markdown ni explications."""

        if not self.llm:
            return self._get_default_analysis_code()
        
        try:
            response = self.llm.invoke(prompt)
            code = response.content.strip()
            # Nettoyer le code des balises markdown
            if code.startswith("```python"):
                code = code[9:]
            if code.startswith("```"):
                code = code[3:]
            if code.endswith("```"):
                code = code[:-3]
            return code.strip()
        except Exception as e:
            logger.warning(f"⚠️ Erreur génération code: {e}")
            return self._get_default_analysis_code()
    
    def _get_default_analysis_code(self) -> str:
        """Code d'analyse par défaut si le LLM n'est pas disponible"""
        return '''
results = {'insights': [], 'chart_data': {}, 'tables': [], 'smart_analysis': {}}

# Analyse des colonnes numériques
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

# Statistiques descriptives
for col in numeric_cols[:5]:
    data = df[col].dropna()
    if len(data) > 0:
        results['insights'].append(f"📊 {col}: moyenne={data.mean():.2f}, médiane={data.median():.2f}, écart-type={data.std():.2f}")
        
        # Détection anomalies
        q1, q3 = data.quantile([0.25, 0.75])
        iqr = q3 - q1
        outliers = data[(data < q1 - 1.5*iqr) | (data > q3 + 1.5*iqr)]
        if len(outliers) > 0:
            results['insights'].append(f"⚠️ {col}: {len(outliers)} valeurs aberrantes détectées")

# Analyse catégorielle
for col in cat_cols[:3]:
    top_values = df[col].value_counts().head(5)
    results['insights'].append(f"🏷️ {col}: {df[col].nunique()} valeurs uniques, top={top_values.index[0]} ({top_values.iloc[0]} occurrences)")

# Corrélations
if len(numeric_cols) >= 2:
    corr = df[numeric_cols].corr()
    for i, c1 in enumerate(numeric_cols):
        for c2 in numeric_cols[i+1:]:
            if abs(corr.loc[c1, c2]) > 0.7:
                results['insights'].append(f"🔗 Forte corrélation ({corr.loc[c1, c2]:.2f}) entre {c1} et {c2}")

# Données pour graphiques
results['chart_data']['distributions'] = {col: df[col].dropna().tolist()[:500] for col in numeric_cols[:3]}
results['chart_data']['categories'] = {col: df[col].value_counts().head(10).to_dict() for col in cat_cols[:3]}

results
'''
    
    def _execute_code(self, code: str, df: pd.DataFrame) -> Dict[str, Any]:
        """Exécute le code généré de manière sécurisée"""
        # Environnement d'exécution restreint
        safe_globals = {
            'pd': pd,
            'np': np,
            'df': df,
            '__builtins__': {
                'len': len, 'range': range, 'enumerate': enumerate,
                'zip': zip, 'map': map, 'filter': filter,
                'sum': sum, 'min': min, 'max': max, 'abs': abs,
                'round': round, 'sorted': sorted, 'list': list,
                'dict': dict, 'set': set, 'tuple': tuple,
                'str': str, 'int': int, 'float': float, 'bool': bool,
                'isinstance': isinstance, 'type': type,
                'Exception': Exception, 'ValueError': ValueError,
            }
        }
        safe_locals = {}
        
        try:
            exec(code, safe_globals, safe_locals)
            return safe_locals.get('results', {'insights': [], 'chart_data': {}, 'error': 'No results returned'})
        except Exception as e:
            logger.error(f"❌ Erreur exécution code: {e}")
            return {'insights': [f"❌ Erreur d'exécution: {str(e)}"], 'chart_data': {}, 'error': str(e)}
    
    def _generate_conclusion(self, df: pd.DataFrame, insights: List[str], question: str = None) -> str:
        """Génère une conclusion synthétique basée sur les insights"""
        if not self.llm:
            # Conclusion par défaut sans LLM
            n_insights = len(insights)
            numeric_cols = len(df.select_dtypes(include=[np.number]).columns)
            cat_cols = len(df.select_dtypes(include=['object', 'category']).columns)
            return f"📋 **Conclusion SmartPandasAgent**: Analyse de {len(df)} lignes avec {numeric_cols} colonnes numériques et {cat_cols} colonnes catégorielles. {n_insights} observations identifiées."
        
        try:
            prompt = f"""En tant qu'expert data analyst, génère une CONCLUSION SYNTHÉTIQUE (3-4 phrases max) basée sur ces insights:

INSIGHTS TROUVÉS:
{chr(10).join(insights[:10])}

{"QUESTION INITIALE: " + question if question else ""}

DONNÉES: {len(df)} lignes, {len(df.columns)} colonnes

Génère une conclusion professionnelle qui résume les points clés et donne une recommandation actionnable.
Commence par "📋 **Conclusion SmartPandasAgent**:" """
            
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            return f"📋 **Conclusion SmartPandasAgent**: {len(insights)} insights générés à partir de l'analyse des données."

    def analyze(self, df: pd.DataFrame, question: str = None) -> Dict[str, Any]:
        """Analyse intelligente du DataFrame"""
        logger.info(f"🧠 [SMART PANDAS] Analyse intelligente en cours...")
        
        # Préparer les infos du DataFrame pour le LLM
        df_info = {
            'columns': list(df.columns),
            'dtypes': {col: str(dtype) for col, dtype in df.dtypes.items()},
            'rows': len(df),
            'sample': df.head(3).to_dict('records')
        }
        
        # Générer le code d'analyse
        code = self._generate_analysis_code(df_info, question)
        logger.info(f"📝 Code généré ({len(code)} caractères)")
        
        # Exécuter le code
        results = self._execute_code(code, df)
        
        # Générer la conclusion
        insights = results.get('insights', [])
        conclusion = self._generate_conclusion(df, insights, question)
        results['conclusion'] = conclusion
        
        # Ajouter le code généré pour transparence
        results['generated_code'] = code
        results['agent'] = 'SmartPandasAgent'
        
        logger.info(f"✅ [SMART PANDAS] {len(results.get('insights', []))} insights générés")
        return results


# ============================================
# PYTHON REPL AGENT - EXÉCUTION CODE DYNAMIQUE
# ============================================

class PythonREPLAgent:
    """
    Agent Python REPL qui génère et exécute du code Python arbitraire
    pour répondre à des questions complexes sur les données.
    """
    
    def __init__(self):
        self.llm = None
        self.execution_history = []
        if LANGCHAIN_AVAILABLE:
            try:
                self.llm = ChatGoogleGenerativeAI(
                    model="gemini-1.5-flash",
                    google_api_key=get_next_api_key(),
                    temperature=0.1
                )
                logger.info("✅ LLM Gemini initialisé pour PythonREPLAgent")
            except Exception as e:
                logger.warning(f"⚠️ Erreur init LLM PythonREPL: {e}")
    
    def _generate_code_for_task(self, task: str, df_info: Dict, context: str = "") -> str:
        """Génère du code Python pour une tâche spécifique"""
        
        prompt = f"""Tu es un expert Python qui écrit du code pour analyser des données.

TÂCHE: {task}

DATAFRAME DISPONIBLE (variable 'df'):
- Colonnes: {df_info['columns']}
- Types: {df_info['dtypes']}
- {df_info['rows']} lignes

{f"CONTEXTE PRÉCÉDENT: {context}" if context else ""}

RÈGLES STRICTES:
1. Écris UNIQUEMENT du code Python exécutable
2. Le DataFrame est dans la variable 'df'
3. pandas (pd) et numpy (np) sont disponibles
4. Stocke le résultat final dans la variable 'result'
5. 'result' doit être un dictionnaire avec:
   - 'answer': réponse textuelle à la question
   - 'data': données structurées (dict, list, ou DataFrame.to_dict())
   - 'visualization': données pour graphique (optionnel)
6. Gère les erreurs potentielles
7. PAS de print(), PAS de commentaires excessifs

EXEMPLE:
```python
result = {{'answer': '', 'data': {{}}, 'visualization': None}}
try:
    # Ton code ici
    total = df['montant'].sum()
    result['answer'] = f"Le total est {{total:.2f}}"
    result['data'] = {{'total': total}}
except Exception as e:
    result['answer'] = f"Erreur: {{str(e)}}"
result
```

Génère le code Python:"""

        if not self.llm:
            return self._get_fallback_code(task)
        
        try:
            response = self.llm.invoke(prompt)
            code = response.content.strip()
            # Nettoyer
            for marker in ["```python", "```py", "```"]:
                code = code.replace(marker, "")
            return code.strip()
        except Exception as e:
            logger.warning(f"⚠️ Erreur génération: {e}")
            return self._get_fallback_code(task)
    
    def _get_fallback_code(self, task: str) -> str:
        """Code de fallback si le LLM échoue"""
        return f'''
result = {{'answer': '', 'data': {{}}, 'visualization': None}}
try:
    # Analyse basique
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    if numeric_cols:
        summary = df[numeric_cols].describe().to_dict()
        result['data'] = summary
        result['answer'] = f"Analyse de {{len(numeric_cols)}} colonnes numériques effectuée. Tâche demandée: {task}"
    else:
        result['answer'] = "Aucune colonne numérique trouvée pour l'analyse."
        result['data'] = {{'columns': list(df.columns)}}
except Exception as e:
    result['answer'] = f"Erreur lors de l'analyse: {{str(e)}}"
result
'''
    
    def _execute_safely(self, code: str, df: pd.DataFrame) -> Dict[str, Any]:
        """Exécute le code de manière sécurisée"""
        safe_globals = {
            'pd': pd,
            'np': np,
            'df': df,
            'datetime': datetime,
            '__builtins__': {
                'len': len, 'range': range, 'enumerate': enumerate,
                'zip': zip, 'map': map, 'filter': filter,
                'sum': sum, 'min': min, 'max': max, 'abs': abs,
                'round': round, 'sorted': sorted, 'list': list,
                'dict': dict, 'set': set, 'tuple': tuple,
                'str': str, 'int': int, 'float': float, 'bool': bool,
                'isinstance': isinstance, 'type': type,
                'Exception': Exception, 'ValueError': ValueError,
                'KeyError': KeyError, 'TypeError': TypeError,
            }
        }
        safe_locals = {}
        
        try:
            exec(code, safe_globals, safe_locals)
            result = safe_locals.get('result', {})
            if not isinstance(result, dict):
                result = {'answer': str(result), 'data': {}}
            return result
        except Exception as e:
            return {'answer': f"❌ Erreur d'exécution: {str(e)}", 'data': {}, 'error': str(e)}
    
    def _generate_conclusion(self, task: str, answer: str, data: Dict) -> str:
        """Génère une conclusion pour la tâche exécutée"""
        if not self.llm:
            return f"🐍 **Conclusion PythonREPLAgent**: Tâche '{task[:50]}...' exécutée. {answer}"
        
        try:
            prompt = f"""En tant qu'expert Python, génère une CONCLUSION SYNTHÉTIQUE (2-3 phrases) pour cette tâche:

TÂCHE: {task}
RÉSULTAT: {answer}
DONNÉES: {json.dumps(data, default=str)[:500] if data else 'N/A'}

Génère une conclusion professionnelle qui résume le résultat et son implication.
Commence par "🐍 **Conclusion PythonREPLAgent**:" """
            
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception as e:
            return f"🐍 **Conclusion PythonREPLAgent**: {answer}"

    def execute_task(self, df: pd.DataFrame, task: str) -> Dict[str, Any]:
        """Exécute une tâche d'analyse sur le DataFrame"""
        logger.info(f"🐍 [PYTHON REPL] Tâche: {task[:50]}...")
        
        df_info = {
            'columns': list(df.columns),
            'dtypes': {col: str(dtype) for col, dtype in df.dtypes.items()},
            'rows': len(df)
        }
        
        # Générer et exécuter le code
        code = self._generate_code_for_task(task, df_info)
        result = self._execute_safely(code, df)
        
        # Générer la conclusion
        conclusion = self._generate_conclusion(task, result.get('answer', ''), result.get('data', {}))
        result['conclusion'] = conclusion
        
        # Historique
        self.execution_history.append({
            'task': task,
            'code': code,
            'success': 'error' not in result,
            'timestamp': datetime.now().isoformat()
        })
        
        result['generated_code'] = code
        result['agent'] = 'PythonREPLAgent'
        
        logger.info(f"✅ [PYTHON REPL] Tâche terminée")
        return result
    
    def multi_step_analysis(self, df: pd.DataFrame, questions: List[str]) -> List[Dict[str, Any]]:
        """Exécute plusieurs analyses en séquence"""
        results = []
        context = ""
        
        for i, question in enumerate(questions):
            logger.info(f"🔄 [PYTHON REPL] Étape {i+1}/{len(questions)}")
            
            df_info = {
                'columns': list(df.columns),
                'dtypes': {col: str(dtype) for col, dtype in df.dtypes.items()},
                'rows': len(df)
            }
            
            code = self._generate_code_for_task(question, df_info, context)
            result = self._execute_safely(code, df)
            result['question'] = question
            result['step'] = i + 1
            result['generated_code'] = code
            results.append(result)
            
            # Mettre à jour le contexte pour la prochaine question
            if result.get('answer'):
                context += f"\nÉtape {i+1}: {result['answer']}"
        
        return results


# ============================================
# WORKFLOW LANGGRAPH
# ============================================

class LangGraphWorkflow:
    """Orchestrateur du workflow LangGraph"""
    
    def __init__(self):
        self.pandas_agent = PandasAnalysisAgent()
        self.matplotlib_agent = MatplotlibAgent()
        self.interpreter_agent = InterpreterAgent()
        self.smart_pandas_agent = SmartPandasAgent()
        self.python_repl_agent = PythonREPLAgent()
        self.graph = None
        
        if LANGGRAPH_AVAILABLE:
            self._build_graph()
    
    def _build_graph(self):
        """Construit le graphe LangGraph"""
        try:
            # Définir le graphe d'état
            workflow = StateGraph(WorkflowState)
            
            # Ajouter les nœuds
            workflow.add_node("load_data", self._load_data_node)
            workflow.add_node("pandas_analysis", self._pandas_analysis_node)
            workflow.add_node("generate_charts", self._generate_charts_node)
            workflow.add_node("interpret_results", self._interpret_results_node)
            
            # Définir les transitions
            workflow.set_entry_point("load_data")
            workflow.add_edge("load_data", "pandas_analysis")
            workflow.add_edge("pandas_analysis", "generate_charts")
            workflow.add_edge("generate_charts", "interpret_results")
            workflow.add_edge("interpret_results", END)
            
            # Compiler le graphe
            self.graph = workflow.compile()
            logger.info("✅ Graphe LangGraph compilé")
            
        except Exception as e:
            logger.error(f"❌ Erreur construction graphe: {e}")
    
    def _load_data_node(self, state: WorkflowState) -> WorkflowState:
        """Nœud de chargement des données"""
        try:
            file_path = state["file_path"]
            logger.info(f"📂 [LOAD] Chargement: {file_path}")
            
            # Détecter le type de fichier
            if file_path.endswith('.xlsx') or file_path.endswith('.xls'):
                df = pd.read_excel(file_path)
            elif file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            else:
                raise ValueError(f"Format non supporté: {file_path}")
            
            state["dataframe"] = df
            state["messages"].append(f"✅ Fichier chargé: {len(df)} lignes, {len(df.columns)} colonnes")
            state["current_step"] = "loaded"
            
        except Exception as e:
            state["errors"].append(f"Erreur chargement: {str(e)}")
            state["current_step"] = "error"
        
        return state
    
    def _pandas_analysis_node(self, state: WorkflowState) -> WorkflowState:
        """Nœud d'analyse Pandas"""
        try:
            df = state["dataframe"]
            if df is None:
                raise ValueError("DataFrame non disponible")
            
            logger.info(f"📊 [PANDAS] Analyse en cours...")
            results = self.pandas_agent.analyze(df)
            
            state["analysis_results"] = results
            state["messages"].append(f"✅ Analyse terminée: {len(results.get('insights', []))} insights")
            state["current_step"] = "analyzed"
            
        except Exception as e:
            state["errors"].append(f"Erreur analyse: {str(e)}")
        
        return state
    
    def _generate_charts_node(self, state: WorkflowState) -> WorkflowState:
        """Nœud de génération de graphiques"""
        try:
            df = state["dataframe"]
            analysis = state["analysis_results"]
            
            logger.info(f"📈 [CHARTS] Génération des graphiques...")
            charts = self.matplotlib_agent.generate_charts(df, analysis)
            
            state["charts"] = charts
            state["messages"].append(f"✅ {len(charts)} graphiques générés")
            state["current_step"] = "charts_generated"
            
        except Exception as e:
            state["errors"].append(f"Erreur graphiques: {str(e)}")
        
        return state
    
    def _interpret_results_node(self, state: WorkflowState) -> WorkflowState:
        """Nœud d'interprétation"""
        try:
            df = state["dataframe"]
            analysis = state["analysis_results"]
            charts = state["charts"]
            
            logger.info(f"🔍 [INTERPRET] Interprétation en cours...")
            interpretations = self.interpreter_agent.interpret(df, analysis, charts)
            
            state["interpretations"] = interpretations
            state["messages"].append(f"✅ {len(interpretations)} interprétations générées")
            state["current_step"] = "completed"
            
        except Exception as e:
            state["errors"].append(f"Erreur interprétation: {str(e)}")
        
        return state
    
    async def run(self, file_path: str, file_name: str, question: str = None) -> Dict[str, Any]:
        """Exécute le workflow complet"""
        logger.info("═══════════════════════════════════════════════════════════")
        logger.info("🚀 [LANGGRAPH WORKFLOW] DÉMARRAGE")
        logger.info("═══════════════════════════════════════════════════════════")
        
        # État initial
        initial_state: WorkflowState = {
            "file_path": file_path,
            "file_name": file_name,
            "dataframe": None,
            "analysis_results": {},
            "charts": [],
            "interpretations": [],
            "errors": [],
            "current_step": "init",
            "messages": []
        }
        
        try:
            if self.graph:
                # Exécuter via LangGraph
                final_state = await asyncio.to_thread(
                    lambda: self.graph.invoke(initial_state)
                )
            else:
                # Exécution séquentielle sans LangGraph
                state = initial_state
                state = self._load_data_node(state)
                if state["dataframe"] is not None:
                    state = self._pandas_analysis_node(state)
                    state = self._generate_charts_node(state)
                    state = self._interpret_results_node(state)
                final_state = state
            
            # Préparer la réponse
            tables_html = []
            if final_state.get("analysis_results"):
                for table in final_state["analysis_results"].get("tables", []):
                    tables_html.append(table.get("html", ""))
            
            # Générer les conclusions des agents
            agent_conclusions = []
            analysis_results = final_state.get("analysis_results", {})
            insights = analysis_results.get("insights", [])
            charts = final_state.get("charts", [])
            interpretations = final_state.get("interpretations", [])
            
            # Conclusion PandasAnalysisAgent
            agent_conclusions.append({
                "agent": "PandasAnalysisAgent",
                "icon": "📊",
                "conclusion": f"📊 **Conclusion PandasAnalysisAgent**: Analyse statistique complète avec {len(insights)} observations identifiées sur les données."
            })
            
            # Conclusion MatplotlibAgent
            if charts:
                chart_types = list(set([c.get("type", "unknown") for c in charts]))
                agent_conclusions.append({
                    "agent": "MatplotlibAgent",
                    "icon": "📈",
                    "conclusion": f"📈 **Conclusion MatplotlibAgent**: {len(charts)} visualisations générées ({', '.join(chart_types)}) pour illustrer les distributions et corrélations."
                })
            
            # Conclusion InterpreterAgent
            if interpretations:
                agent_conclusions.append({
                    "agent": "InterpreterAgent",
                    "icon": "🔍",
                    "conclusion": f"🔍 **Conclusion InterpreterAgent**: {len(interpretations)} interprétations et recommandations générées pour guider l'analyse."
                })
            
            result = {
                "success": len(final_state.get("errors", [])) == 0,
                "file_name": file_name,
                "analysis": final_state.get("analysis_results", {}),
                "charts": final_state.get("charts", []),
                "interpretations": final_state.get("interpretations", []),
                "tables_html": tables_html,
                "messages": final_state.get("messages", []),
                "errors": final_state.get("errors", []),
                "agents_used": ["PandasAnalysisAgent", "MatplotlibAgent", "InterpreterAgent"],
                "agent_conclusions": agent_conclusions
            }
            
            logger.info("═══════════════════════════════════════════════════════════")
            logger.info("✅ [LANGGRAPH WORKFLOW] TERMINÉ")
            logger.info("═══════════════════════════════════════════════════════════")
            
            return result
            
        except Exception as e:
            logger.error(f"❌ [LANGGRAPH WORKFLOW] Erreur: {e}")
            return {
                "success": False,
                "file_name": file_name,
                "analysis": {},
                "charts": [],
                "interpretations": [],
                "tables_html": [],
                "messages": [],
                "errors": [str(e)]
            }

# Instance globale du workflow
workflow_instance = LangGraphWorkflow()

# ============================================
# ENDPOINTS API
# ============================================

@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_file(
    file: UploadFile = File(...),
    question: Optional[str] = Form(None),
    analysis_type: str = Form("full")
):
    """
    Endpoint principal pour analyser un fichier Excel/CSV.
    Utilise le workflow LangGraph avec les 3 agents.
    """
    try:
        logger.info(f"📥 Fichier reçu: {file.filename}")
        
        # Sauvegarder le fichier temporairement
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Exécuter le workflow
            result = await workflow_instance.run(tmp_path, file.filename, question)
            
            return AnalysisResponse(**result)
            
        finally:
            # Nettoyer le fichier temporaire
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
        
    except Exception as e:
        logger.error(f"❌ Erreur endpoint /analyze: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def get_workflow_status():
    """Retourne le statut du workflow LangGraph"""
    return {
        "langgraph_available": LANGGRAPH_AVAILABLE,
        "langchain_available": LANGCHAIN_AVAILABLE,
        "matplotlib_available": MATPLOTLIB_AVAILABLE,
        "agents": {
            "pandas": "ready",
            "matplotlib": "ready" if MATPLOTLIB_AVAILABLE else "unavailable",
            "interpreter": "ready"
        },
        "api_keys_configured": len(GEMINI_API_KEYS),
        "message": "Workflow LangGraph prêt" if LANGGRAPH_AVAILABLE else "Mode séquentiel (sans LangGraph)"
    }

@router.post("/quick-analyze")
async def quick_analyze(
    file: UploadFile = File(...)
):
    """
    Analyse rapide sans LLM - uniquement statistiques et graphiques.
    """
    try:
        # Sauvegarder le fichier
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Charger les données
            if file.filename.endswith('.xlsx') or file.filename.endswith('.xls'):
                df = pd.read_excel(tmp_path)
            else:
                df = pd.read_csv(tmp_path)
            
            # Analyse rapide
            pandas_agent = PandasAnalysisAgent()
            analysis = pandas_agent.analyze(df)
            
            # Graphiques
            matplotlib_agent = MatplotlibAgent()
            charts = matplotlib_agent.generate_charts(df, analysis)
            
            return {
                "success": True,
                "file_name": file.filename,
                "rows": len(df),
                "columns": len(df.columns),
                "analysis": analysis,
                "charts": charts
            }
            
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
        
    except Exception as e:
        logger.error(f"❌ Erreur quick-analyze: {e}")
        raise HTTPException(status_code=500, detail=str(e))


# ============================================
# NOUVEAUX ENDPOINTS - AGENTS INTELLIGENTS
# ============================================

@router.post("/smart-analyze")
async def smart_analyze(
    file: UploadFile = File(...),
    question: Optional[str] = Form(None)
):
    """
    Analyse intelligente avec SmartPandasAgent.
    Génère et exécute du code Python de manière autonome.
    """
    try:
        logger.info(f"🧠 [SMART ANALYZE] Fichier: {file.filename}")
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Charger les données
            if file.filename.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(tmp_path)
            else:
                df = pd.read_csv(tmp_path)
            
            # Analyse intelligente
            smart_agent = SmartPandasAgent()
            analysis = smart_agent.analyze(df, question)
            
            # Générer aussi les graphiques
            matplotlib_agent = MatplotlibAgent()
            charts = matplotlib_agent.generate_charts(df, {"insights": analysis.get("insights", [])})
            
            # Construire les conclusions des agents
            agent_conclusions = []
            if analysis.get("conclusion"):
                agent_conclusions.append({
                    "agent": "SmartPandasAgent",
                    "icon": "🧠",
                    "conclusion": analysis.get("conclusion")
                })
            if charts:
                agent_conclusions.append({
                    "agent": "MatplotlibAgent",
                    "icon": "📈",
                    "conclusion": f"📈 **Conclusion MatplotlibAgent**: {len(charts)} visualisations générées pour illustrer les données."
                })
            
            return {
                "success": True,
                "file_name": file.filename,
                "rows": len(df),
                "columns": len(df.columns),
                "analysis": analysis,
                "charts": charts,
                "agent": "SmartPandasAgent",
                "agents_used": ["SmartPandasAgent", "MatplotlibAgent"],
                "agent_conclusions": agent_conclusions,
                "conclusion": analysis.get("conclusion", ""),
                "insights": analysis.get("insights", []),
                "generated_code": analysis.get("generated_code", "")
            }
            
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
        
    except Exception as e:
        logger.error(f"❌ Erreur smart-analyze: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/python-repl")
async def python_repl_analyze(
    file: UploadFile = File(...),
    task: str = Form(...),
    multi_step: bool = Form(False)
):
    """
    Exécute une tâche d'analyse avec PythonREPLAgent.
    Génère et exécute du code Python pour répondre à la question.
    """
    try:
        logger.info(f"🐍 [PYTHON REPL] Tâche: {task[:50]}...")
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Charger les données
            if file.filename.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(tmp_path)
            else:
                df = pd.read_csv(tmp_path)
            
            # Exécuter la tâche
            repl_agent = PythonREPLAgent()
            
            if multi_step and '|' in task:
                # Multi-step: séparer les questions par |
                questions = [q.strip() for q in task.split('|')]
                results = repl_agent.multi_step_analysis(df, questions)
                
                # Construire les conclusions pour chaque étape
                agent_conclusions = []
                for r in results:
                    if r.get('conclusion'):
                        agent_conclusions.append({
                            "agent": f"PythonREPLAgent (Étape {r.get('step', '?')})",
                            "icon": "🐍",
                            "conclusion": r.get('conclusion')
                        })
                
                return {
                    "success": True,
                    "file_name": file.filename,
                    "multi_step": True,
                    "steps": len(results),
                    "results": results,
                    "agent": "PythonREPLAgent",
                    "agents_used": ["PythonREPLAgent"],
                    "agent_conclusions": agent_conclusions
                }
            else:
                result = repl_agent.execute_task(df, task)
                
                # Construire les conclusions
                agent_conclusions = []
                if result.get('conclusion'):
                    agent_conclusions.append({
                        "agent": "PythonREPLAgent",
                        "icon": "🐍",
                        "conclusion": result.get('conclusion')
                    })
                
                return {
                    "success": 'error' not in result,
                    "file_name": file.filename,
                    "result": result,
                    "agent": "PythonREPLAgent",
                    "agents_used": ["PythonREPLAgent"],
                    "agent_conclusions": agent_conclusions,
                    "conclusion": result.get("conclusion", ""),
                    "generated_code": result.get("generated_code", "")
                }
            
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
        
    except Exception as e:
        logger.error(f"❌ Erreur python-repl: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/intelligent-workflow")
async def intelligent_workflow(
    file: UploadFile = File(...),
    question: Optional[str] = Form(None),
    use_smart_agents: bool = Form(True)
):
    """
    Workflow complet avec agents intelligents.
    Combine SmartPandasAgent + PythonREPLAgent + MatplotlibAgent + InterpreterAgent.
    """
    try:
        logger.info(f"🚀 [INTELLIGENT WORKFLOW] Démarrage...")
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(file.filename)[1]) as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name
        
        try:
            # Charger les données
            if file.filename.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(tmp_path)
            else:
                df = pd.read_csv(tmp_path)
            
            results = {
                "success": True,
                "file_name": file.filename,
                "rows": len(df),
                "columns": len(df.columns),
                "agents_used": [],
                "agent_conclusions": [],  # NOUVEAU: Conclusions par agent
                "insights": [],
                "charts": [],
                "interpretations": [],
                "generated_codes": [],
                "messages": []
            }
            
            # 1. SmartPandasAgent - Analyse intelligente
            if use_smart_agents:
                smart_agent = SmartPandasAgent()
                smart_analysis = smart_agent.analyze(df, question)
                results["agents_used"].append("SmartPandasAgent")
                results["insights"].extend(smart_analysis.get("insights", []))
                results["generated_codes"].append({
                    "agent": "SmartPandasAgent",
                    "code": smart_analysis.get("generated_code", "")
                })
                # Ajouter la conclusion
                if smart_analysis.get("conclusion"):
                    results["agent_conclusions"].append({
                        "agent": "SmartPandasAgent",
                        "icon": "🧠",
                        "conclusion": smart_analysis.get("conclusion"),
                        "insights_count": len(smart_analysis.get("insights", []))
                    })
                results["messages"].append(f"✅ SmartPandasAgent: {len(smart_analysis.get('insights', []))} insights")
            
            # 2. PythonREPLAgent - Réponse à la question spécifique
            if question and use_smart_agents:
                repl_agent = PythonREPLAgent()
                repl_result = repl_agent.execute_task(df, question)
                results["agents_used"].append("PythonREPLAgent")
                if repl_result.get("answer"):
                    results["insights"].insert(0, f"🤖 Réponse: {repl_result['answer']}")
                results["generated_codes"].append({
                    "agent": "PythonREPLAgent",
                    "code": repl_result.get("generated_code", "")
                })
                # Ajouter la conclusion
                if repl_result.get("conclusion"):
                    results["agent_conclusions"].append({
                        "agent": "PythonREPLAgent",
                        "icon": "🐍",
                        "conclusion": repl_result.get("conclusion"),
                        "task": question,
                        "answer": repl_result.get("answer", "")
                    })
                results["messages"].append(f"✅ PythonREPLAgent: Tâche exécutée")
            
            # 3. PandasAnalysisAgent - Analyse classique
            pandas_agent = PandasAnalysisAgent()
            pandas_analysis = pandas_agent.analyze(df, question)
            results["agents_used"].append("PandasAnalysisAgent")
            # Ajouter les insights non dupliqués
            existing_insights = set(results["insights"])
            for insight in pandas_analysis.get("insights", []):
                if insight not in existing_insights:
                    results["insights"].append(insight)
            # Conclusion PandasAnalysisAgent
            pandas_conclusion = f"📊 **Conclusion PandasAnalysisAgent**: Analyse de {len(df)} lignes et {len(df.columns)} colonnes. {len(pandas_analysis.get('insights', []))} observations statistiques identifiées."
            results["agent_conclusions"].append({
                "agent": "PandasAnalysisAgent",
                "icon": "📊",
                "conclusion": pandas_conclusion,
                "insights_count": len(pandas_analysis.get("insights", []))
            })
            results["messages"].append(f"✅ PandasAnalysisAgent: Analyse complète")
            
            # 4. MatplotlibAgent - Graphiques
            matplotlib_agent = MatplotlibAgent()
            charts = matplotlib_agent.generate_charts(df, pandas_analysis)
            results["charts"] = charts
            results["agents_used"].append("MatplotlibAgent")
            # Conclusion MatplotlibAgent
            chart_types = [c.get("type", "unknown") for c in charts]
            matplotlib_conclusion = f"📈 **Conclusion MatplotlibAgent**: {len(charts)} visualisations générées ({', '.join(set(chart_types))}). Les graphiques permettent de visualiser les distributions et corrélations des données."
            results["agent_conclusions"].append({
                "agent": "MatplotlibAgent",
                "icon": "📈",
                "conclusion": matplotlib_conclusion,
                "charts_count": len(charts),
                "chart_types": list(set(chart_types))
            })
            results["messages"].append(f"✅ MatplotlibAgent: {len(charts)} graphiques")
            
            # 5. InterpreterAgent - Interprétation (DERNIER)
            interpreter_agent = InterpreterAgent()
            interpretations = interpreter_agent.interpret(df, pandas_analysis, charts)
            results["interpretations"] = interpretations
            results["agents_used"].append("InterpreterAgent")
            # Conclusion InterpreterAgent (synthèse finale)
            interpreter_conclusion = f"🔍 **Conclusion InterpreterAgent**: Synthèse finale de l'analyse. {len(interpretations)} interprétations et recommandations générées pour guider la prise de décision."
            results["agent_conclusions"].append({
                "agent": "InterpreterAgent",
                "icon": "🔍",
                "conclusion": interpreter_conclusion,
                "interpretations_count": len(interpretations)
            })
            results["messages"].append(f"✅ InterpreterAgent: {len(interpretations)} interprétations")
            
            # Ajouter les données D3.js
            results["d3_data"] = pandas_analysis.get("d3_data", {})
            results["tables_html"] = [t.get("html", "") for t in pandas_analysis.get("tables", [])]
            
            logger.info(f"✅ [INTELLIGENT WORKFLOW] Terminé - {len(results['agents_used'])} agents utilisés")
            
            return results
            
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
        
    except Exception as e:
        logger.error(f"❌ Erreur intelligent-workflow: {e}")
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/agents")
async def list_agents():
    """Liste tous les agents disponibles et leurs capacités"""
    return {
        "agents": [
            {
                "name": "PandasAnalysisAgent",
                "type": "classic",
                "description": "Analyse statistique classique avec Pandas",
                "capabilities": ["statistiques descriptives", "détection anomalies", "corrélations", "analyse catégorielle"]
            },
            {
                "name": "SmartPandasAgent",
                "type": "intelligent",
                "description": "Agent intelligent qui génère du code Python/Pandas via LLM",
                "capabilities": ["génération de code", "analyse adaptative", "réponse aux questions"]
            },
            {
                "name": "PythonREPLAgent",
                "type": "intelligent",
                "description": "Agent REPL Python pour exécuter des tâches complexes",
                "capabilities": ["exécution de code", "analyse multi-étapes", "calculs personnalisés"]
            },
            {
                "name": "MatplotlibAgent",
                "type": "visualization",
                "description": "Génération de graphiques avec Matplotlib",
                "capabilities": ["histogrammes", "boxplots", "corrélations", "bar charts"]
            },
            {
                "name": "InterpreterAgent",
                "type": "interpretation",
                "description": "Interprétation des résultats avec LLM",
                "capabilities": ["résumé exécutif", "analyse des risques", "recommandations"]
            }
        ],
        "endpoints": {
            "/langgraph/analyze": "Workflow classique (3 agents)",
            "/langgraph/smart-analyze": "SmartPandasAgent seul",
            "/langgraph/python-repl": "PythonREPLAgent seul",
            "/langgraph/intelligent-workflow": "Tous les agents combinés"
        }
    }
