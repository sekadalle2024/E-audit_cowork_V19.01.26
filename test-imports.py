"""
Test des imports pour Agent Cowork
"""

print("Test des imports...")
print()

# Test 1: langchain_openai
print("[1/3] Test import langchain_openai...")
try:
    from langchain_openai import ChatOpenAI
    print("✅ ChatOpenAI importé avec succès")
except ImportError as e:
    print(f"❌ Erreur import ChatOpenAI: {e}")
except Exception as e:
    print(f"❌ Erreur: {e}")

print()

# Test 2: Initialisation ChatOpenAI
print("[2/3] Test initialisation ChatOpenAI...")
try:
    from langchain_openai import ChatOpenAI
    
    llm = ChatOpenAI(
        model="hf:deepseek-ai/DeepSeek-V3.1",
        api_key="syn_02f6c98cf1e6267ffadb3da50ee16534",
        base_url="https://api.synthetic.new/openai/v1",
        temperature=0.2
    )
    print("✅ ChatOpenAI initialisé avec succès")
    print(f"   Modèle: {llm.model_name}")
except Exception as e:
    print(f"❌ Erreur initialisation: {e}")
    import traceback
    print(traceback.format_exc())

print()

# Test 3: Test d'invocation
print("[3/3] Test d'invocation du LLM...")
try:
    from langchain_openai import ChatOpenAI
    
    llm = ChatOpenAI(
        model="hf:deepseek-ai/DeepSeek-V3.1",
        api_key="syn_02f6c98cf1e6267ffadb3da50ee16534",
        base_url="https://api.synthetic.new/openai/v1",
        temperature=0.2
    )
    
    response = llm.invoke("Calcule 2 + 2 et réponds en une phrase")
    print("✅ LLM invoqué avec succès")
    print(f"   Réponse: {response.content}")
except Exception as e:
    print(f"❌ Erreur invocation: {e}")
    import traceback
    print(traceback.format_exc())

print()
print("=" * 60)
print("FIN DES TESTS")
