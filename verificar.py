#!/usr/bin/env python3
"""
Verificador de sistema - Nexus Auto Clicker
==========================================

Este script verifica se todas as dependências e arquivos estão corretos.
"""

import sys
import os

def verificar_sistema():
    print("🔍 Verificando sistema...")
    print(f"Python: {sys.version}")
    print()
    
    # Verificar estrutura de pastas
    pastas = ['src', 'utils', 'scripts', 'templates', 'logs']
    print("📁 Verificando pastas...")
    for pasta in pastas:
        if os.path.exists(pasta):
            print(f"✅ {pasta}/")
        else:
            print(f"❌ {pasta}/ - FALTANDO!")
    print()
    
    # Verificar arquivos principais
    arquivos = [
        'src/nexus_autoclicker.py',
        'src/gui.py', 
        'utils/template_creator.py',
        'utils/criar_exemplo.py',
        'requirements.txt'
    ]
    print("📄 Verificando arquivos...")
    for arquivo in arquivos:
        if os.path.exists(arquivo):
            print(f"✅ {arquivo}")
        else:
            print(f"❌ {arquivo} - FALTANDO!")
    print()
    
    # Verificar dependências
    print("📦 Verificando dependências...")
    dependencias = ['cv2', 'numpy', 'pyautogui', 'tkinter', 'keyboard']
    for dep in dependencias:
        try:
            __import__(dep)
            print(f"✅ {dep}")
        except ImportError:
            print(f"❌ {dep} - NÃO INSTALADO!")
    print()
    
    # Verificar imports do projeto
    print("🔧 Verificando imports do projeto...")
    try:
        sys.path.append('src')
        from nexus_autoclicker import NexusAutoClicker
        print("✅ nexus_autoclicker")
        
        from gui import AutoClickerGUI
        print("✅ gui")
        
        sys.path.append('utils')
        from template_creator import TemplateCreator
        print("✅ template_creator")
        
        print("\n🎉 SISTEMA OK! Tudo funcionando!")
        
    except Exception as e:
        print(f"❌ Erro nos imports: {e}")
        print("\n💡 Execute: scripts/instalar.bat")

if __name__ == "__main__":
    verificar_sistema()
    input("\nPressione ENTER para continuar...")
