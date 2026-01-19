"""
Script de test pour l'Agent Cowork
Test direct de l'API backend avec logs détaillés
"""

import requests
import json

# Configuration
BACKEND_URL = "http://localhost:5000"

def test_agent_cowork():
    """Test de l'agent Cowork avec une requête simple"""
    
    print("=" * 60)
    print("TEST AGENT COWORK")
    print("=" * 60)
    print()
    
    # Test 1: Statut de l'agent
    print("[1/3] Test du statut de l'agent...")
    try:
        response = requests.get(f"{BACKEND_URL}/agent-cowork/status", timeout=5)
        print(f"✅ Statut: {response.status_code}")
        print(f"Réponse: {json.dumps(response.json(), indent=2)}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return
    
    print()
    print("-" * 60)
    print()
    
    # Test 2: Exécution Python directe
    print("[2/3] Test d'exécution Python directe...")
    try:
        code = "print('Hello from Python REPL'); result = 2 + 2; print(f'2 + 2 = {result}')"
        response = requests.post(
            f"{BACKEND_URL}/agent-cowork/execute-python",
            json={"code": code},
            timeout=10
        )
        print(f"✅ Statut: {response.status_code}")
        result = response.json()
        print(f"Success: {result.get('success')}")
        print(f"Output:\n{result.get('output')}")
        if result.get('error'):
            print(f"Error: {result.get('error')}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    print()
    print("-" * 60)
    print()
    
    # Test 3: Requête complète avec LLM
    print("[3/3] Test de requête complète avec LLM...")
    try:
        request_data = {
            "request": "Calcule 6 * 56 et montre le résultat",
            "context": None
        }
        print(f"Requête: {request_data['request']}")
        print("Envoi de la requête...")
        
        response = requests.post(
            f"{BACKEND_URL}/agent-cowork/process",
            json=request_data,
            timeout=60
        )
        print(f"✅ Statut: {response.status_code}")
        result = response.json()
        
        print(f"\nSuccess: {result.get('success')}")
        print(f"\nMessages:")
        for msg in result.get('messages', []):
            print(f"  - {msg}")
        
        if result.get('python_code'):
            print(f"\nCode Python généré:")
            print(result.get('python_code'))
        
        if result.get('python_output'):
            print(f"\nSortie Python:")
            print(result.get('python_output'))
        
        if result.get('final_response'):
            print(f"\nRéponse finale:")
            print(result.get('final_response'))
        
        if result.get('errors'):
            print(f"\nErreurs:")
            for err in result.get('errors'):
                print(f"  - {err}")
    
    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        print(traceback.format_exc())
    
    print()
    print("=" * 60)
    print("FIN DES TESTS")
    print("=" * 60)

if __name__ == "__main__":
    test_agent_cowork()
