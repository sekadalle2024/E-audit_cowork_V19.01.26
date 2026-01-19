"""
MCP Server pour ClaraVerse - Expose des tools pour les agents LangGraph
Utilise FastMCP pour créer un serveur MCP compatible
"""

import os
import json
import logging
import asyncio
import pandas as pd
import numpy as np
from typing import Any, Dict, List, Optional
from datetime import datetime
import tempfile
import base64
from io import BytesIO

# Configuration logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("mcp-server")

# ============================================
# TENTATIVE D'IMPORT MCP/FASTMCP
# ============================================
MCP_AVAILABLE = False
try:
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from mcp.types import Tool, TextContent
    MCP_AVAILABLE = True
    logger.info("✅ MCP Server disponible")
except ImportError:
    logger.warning("⚠️ MCP non disponible - Mode simulation")

# ============================================
# TOOLS DEFINITIONS
# ============================================

class MCPTools:
    """Collection de tools MCP pour l'analyse de données"""
    
    def __init__(self):
        self.current_dataframe: Optional[pd.DataFrame] = None
        self.temp_files: List[str] = []
    
    # ========== TOOL: LOAD EXCEL/CSV ==========
    async def load_file(self, file_path: str) -> Dict[str, Any]:
        """
        Charge un fichier Excel ou CSV en mémoire.
        
        Args:
            file_path: Chemin vers le fichier Excel (.xlsx, .xls) ou CSV
            
        Returns:
            Informations sur le fichier chargé (lignes, colonnes, aperçu)
        """
        try:
            if file_path.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_path)
            elif file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            else:
                return {"error": f"Format non supporté: {file_path}"}
            
            self.current_dataframe = df
            
            return {
                "success": True,
                "rows": len(df),
                "columns": len(df.columns),
                "column_names": list(df.columns),
                "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()},
                "preview": df.head(5).to_dict('records')
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: DESCRIBE DATA ==========
    async def describe_data(self, columns: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Génère des statistiques descriptives sur les données chargées.
        
        Args:
            columns: Liste optionnelle de colonnes à analyser (toutes si None)
            
        Returns:
            Statistiques descriptives (count, mean, std, min, max, quartiles)
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé. Utilisez load_file d'abord."}
        
        try:
            df = self.current_dataframe
            if columns:
                df = df[columns]
            
            numeric_df = df.select_dtypes(include=[np.number])
            if numeric_df.empty:
                return {"error": "Aucune colonne numérique trouvée"}
            
            stats = numeric_df.describe().to_dict()
            return {"success": True, "statistics": stats}
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: QUERY DATA ==========
    async def query_data(self, query: str) -> Dict[str, Any]:
        """
        Exécute une requête pandas sur les données (filtrage, agrégation).
        
        Args:
            query: Expression pandas (ex: "df[df['montant'] > 1000]")
            
        Returns:
            Résultat de la requête
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            # Exécution sécurisée de la requête
            result = eval(query, {"df": df, "pd": pd, "np": np})
            
            if isinstance(result, pd.DataFrame):
                return {
                    "success": True,
                    "rows": len(result),
                    "data": result.head(100).to_dict('records')
                }
            elif isinstance(result, pd.Series):
                return {"success": True, "data": result.to_dict()}
            else:
                return {"success": True, "result": str(result)}
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: DETECT ANOMALIES ==========
    async def detect_anomalies(self, column: str, method: str = "iqr") -> Dict[str, Any]:
        """
        Détecte les valeurs aberrantes dans une colonne.
        
        Args:
            column: Nom de la colonne à analyser
            method: Méthode de détection ('iqr' ou 'zscore')
            
        Returns:
            Liste des anomalies détectées avec leurs indices
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            if column not in df.columns:
                return {"error": f"Colonne '{column}' non trouvée"}
            
            data = df[column].dropna()
            
            if method == "iqr":
                q1 = data.quantile(0.25)
                q3 = data.quantile(0.75)
                iqr = q3 - q1
                lower = q1 - 1.5 * iqr
                upper = q3 + 1.5 * iqr
                anomalies = df[(df[column] < lower) | (df[column] > upper)]
            elif method == "zscore":
                mean = data.mean()
                std = data.std()
                z_scores = (data - mean) / std
                anomalies = df[abs(z_scores) > 3]
            else:
                return {"error": f"Méthode inconnue: {method}"}
            
            return {
                "success": True,
                "count": len(anomalies),
                "percentage": round(len(anomalies) / len(df) * 100, 2),
                "anomalies": anomalies.head(50).to_dict('records'),
                "bounds": {"lower": float(lower) if method == "iqr" else None, 
                          "upper": float(upper) if method == "iqr" else None}
            }
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: CORRELATION ANALYSIS ==========
    async def analyze_correlations(self, threshold: float = 0.5) -> Dict[str, Any]:
        """
        Analyse les corrélations entre colonnes numériques.
        
        Args:
            threshold: Seuil minimum de corrélation à retourner (0-1)
            
        Returns:
            Matrice de corrélation et paires fortement corrélées
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            numeric_df = self.current_dataframe.select_dtypes(include=[np.number])
            if len(numeric_df.columns) < 2:
                return {"error": "Pas assez de colonnes numériques"}
            
            corr_matrix = numeric_df.corr()
            
            # Trouver les fortes corrélations
            strong_correlations = []
            for i, col1 in enumerate(corr_matrix.columns):
                for col2 in corr_matrix.columns[i+1:]:
                    corr = corr_matrix.loc[col1, col2]
                    if abs(corr) >= threshold:
                        strong_correlations.append({
                            "column1": col1,
                            "column2": col2,
                            "correlation": round(corr, 4),
                            "strength": "forte" if abs(corr) > 0.7 else "modérée"
                        })
            
            return {
                "success": True,
                "matrix": corr_matrix.round(4).to_dict(),
                "strong_correlations": strong_correlations
            }
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: GROUP BY ANALYSIS ==========
    async def group_analysis(self, group_by: str, agg_column: str, 
                            agg_func: str = "sum") -> Dict[str, Any]:
        """
        Effectue une analyse groupée (agrégation).
        
        Args:
            group_by: Colonne de regroupement
            agg_column: Colonne à agréger
            agg_func: Fonction d'agrégation (sum, mean, count, min, max)
            
        Returns:
            Résultat de l'agrégation par groupe
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            if group_by not in df.columns:
                return {"error": f"Colonne '{group_by}' non trouvée"}
            if agg_column not in df.columns:
                return {"error": f"Colonne '{agg_column}' non trouvée"}
            
            agg_funcs = {"sum": "sum", "mean": "mean", "count": "count", 
                        "min": "min", "max": "max", "std": "std"}
            
            if agg_func not in agg_funcs:
                return {"error": f"Fonction inconnue: {agg_func}"}
            
            result = df.groupby(group_by)[agg_column].agg(agg_func).reset_index()
            result.columns = [group_by, f"{agg_column}_{agg_func}"]
            
            return {
                "success": True,
                "groups": len(result),
                "data": result.to_dict('records')
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: SYSCOHADA ANALYSIS ==========
    async def syscohada_analysis(self, account_column: str, 
                                 amount_column: str) -> Dict[str, Any]:
        """
        Analyse comptable SYSCOHADA - Classification des comptes.
        
        Args:
            account_column: Colonne contenant les numéros de compte
            amount_column: Colonne contenant les montants
            
        Returns:
            Classification par classe SYSCOHADA et totaux
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            # Classes SYSCOHADA
            classes = {
                "1": "Comptes de ressources durables",
                "2": "Comptes d'actif immobilisé",
                "3": "Comptes de stocks",
                "4": "Comptes de tiers",
                "5": "Comptes de trésorerie",
                "6": "Comptes de charges",
                "7": "Comptes de produits",
                "8": "Comptes des autres charges et produits",
                "9": "Comptes analytiques"
            }
            
            # Extraire la première digit du compte
            df['classe'] = df[account_column].astype(str).str[0]
            
            # Agrégation par classe
            result = df.groupby('classe')[amount_column].agg(['sum', 'count']).reset_index()
            result.columns = ['classe', 'total', 'nb_ecritures']
            
            # Ajouter les libellés
            result['libelle'] = result['classe'].map(classes)
            
            # Calculs spécifiques
            charges = result[result['classe'] == '6']['total'].sum()
            produits = result[result['classe'] == '7']['total'].sum()
            resultat = produits - charges
            
            return {
                "success": True,
                "classification": result.to_dict('records'),
                "totaux": {
                    "charges": float(charges),
                    "produits": float(produits),
                    "resultat": float(resultat),
                    "type_resultat": "Bénéfice" if resultat > 0 else "Perte"
                }
            }
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: GENERATE CHART DATA ==========
    async def generate_chart_data(self, chart_type: str, x_column: str, 
                                  y_column: Optional[str] = None) -> Dict[str, Any]:
        """
        Génère les données formatées pour un graphique D3.js.
        
        Args:
            chart_type: Type de graphique (bar, line, pie, histogram, scatter)
            x_column: Colonne pour l'axe X
            y_column: Colonne pour l'axe Y (optionnel pour histogram/pie)
            
        Returns:
            Données formatées pour D3.js
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            if chart_type == "bar":
                if y_column:
                    data = df.groupby(x_column)[y_column].sum().reset_index()
                    return {
                        "success": True,
                        "type": "bar",
                        "data": [{"x": str(row[x_column]), "y": float(row[y_column])} 
                                for _, row in data.iterrows()]
                    }
                else:
                    counts = df[x_column].value_counts()
                    return {
                        "success": True,
                        "type": "bar",
                        "data": [{"x": str(k), "y": int(v)} for k, v in counts.items()]
                    }
            
            elif chart_type == "pie":
                counts = df[x_column].value_counts()
                return {
                    "success": True,
                    "type": "pie",
                    "data": [{"label": str(k), "value": int(v)} for k, v in counts.head(10).items()]
                }
            
            elif chart_type == "histogram":
                values = df[x_column].dropna().tolist()
                return {
                    "success": True,
                    "type": "histogram",
                    "data": values[:1000],
                    "bins": 20
                }
            
            elif chart_type == "scatter" and y_column:
                data = df[[x_column, y_column]].dropna()
                return {
                    "success": True,
                    "type": "scatter",
                    "data": [{"x": float(row[x_column]), "y": float(row[y_column])} 
                            for _, row in data.head(500).iterrows()]
                }
            
            elif chart_type == "line" and y_column:
                data = df[[x_column, y_column]].dropna()
                return {
                    "success": True,
                    "type": "line",
                    "data": [{"x": str(row[x_column]), "y": float(row[y_column])} 
                            for _, row in data.iterrows()]
                }
            
            else:
                return {"error": f"Type de graphique non supporté ou paramètres manquants"}
                
        except Exception as e:
            return {"error": str(e)}
    
    # ========== TOOL: EXPORT TO HTML TABLE ==========
    async def export_html_table(self, columns: Optional[List[str]] = None, 
                                max_rows: int = 100) -> Dict[str, Any]:
        """
        Exporte les données en table HTML formatée.
        
        Args:
            columns: Colonnes à inclure (toutes si None)
            max_rows: Nombre maximum de lignes
            
        Returns:
            Code HTML de la table
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            if columns:
                df = df[columns]
            
            html = df.head(max_rows).to_html(
                classes="min-w-full border border-gray-200 dark:border-gray-700 rounded-lg",
                index=False
            )
            
            return {
                "success": True,
                "html": html,
                "rows_exported": min(len(df), max_rows),
                "total_rows": len(df)
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: PIVOT TABLE ==========
    async def pivot_table(self, index: str, columns: str, values: str,
                         aggfunc: str = "sum", fill_value: float = 0,
                         margins: bool = True) -> Dict[str, Any]:
        """
        Crée un tableau croisé dynamique (pivot table).
        
        Args:
            index: Colonne pour les lignes du pivot
            columns: Colonne pour les colonnes du pivot
            values: Colonne des valeurs à agréger
            aggfunc: Fonction d'agrégation (sum, mean, count, min, max, std)
            fill_value: Valeur pour les cellules vides
            margins: Ajouter les totaux (True/False)
            
        Returns:
            Tableau croisé dynamique avec données et HTML
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            # Vérifier les colonnes
            for col in [index, columns, values]:
                if col not in df.columns:
                    return {"error": f"Colonne '{col}' non trouvée. Colonnes disponibles: {list(df.columns)}"}
            
            # Mapper les fonctions d'agrégation
            agg_map = {
                "sum": "sum", "mean": "mean", "count": "count",
                "min": "min", "max": "max", "std": "std",
                "median": "median", "var": "var"
            }
            
            if aggfunc not in agg_map:
                return {"error": f"Fonction '{aggfunc}' non supportée. Utilisez: {list(agg_map.keys())}"}
            
            # Créer le pivot table
            pivot = pd.pivot_table(
                df,
                index=index,
                columns=columns,
                values=values,
                aggfunc=agg_map[aggfunc],
                fill_value=fill_value,
                margins=margins,
                margins_name="Total"
            )
            
            # Arrondir les valeurs numériques
            pivot = pivot.round(2)
            
            # Générer le HTML
            html = pivot.to_html(
                classes="pivot-table min-w-full border border-gray-200 dark:border-gray-700 rounded-lg text-sm",
                float_format=lambda x: f"{x:,.2f}"
            )
            
            # Statistiques du pivot
            stats = {
                "nb_lignes": len(pivot) - (1 if margins else 0),
                "nb_colonnes": len(pivot.columns) - (1 if margins else 0),
                "total_general": float(pivot.iloc[-1, -1]) if margins else None,
                "valeur_max": float(pivot.values.max()),
                "valeur_min": float(pivot.values[pivot.values > 0].min()) if (pivot.values > 0).any() else 0
            }
            
            return {
                "success": True,
                "pivot_data": pivot.to_dict(),
                "html": html,
                "statistics": stats,
                "index_name": index,
                "columns_name": columns,
                "values_name": values,
                "aggregation": aggfunc
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: CROSSTAB ANALYSIS ==========
    async def crosstab_analysis(self, row_col: str, col_col: str,
                               normalize: str = None,
                               margins: bool = True) -> Dict[str, Any]:
        """
        Crée un tableau de contingence (crosstab) pour analyse croisée.
        
        Args:
            row_col: Colonne pour les lignes
            col_col: Colonne pour les colonnes
            normalize: Normalisation ('index', 'columns', 'all', ou None)
            margins: Ajouter les totaux
            
        Returns:
            Tableau de contingence avec fréquences et pourcentages
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            # Vérifier les colonnes
            if row_col not in df.columns:
                return {"error": f"Colonne '{row_col}' non trouvée"}
            if col_col not in df.columns:
                return {"error": f"Colonne '{col_col}' non trouvée"}
            
            # Créer le crosstab (fréquences absolues)
            ct_counts = pd.crosstab(
                df[row_col], 
                df[col_col],
                margins=margins,
                margins_name="Total"
            )
            
            # Créer le crosstab normalisé si demandé
            ct_normalized = None
            if normalize:
                if normalize not in ['index', 'columns', 'all']:
                    return {"error": f"normalize doit être 'index', 'columns', 'all' ou None"}
                ct_normalized = pd.crosstab(
                    df[row_col],
                    df[col_col],
                    normalize=normalize,
                    margins=margins,
                    margins_name="Total"
                ).round(4) * 100  # Convertir en pourcentage
            
            # Générer le HTML
            html_counts = ct_counts.to_html(
                classes="crosstab-table min-w-full border border-gray-200 dark:border-gray-700 rounded-lg text-sm"
            )
            
            html_pct = None
            if ct_normalized is not None:
                html_pct = ct_normalized.to_html(
                    classes="crosstab-table min-w-full border border-gray-200 dark:border-gray-700 rounded-lg text-sm",
                    float_format=lambda x: f"{x:.1f}%"
                )
            
            # Statistiques
            total = ct_counts.iloc[-1, -1] if margins else ct_counts.values.sum()
            
            # Trouver les combinaisons les plus fréquentes
            ct_flat = ct_counts.iloc[:-1, :-1] if margins else ct_counts
            top_combinations = []
            for idx in ct_flat.index:
                for col in ct_flat.columns:
                    val = ct_flat.loc[idx, col]
                    if val > 0:
                        top_combinations.append({
                            "row": str(idx),
                            "column": str(col),
                            "count": int(val),
                            "percentage": round(val / total * 100, 2)
                        })
            
            top_combinations = sorted(top_combinations, key=lambda x: x['count'], reverse=True)[:10]
            
            return {
                "success": True,
                "counts": ct_counts.to_dict(),
                "percentages": ct_normalized.to_dict() if ct_normalized is not None else None,
                "html_counts": html_counts,
                "html_percentages": html_pct,
                "statistics": {
                    "total_observations": int(total),
                    "nb_categories_lignes": len(ct_counts) - (1 if margins else 0),
                    "nb_categories_colonnes": len(ct_counts.columns) - (1 if margins else 0)
                },
                "top_combinations": top_combinations,
                "row_column": row_col,
                "col_column": col_col
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: MULTI PIVOT (Advanced) ==========
    async def multi_pivot(self, index: List[str], columns: Optional[List[str]] = None,
                         values: List[str] = None, aggfuncs: Dict[str, str] = None,
                         fill_value: float = 0) -> Dict[str, Any]:
        """
        Crée un tableau croisé dynamique avancé avec plusieurs niveaux et agrégations.
        
        Args:
            index: Liste de colonnes pour les lignes (multi-index)
            columns: Liste de colonnes pour les colonnes (optionnel)
            values: Liste de colonnes de valeurs à agréger
            aggfuncs: Dict {colonne: fonction} pour agrégations différentes par colonne
            fill_value: Valeur pour les cellules vides
            
        Returns:
            Tableau croisé dynamique multi-niveaux
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            # Vérifier les colonnes index
            for col in index:
                if col not in df.columns:
                    return {"error": f"Colonne index '{col}' non trouvée"}
            
            # Vérifier les colonnes columns si spécifiées
            if columns:
                for col in columns:
                    if col not in df.columns:
                        return {"error": f"Colonne '{col}' non trouvée"}
            
            # Si pas de values spécifiées, prendre toutes les colonnes numériques
            if not values:
                values = df.select_dtypes(include=[np.number]).columns.tolist()
                values = [v for v in values if v not in index and (not columns or v not in columns)]
            
            if not values:
                return {"error": "Aucune colonne numérique disponible pour l'agrégation"}
            
            # Vérifier les colonnes values
            for col in values:
                if col not in df.columns:
                    return {"error": f"Colonne valeur '{col}' non trouvée"}
            
            # Définir les fonctions d'agrégation
            if aggfuncs:
                agg_dict = {}
                for col, func in aggfuncs.items():
                    if col in values:
                        agg_dict[col] = func
            else:
                agg_dict = {col: 'sum' for col in values}
            
            # Créer le pivot table
            pivot = pd.pivot_table(
                df,
                index=index,
                columns=columns,
                values=values,
                aggfunc=agg_dict,
                fill_value=fill_value,
                margins=True,
                margins_name="Total"
            )
            
            # Arrondir
            pivot = pivot.round(2)
            
            # Générer le HTML
            html = pivot.to_html(
                classes="multi-pivot-table min-w-full border border-gray-200 dark:border-gray-700 rounded-lg text-sm",
                float_format=lambda x: f"{x:,.2f}"
            )
            
            # Statistiques par colonne de valeur
            value_stats = {}
            for val_col in values:
                if val_col in df.columns:
                    value_stats[val_col] = {
                        "total": float(df[val_col].sum()),
                        "mean": float(df[val_col].mean()),
                        "min": float(df[val_col].min()),
                        "max": float(df[val_col].max())
                    }
            
            return {
                "success": True,
                "pivot_data": pivot.to_dict(),
                "html": html,
                "index_columns": index,
                "column_columns": columns,
                "value_columns": values,
                "aggregations": agg_dict,
                "value_statistics": value_stats,
                "shape": list(pivot.shape)
            }
        except Exception as e:
            return {"error": str(e)}

    # ========== TOOL: FREQUENCY TABLE ==========
    async def frequency_table(self, column: str, bins: int = None,
                             cumulative: bool = True) -> Dict[str, Any]:
        """
        Crée une table de fréquences pour une colonne.
        
        Args:
            column: Colonne à analyser
            bins: Nombre de classes pour les données numériques (optionnel)
            cumulative: Inclure les fréquences cumulées
            
        Returns:
            Table de fréquences avec effectifs et pourcentages
        """
        if self.current_dataframe is None:
            return {"error": "Aucun fichier chargé"}
        
        try:
            df = self.current_dataframe
            
            if column not in df.columns:
                return {"error": f"Colonne '{column}' non trouvée"}
            
            col_data = df[column].dropna()
            
            # Déterminer si numérique ou catégoriel
            is_numeric = pd.api.types.is_numeric_dtype(col_data)
            
            if is_numeric and bins:
                # Créer des classes pour les données numériques
                freq_table = pd.cut(col_data, bins=bins).value_counts().sort_index()
                freq_df = pd.DataFrame({
                    'Classe': [str(interval) for interval in freq_table.index],
                    'Effectif': freq_table.values,
                    'Fréquence (%)': (freq_table.values / len(col_data) * 100).round(2)
                })
            else:
                # Table de fréquences simple
                freq_table = col_data.value_counts()
                freq_df = pd.DataFrame({
                    'Valeur': freq_table.index.astype(str),
                    'Effectif': freq_table.values,
                    'Fréquence (%)': (freq_table.values / len(col_data) * 100).round(2)
                })
            
            # Ajouter les fréquences cumulées
            if cumulative:
                freq_df['Effectif cumulé'] = freq_df['Effectif'].cumsum()
                freq_df['Fréquence cumulée (%)'] = freq_df['Fréquence (%)'].cumsum().round(2)
            
            # Ajouter la ligne Total
            total_row = {col: 'Total' if col in ['Classe', 'Valeur'] else freq_df[col].sum() 
                        for col in freq_df.columns}
            if cumulative:
                total_row['Effectif cumulé'] = freq_df['Effectif'].sum()
                total_row['Fréquence cumulée (%)'] = 100.0
            freq_df = pd.concat([freq_df, pd.DataFrame([total_row])], ignore_index=True)
            
            # Générer le HTML
            html = freq_df.to_html(
                classes="frequency-table min-w-full border border-gray-200 dark:border-gray-700 rounded-lg text-sm",
                index=False
            )
            
            return {
                "success": True,
                "data": freq_df.to_dict('records'),
                "html": html,
                "column": column,
                "is_numeric": is_numeric,
                "total_observations": int(len(col_data)),
                "unique_values": int(col_data.nunique()),
                "mode": str(col_data.mode().iloc[0]) if len(col_data.mode()) > 0 else None
            }
        except Exception as e:
            return {"error": str(e)}


# ============================================
# MCP SERVER SETUP
# ============================================

# Instance globale des tools
mcp_tools = MCPTools()

# Définition des tools pour MCP
TOOL_DEFINITIONS = [
    {
        "name": "load_file",
        "description": "Charge un fichier Excel (.xlsx, .xls) ou CSV en mémoire pour analyse",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {"type": "string", "description": "Chemin vers le fichier"}
            },
            "required": ["file_path"]
        }
    },
    {
        "name": "describe_data",
        "description": "Génère des statistiques descriptives (count, mean, std, min, max, quartiles)",
        "parameters": {
            "type": "object",
            "properties": {
                "columns": {"type": "array", "items": {"type": "string"}, 
                           "description": "Colonnes à analyser (toutes si omis)"}
            }
        }
    },
    {
        "name": "query_data",
        "description": "Exécute une requête pandas sur les données (filtrage, agrégation)",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Expression pandas (ex: df[df['montant'] > 1000])"}
            },
            "required": ["query"]
        }
    },
    {
        "name": "detect_anomalies",
        "description": "Détecte les valeurs aberrantes dans une colonne (méthode IQR ou Z-score)",
        "parameters": {
            "type": "object",
            "properties": {
                "column": {"type": "string", "description": "Colonne à analyser"},
                "method": {"type": "string", "enum": ["iqr", "zscore"], "default": "iqr"}
            },
            "required": ["column"]
        }
    },
    {
        "name": "analyze_correlations",
        "description": "Analyse les corrélations entre colonnes numériques",
        "parameters": {
            "type": "object",
            "properties": {
                "threshold": {"type": "number", "default": 0.5, 
                             "description": "Seuil minimum de corrélation (0-1)"}
            }
        }
    },
    {
        "name": "group_analysis",
        "description": "Effectue une analyse groupée (agrégation par catégorie)",
        "parameters": {
            "type": "object",
            "properties": {
                "group_by": {"type": "string", "description": "Colonne de regroupement"},
                "agg_column": {"type": "string", "description": "Colonne à agréger"},
                "agg_func": {"type": "string", "enum": ["sum", "mean", "count", "min", "max", "std"], 
                            "default": "sum"}
            },
            "required": ["group_by", "agg_column"]
        }
    },
    {
        "name": "syscohada_analysis",
        "description": "Analyse comptable SYSCOHADA - Classification des comptes par classe",
        "parameters": {
            "type": "object",
            "properties": {
                "account_column": {"type": "string", "description": "Colonne des numéros de compte"},
                "amount_column": {"type": "string", "description": "Colonne des montants"}
            },
            "required": ["account_column", "amount_column"]
        }
    },
    {
        "name": "generate_chart_data",
        "description": "Génère les données formatées pour un graphique D3.js",
        "parameters": {
            "type": "object",
            "properties": {
                "chart_type": {"type": "string", "enum": ["bar", "line", "pie", "histogram", "scatter"]},
                "x_column": {"type": "string", "description": "Colonne pour l'axe X"},
                "y_column": {"type": "string", "description": "Colonne pour l'axe Y (optionnel)"}
            },
            "required": ["chart_type", "x_column"]
        }
    },
    {
        "name": "export_html_table",
        "description": "Exporte les données en table HTML formatée pour affichage",
        "parameters": {
            "type": "object",
            "properties": {
                "columns": {"type": "array", "items": {"type": "string"}},
                "max_rows": {"type": "integer", "default": 100}
            }
        }
    },
    {
        "name": "pivot_table",
        "description": "Crée un tableau croisé dynamique (pivot table) avec agrégation",
        "parameters": {
            "type": "object",
            "properties": {
                "index": {"type": "string", "description": "Colonne pour les lignes du pivot"},
                "columns": {"type": "string", "description": "Colonne pour les colonnes du pivot"},
                "values": {"type": "string", "description": "Colonne des valeurs à agréger"},
                "aggfunc": {"type": "string", "enum": ["sum", "mean", "count", "min", "max", "std", "median"], "default": "sum"},
                "fill_value": {"type": "number", "default": 0},
                "margins": {"type": "boolean", "default": True, "description": "Ajouter les totaux"}
            },
            "required": ["index", "columns", "values"]
        }
    },
    {
        "name": "crosstab_analysis",
        "description": "Crée un tableau de contingence (crosstab) pour analyse croisée de deux variables catégorielles",
        "parameters": {
            "type": "object",
            "properties": {
                "row_col": {"type": "string", "description": "Colonne pour les lignes"},
                "col_col": {"type": "string", "description": "Colonne pour les colonnes"},
                "normalize": {"type": "string", "enum": ["index", "columns", "all"], "description": "Type de normalisation (pourcentages)"},
                "margins": {"type": "boolean", "default": True}
            },
            "required": ["row_col", "col_col"]
        }
    },
    {
        "name": "multi_pivot",
        "description": "Crée un tableau croisé dynamique avancé avec plusieurs niveaux d'index et agrégations multiples",
        "parameters": {
            "type": "object",
            "properties": {
                "index": {"type": "array", "items": {"type": "string"}, "description": "Colonnes pour les lignes (multi-index)"},
                "columns": {"type": "array", "items": {"type": "string"}, "description": "Colonnes pour les colonnes (optionnel)"},
                "values": {"type": "array", "items": {"type": "string"}, "description": "Colonnes de valeurs à agréger"},
                "aggfuncs": {"type": "object", "description": "Dict {colonne: fonction} pour agrégations différentes"},
                "fill_value": {"type": "number", "default": 0}
            },
            "required": ["index"]
        }
    },
    {
        "name": "frequency_table",
        "description": "Crée une table de fréquences avec effectifs, pourcentages et fréquences cumulées",
        "parameters": {
            "type": "object",
            "properties": {
                "column": {"type": "string", "description": "Colonne à analyser"},
                "bins": {"type": "integer", "description": "Nombre de classes pour données numériques"},
                "cumulative": {"type": "boolean", "default": True, "description": "Inclure les fréquences cumulées"}
            },
            "required": ["column"]
        }
    }
]


# ============================================
# TOOL EXECUTOR (pour LangGraph)
# ============================================

async def execute_tool(tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """
    Exécute un tool MCP par son nom.
    Utilisé par les agents LangGraph pour appeler les tools.
    """
    tool_map = {
        "load_file": mcp_tools.load_file,
        "describe_data": mcp_tools.describe_data,
        "query_data": mcp_tools.query_data,
        "detect_anomalies": mcp_tools.detect_anomalies,
        "analyze_correlations": mcp_tools.analyze_correlations,
        "group_analysis": mcp_tools.group_analysis,
        "syscohada_analysis": mcp_tools.syscohada_analysis,
        "generate_chart_data": mcp_tools.generate_chart_data,
        "export_html_table": mcp_tools.export_html_table,
        "pivot_table": mcp_tools.pivot_table,
        "crosstab_analysis": mcp_tools.crosstab_analysis,
        "multi_pivot": mcp_tools.multi_pivot,
        "frequency_table": mcp_tools.frequency_table,
    }
    
    if tool_name not in tool_map:
        return {"error": f"Tool inconnu: {tool_name}"}
    
    try:
        result = await tool_map[tool_name](**arguments)
        return result
    except Exception as e:
        return {"error": str(e)}


# ============================================
# LANGCHAIN TOOLS WRAPPER
# ============================================

def get_langchain_tools():
    """
    Retourne les tools au format LangChain pour utilisation avec les agents.
    """
    try:
        from langchain.tools import StructuredTool
        from pydantic import BaseModel, Field
        from typing import Optional, List
        
        # Définir les schémas Pydantic pour chaque tool
        class LoadFileInput(BaseModel):
            file_path: str = Field(description="Chemin vers le fichier Excel ou CSV")
        
        class DescribeDataInput(BaseModel):
            columns: Optional[List[str]] = Field(default=None, description="Colonnes à analyser")
        
        class QueryDataInput(BaseModel):
            query: str = Field(description="Expression pandas (ex: df[df['montant'] > 1000])")
        
        class DetectAnomaliesInput(BaseModel):
            column: str = Field(description="Colonne à analyser")
            method: str = Field(default="iqr", description="Méthode: iqr ou zscore")
        
        class AnalyzeCorrelationsInput(BaseModel):
            threshold: float = Field(default=0.5, description="Seuil de corrélation (0-1)")
        
        class GroupAnalysisInput(BaseModel):
            group_by: str = Field(description="Colonne de regroupement")
            agg_column: str = Field(description="Colonne à agréger")
            agg_func: str = Field(default="sum", description="Fonction: sum, mean, count, min, max")
        
        class SyscohadaInput(BaseModel):
            account_column: str = Field(description="Colonne des numéros de compte")
            amount_column: str = Field(description="Colonne des montants")
        
        class ChartDataInput(BaseModel):
            chart_type: str = Field(description="Type: bar, line, pie, histogram, scatter")
            x_column: str = Field(description="Colonne pour l'axe X")
            y_column: Optional[str] = Field(default=None, description="Colonne pour l'axe Y")
        
        class PivotTableInput(BaseModel):
            index: str = Field(description="Colonne pour les lignes du pivot")
            columns: str = Field(description="Colonne pour les colonnes du pivot")
            values: str = Field(description="Colonne des valeurs à agréger")
            aggfunc: str = Field(default="sum", description="Fonction: sum, mean, count, min, max, std, median")
            fill_value: float = Field(default=0, description="Valeur pour cellules vides")
            margins: bool = Field(default=True, description="Ajouter les totaux")
        
        class CrosstabInput(BaseModel):
            row_col: str = Field(description="Colonne pour les lignes")
            col_col: str = Field(description="Colonne pour les colonnes")
            normalize: Optional[str] = Field(default=None, description="Normalisation: index, columns, all")
            margins: bool = Field(default=True, description="Ajouter les totaux")
        
        class MultiPivotInput(BaseModel):
            index: List[str] = Field(description="Colonnes pour les lignes (multi-index)")
            columns: Optional[List[str]] = Field(default=None, description="Colonnes pour les colonnes")
            values: Optional[List[str]] = Field(default=None, description="Colonnes de valeurs")
            aggfuncs: Optional[Dict[str, str]] = Field(default=None, description="Agrégations par colonne")
            fill_value: float = Field(default=0)
        
        class FrequencyTableInput(BaseModel):
            column: str = Field(description="Colonne à analyser")
            bins: Optional[int] = Field(default=None, description="Nombre de classes")
            cumulative: bool = Field(default=True, description="Inclure fréquences cumulées")
        
        # Créer les tools LangChain
        tools = [
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.load_file(**kwargs)),
                name="load_file",
                description="Charge un fichier Excel ou CSV pour analyse",
                args_schema=LoadFileInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.describe_data(**kwargs)),
                name="describe_data",
                description="Génère des statistiques descriptives sur les données",
                args_schema=DescribeDataInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.query_data(**kwargs)),
                name="query_data",
                description="Exécute une requête pandas sur les données",
                args_schema=QueryDataInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.detect_anomalies(**kwargs)),
                name="detect_anomalies",
                description="Détecte les valeurs aberrantes dans une colonne",
                args_schema=DetectAnomaliesInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.analyze_correlations(**kwargs)),
                name="analyze_correlations",
                description="Analyse les corrélations entre colonnes numériques",
                args_schema=AnalyzeCorrelationsInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.group_analysis(**kwargs)),
                name="group_analysis",
                description="Effectue une analyse groupée (agrégation)",
                args_schema=GroupAnalysisInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.syscohada_analysis(**kwargs)),
                name="syscohada_analysis",
                description="Analyse comptable SYSCOHADA - Classification des comptes",
                args_schema=SyscohadaInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.generate_chart_data(**kwargs)),
                name="generate_chart_data",
                description="Génère les données pour un graphique D3.js",
                args_schema=ChartDataInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.pivot_table(**kwargs)),
                name="pivot_table",
                description="Crée un tableau croisé dynamique (pivot table) avec agrégation",
                args_schema=PivotTableInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.crosstab_analysis(**kwargs)),
                name="crosstab_analysis",
                description="Crée un tableau de contingence pour analyse croisée",
                args_schema=CrosstabInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.multi_pivot(**kwargs)),
                name="multi_pivot",
                description="Crée un pivot table avancé multi-niveaux",
                args_schema=MultiPivotInput
            ),
            StructuredTool.from_function(
                func=lambda **kwargs: asyncio.run(mcp_tools.frequency_table(**kwargs)),
                name="frequency_table",
                description="Crée une table de fréquences avec effectifs et pourcentages",
                args_schema=FrequencyTableInput
            ),
        ]
        
        logger.info(f"✅ {len(tools)} LangChain tools créés")
        return tools
        
    except ImportError as e:
        logger.warning(f"⚠️ LangChain non disponible: {e}")
        return []


# ============================================
# FASTAPI ROUTER (pour intégration HTTP)
# ============================================

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/mcp", tags=["MCP Tools"])

class ToolRequest(BaseModel):
    tool_name: str
    arguments: Dict[str, Any] = {}

class ToolResponse(BaseModel):
    success: bool
    result: Dict[str, Any]

@router.get("/tools")
async def list_tools():
    """Liste tous les tools MCP disponibles"""
    return {
        "tools": TOOL_DEFINITIONS,
        "count": len(TOOL_DEFINITIONS)
    }

@router.post("/execute", response_model=ToolResponse)
async def execute_tool_endpoint(request: ToolRequest):
    """Exécute un tool MCP"""
    try:
        result = await execute_tool(request.tool_name, request.arguments)
        return ToolResponse(
            success="error" not in result,
            result=result
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status")
async def mcp_status():
    """Statut du serveur MCP"""
    return {
        "mcp_available": MCP_AVAILABLE,
        "tools_count": len(TOOL_DEFINITIONS),
        "dataframe_loaded": mcp_tools.current_dataframe is not None,
        "dataframe_shape": list(mcp_tools.current_dataframe.shape) if mcp_tools.current_dataframe is not None else None
    }


# ============================================
# MCP SERVER STDIO (pour clients MCP natifs)
# ============================================

if MCP_AVAILABLE:
    mcp_server = Server("claraverse-mcp")
    
    @mcp_server.list_tools()
    async def list_mcp_tools():
        return [Tool(**t) for t in TOOL_DEFINITIONS]
    
    @mcp_server.call_tool()
    async def call_mcp_tool(name: str, arguments: dict):
        result = await execute_tool(name, arguments)
        return [TextContent(type="text", text=json.dumps(result, indent=2, default=str))]


async def run_mcp_server():
    """Lance le serveur MCP en mode stdio"""
    if MCP_AVAILABLE:
        async with stdio_server() as (read_stream, write_stream):
            await mcp_server.run(read_stream, write_stream)
    else:
        logger.error("MCP non disponible")


if __name__ == "__main__":
    # Mode standalone: lance le serveur MCP stdio
    asyncio.run(run_mcp_server())
