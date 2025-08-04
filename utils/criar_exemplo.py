"""
TESTE RÁPIDO - Upload de Imagem
===============================

Execute este arquivo para testar se o sistema aceita imagens.
"""

import cv2
import numpy as np
import os

# Criar uma imagem de exemplo do botão "Slow Download"
def criar_botao_exemplo():
    # Criar uma imagem simples que simula um botão
    img = np.ones((50, 200, 3), dtype=np.uint8) * 100  # Fundo cinza
    
    # Adicionar um retângulo que simula o botão
    cv2.rectangle(img, (10, 10), (190, 40), (70, 130, 180), -1)  # Botão laranja
    cv2.rectangle(img, (10, 10), (190, 40), (0, 0, 0), 2)  # Borda preta
    
    # Adicionar texto (simula "SLOW DOWNLOAD")
    cv2.putText(img, "SLOW DOWNLOAD", (25, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
    
    # Salvar a imagem
    templates_dir = "templates"
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
    
    exemplo_path = os.path.join(templates_dir, "exemplo_botao.png")
    cv2.imwrite(exemplo_path, img)
    
    print(f"✅ Imagem de exemplo criada: {exemplo_path}")
    print("📝 Use este arquivo para testar o macro!")
    return exemplo_path

if __name__ == "__main__":
    print("🎯 Criando imagem de exemplo do botão...")
    caminho = criar_botao_exemplo()
    print(f"\n💡 Agora execute: python gui.py")
    print(f"📂 E selecione o arquivo: {caminho}")
    input("\nPressione ENTER para continuar...")
