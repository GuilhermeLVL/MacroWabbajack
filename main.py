#!/usr/bin/env python3
"""
Nexus Auto Clicker - Script principal
=====================================

Execute este arquivo para iniciar a interface gráfica do Nexus Auto Clicker.
"""

import sys
import os
import subprocess

if __name__ == "__main__":
    try:
        print("🎯 Iniciando Nexus Auto Clicker...")
        print("📋 Para funcionar corretamente, você precisa:")
        print("   1. Ter uma imagem do botão 'Slow Download'")
        print("   2. Configurar as opções na interface")
        print("   3. Iniciar o macro quando estiver pronto")
        print()
        
        # Executa o GUI diretamente
        gui_path = os.path.join("src", "gui.py")
        if os.path.exists(gui_path):
            subprocess.run([sys.executable, gui_path])
        else:
            print("❌ Arquivo GUI não encontrado!")
            print(f"📁 Procurando: {gui_path}")
        
    except ImportError as e:
        print("❌ Erro: Dependências não encontradas!")
        print("💡 Execute: scripts/instalar.bat")
        print(f"📝 Detalhes: {e}")
        input("\nPressione ENTER para continuar...")
    except FileNotFoundError as e:
        print("❌ Erro: Arquivo não encontrado!")
        print("💡 Verifique se todos os arquivos estão na pasta correta")
        print(f"📝 Detalhes: {e}")
        input("\nPressione ENTER para continuar...")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        input("\nPressione ENTER para continuar...")
