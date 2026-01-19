"""
LangGraph Studio - Configuration pour ClaraVerse
Expose le workflow multi-agents pour visualisation dans LangGraph Studio
"""

import os
from typing import TypedDict, Annotated, List, Dict, Any, Optional
from datetime import datetime

# LangGraph imports
try:
    from langgraph.graph import StateGraph, END
    from langgraph.graph.message import add_messages
    LANGGRAPH_AVAILABLE = True
except ImportError:
    LANGGRAPH_AVAILABLE = False
    print("⚠️ LangGraph non disponible")

# LangChain imports
try:
    from langchain_google_genai import ChatGoogleGenerativeAI
    from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False
    print("⚠️ LangChain non disponible")

import pandas as pd
import numpy as np

# API Keys
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY", "AIzaSyCR-LFkvj--6UtTz7_-HSnN2n9WE6b23k8")


# ============================================
# STATE DEFINITION
# ============================================

class AgentState(TypedDict):
    """État partagé entre les agents du workflow"""
    messages: Annotated[List, add_messages]
    file_path: Optional[str]
    dataframe: Optional[Any]
    analysis_results: Dict[str, Any]
    charts: List[Dict[str, str]]
    insights: List[str]
    conclusions: List[Dict[str, str]]
    current_agent: str
    errors: List[str]


# ============================================
# AGENTS
# ============================================

def create_llm():
    """Crée une instance du LLM Gemini"""
    if LANGCHAIN_AVAILABLE:
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-flash",
            google_api_key=GEMINI_API_KEY,
            temperature=0.2
        )
    return None


def pandas_agent(state: AgentState) -> AgentState:
    """Agent Pandas - Analyse statistique des données"""
    state["current_agent"] = "PandasAgent"
    
    try:
        df = state.get("dataframe")
        if df is None:
            state["errors"].append("Aucun DataFrame chargé")
            return state
        
        insights = []
        
        # Statistiques de base
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        insights.append(f"📊 Dataset: {len(df)} lignes, {len(df.columns)} colonnes")
        insights.append(f"📈 Colonnes numériques: {len(numeric_cols)}")
        insights.append(f"🏷️ Colonnes catégorielles: {len(cat_cols)}")
        
        # Analyse des colonnes numériques
        for col in numeric_cols[:5]:
            data = df[col].dropna()
            if len(data) > 0:
                insights.append(
                    f"📊 {col}: moy={data.mean():.2f}, méd={data.median():.2f}, "
                    f"min={data.min():.2f}, max={data.max():.2f}"
                )
                
                # Détection anomalies
                q1, q3 = data.quantile([0.25, 0.75])
                iqr = q3 - q1
                outliers = data[(data < q1 - 1.5*iqr) | (data > q3 + 1.5*iqr)]
                if len(outliers) > 0:
                    insights.append(f"⚠️ {col}: {len(outliers)} valeurs aberrantes")
        
        # Valeurs manquantes
        missing = df.isnull().sum()
        missing_cols = missing[missing > 0]
        if len(missing_cols) > 0:
            for col in missing_cols.index[:3]:
                pct = (missing_cols[col] / len(df)) * 100
                insights.append(f"❓ {col}: {missing_cols[col]} valeurs manquantes ({pct:.1f}%)")
        else:
            insights.append("✅ Aucune valeur manquante")
        
        # Corrélations
        if len(numeric_cols) >= 2:
            corr = df[numeric_cols].corr()
            for i, c1 in enumerate(numeric_cols[:5]):
                for c2 in numeric_cols[i+1:5]:
                    if abs(corr.loc[c1, c2]) > 0.7:
                        insights.append(f"🔗 Corrélation forte ({corr.loc[c1, c2]:.2f}): {c1} ↔ {c2}")
        
        state["insights"].extend(insights)
        state["analysis_results"]["pandas"] = {
            "rows": len(df),
            "columns": len(df.columns),
            "numeric_cols": numeric_cols,
            "cat_cols": cat_cols
        }
        
        # Conclusion
        state["conclusions"].append({
            "agent": "PandasAgent",
            "icon": "🐼",
            "conclusion": f"Analyse de {len(df)} lignes avec {len(insights)} observations. "
                         f"{len(numeric_cols)} colonnes numériques et {len(cat_cols)} catégorielles analysées."
        })
        
        state["messages"].append(AIMessage(content=f"[PandasAgent] {len(insights)} insights générés"))
        
    except Exception as e:
        state["errors"].append(f"PandasAgent error: {str(e)}")
    
    return state


def chart_agent(state: AgentState) -> AgentState:
    """Agent Chart - Génération de visualisations"""
    state["current_agent"] = "ChartAgent"
    
    try:
        df = state.get("dataframe")
        if df is None:
            return state
        
        charts_info = []
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        cat_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
        
        # Histogrammes
        for col in numeric_cols[:3]:
            charts_info.append({
                "type": "histogram",
                "column": col,
                "title": f"Distribution de {col}"
            })
        
        # Bar charts
        for col in cat_cols[:2]:
            charts_info.append({
                "type": "bar",
                "column": col,
                "title": f"Répartition de {col}"
            })
        
        # Correlation heatmap
        if len(numeric_cols) >= 2:
            charts_info.append({
                "type": "heatmap",
                "columns": numeric_cols[:5],
                "title": "Matrice de corrélation"
            })
        
        state["charts"] = charts_info
        state["analysis_results"]["charts"] = charts_info
        
        # Conclusion
        state["conclusions"].append({
            "agent": "ChartAgent",
            "icon": "📊",
            "conclusion": f"{len(charts_info)} visualisations préparées: "
                         f"{len([c for c in charts_info if c['type'] == 'histogram'])} histogrammes, "
                         f"{len([c for c in charts_info if c['type'] == 'bar'])} bar charts."
        })
        
        state["messages"].append(AIMessage(content=f"[ChartAgent] {len(charts_info)} graphiques préparés"))
        
    except Exception as e:
        state["errors"].append(f"ChartAgent error: {str(e)}")
    
    return state


def interpreter_agent(state: AgentState) -> AgentState:
    """Agent Interpreter - Interprétation et recommandations"""
    state["current_agent"] = "InterpreterAgent"
    
    try:
        llm = create_llm()
        insights = state.get("insights", [])
        analysis = state.get("analysis_results", {})
        
        interpretations = []
        
        # Résumé exécutif
        pandas_results = analysis.get("pandas", {})
        interpretations.append(
            f"📋 **Résumé**: Dataset de {pandas_results.get('rows', 0)} lignes "
            f"avec {pandas_results.get('columns', 0)} colonnes analysé."
        )
        
        # Qualité des données
        missing_insights = [i for i in insights if "manquante" in i.lower()]
        if missing_insights:
            interpretations.append(f"⚠️ **Qualité**: Attention aux valeurs manquantes détectées.")
        else:
            interpretations.append("✅ **Qualité**: Données complètes, pas de valeurs manquantes.")
        
        # Anomalies
        anomaly_insights = [i for i in insights if "aberrante" in i.lower()]
        if anomaly_insights:
            interpretations.append(f"🔴 **Risques**: {len(anomaly_insights)} colonnes avec valeurs aberrantes.")
        
        # Corrélations
        corr_insights = [i for i in insights if "corrélation" in i.lower()]
        if corr_insights:
            interpretations.append(f"🔗 **Relations**: {len(corr_insights)} corrélations fortes identifiées.")
        
        # Utiliser LLM si disponible
        if llm and insights:
            try:
                prompt = f"""Analyse ces insights et donne 2-3 recommandations concises:
                
Insights: {insights[:10]}

Réponds en français, format bullet points."""
                
                response = llm.invoke(prompt)
                interpretations.append(f"🤖 **Recommandations IA**:\n{response.content}")
            except Exception as e:
                interpretations.append(f"⚠️ Analyse LLM non disponible: {str(e)[:50]}")
        
        state["analysis_results"]["interpretations"] = interpretations
        
        # Conclusion
        state["conclusions"].append({
            "agent": "InterpreterAgent",
            "icon": "🔍",
            "conclusion": f"Synthèse finale: {len(interpretations)} interprétations générées. "
                         f"Recommandations basées sur {len(insights)} observations."
        })
        
        state["messages"].append(AIMessage(content=f"[InterpreterAgent] Analyse terminée"))
        
    except Exception as e:
        state["errors"].append(f"InterpreterAgent error: {str(e)}")
    
    return state


def router(state: AgentState) -> str:
    """Route vers le prochain agent ou termine"""
    current = state.get("current_agent", "")
    
    if current == "":
        return "pandas"
    elif current == "PandasAgent":
        return "chart"
    elif current == "ChartAgent":
        return "interpreter"
    else:
        return END


# ============================================
# BUILD GRAPH
# ============================================

def build_graph():
    """Construit le graphe LangGraph"""
    if not LANGGRAPH_AVAILABLE:
        raise ImportError("LangGraph non disponible")
    
    # Créer le graphe
    workflow = StateGraph(AgentState)
    
    # Ajouter les nœuds
    workflow.add_node("pandas", pandas_agent)
    workflow.add_node("chart", chart_agent)
    workflow.add_node("interpreter", interpreter_agent)
    
    # Définir le point d'entrée
    workflow.set_entry_point("pandas")
    
    # Ajouter les transitions
    workflow.add_edge("pandas", "chart")
    workflow.add_edge("chart", "interpreter")
    workflow.add_edge("interpreter", END)
    
    # Compiler
    return workflow.compile()


# ============================================
# GRAPH INSTANCE (pour LangGraph Studio)
# ============================================

# Créer l'instance du graphe - OBLIGATOIRE pour LangGraph Studio
if LANGGRAPH_AVAILABLE:
    graph = build_graph()
    print("✅ LangGraph Studio graph créé")
else:
    # Fallback: créer un graph minimal si LangGraph est disponible mais pas les autres deps
    from langgraph.graph import StateGraph, END
    from langgraph.graph.message import add_messages
    
    workflow = StateGraph(AgentState)
    workflow.add_node("pandas", pandas_agent)
    workflow.add_node("chart", chart_agent)
    workflow.add_node("interpreter", interpreter_agent)
    workflow.set_entry_point("pandas")
    workflow.add_edge("pandas", "chart")
    workflow.add_edge("chart", "interpreter")
    workflow.add_edge("interpreter", END)
    graph = workflow.compile()
    print("✅ LangGraph Studio graph créé (mode minimal)")


# ============================================
# HELPER FUNCTIONS
# ============================================

def create_initial_state(file_path: str = None, df: pd.DataFrame = None) -> AgentState:
    """Crée l'état initial pour le workflow"""
    return AgentState(
        messages=[HumanMessage(content="Démarrage de l'analyse multi-agents")],
        file_path=file_path,
        dataframe=df,
        analysis_results={},
        charts=[],
        insights=[],
        conclusions=[],
        current_agent="",
        errors=[]
    )


async def run_analysis(df: pd.DataFrame) -> Dict[str, Any]:
    """Exécute l'analyse complète sur un DataFrame"""
    if graph is None:
        return {"error": "Graph non disponible"}
    
    initial_state = create_initial_state(df=df)
    
    try:
        final_state = await graph.ainvoke(initial_state)
        return {
            "success": True,
            "insights": final_state.get("insights", []),
            "charts": final_state.get("charts", []),
            "conclusions": final_state.get("conclusions", []),
            "analysis": final_state.get("analysis_results", {}),
            "errors": final_state.get("errors", [])
        }
    except Exception as e:
        return {"error": str(e)}


# ============================================
# TEST
# ============================================

if __name__ == "__main__":
    import asyncio
    
    # Test avec données fictives
    test_df = pd.DataFrame({
        "montant": [100, 200, 150, 300, 250, 1000],
        "quantite": [10, 20, 15, 30, 25, 5],
        "categorie": ["A", "B", "A", "C", "B", "A"]
    })
    
    print("🚀 Test LangGraph Studio workflow...")
    
    if graph:
        result = asyncio.run(run_analysis(test_df))
        print(f"\n📊 Résultat: {result}")
    else:
        print("❌ Graph non disponible")
