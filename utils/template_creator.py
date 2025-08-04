import cv2
import pyautogui
import numpy as np
import os
import time
from typing import Tuple, Optional


class TemplateCreator:
    """Utilitário para criar templates do botão 'Slow Download'."""
    
    def __init__(self):
        self.templates_dir = "templates"
        if not os.path.exists(self.templates_dir):
            os.makedirs(self.templates_dir)
    
    def capture_template_interactive(self) -> str:
        """
        Captura um template do botão de forma interativa.
        
        Returns:
            Caminho do arquivo de template salvo
        """
        print("=== Captura de Template Interativa ===")
        print("1. Posicione o botão 'Slow Download' na tela")
        print("2. Pressione ENTER quando estiver pronto")
        print("3. Selecione a área do botão com o mouse")
        print("4. Pressione ESC para cancelar\n")
        
        input("Pressione ENTER quando o botão estiver visível na tela...")
        
        # Captura a tela
        screenshot = pyautogui.screenshot()
        screenshot_np = np.array(screenshot)
        screenshot_cv = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
        
        # Permite ao usuário selecionar a região
        print("Selecione a área do botão com o mouse (arraste para selecionar)")
        print("Pressione ENTER para confirmar ou ESC para cancelar")
        
        # Cria uma janela para seleção
        window_name = "Selecione o botão - Pressione ENTER para confirmar"
        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(window_name, 1200, 800)
        
        # Variáveis para seleção
        selecting = False
        start_point = None
        end_point = None
        current_img = screenshot_cv.copy()
        
        def mouse_callback(event, x, y, flags, param):
            nonlocal selecting, start_point, end_point, current_img
            
            if event == cv2.EVENT_LBUTTONDOWN:
                selecting = True
                start_point = (x, y)
                end_point = (x, y)
            
            elif event == cv2.EVENT_MOUSEMOVE and selecting:
                end_point = (x, y)
                current_img = screenshot_cv.copy()
                cv2.rectangle(current_img, start_point, end_point, (0, 255, 0), 2)
                cv2.imshow(window_name, current_img)
            
            elif event == cv2.EVENT_LBUTTONUP:
                selecting = False
                end_point = (x, y)
                current_img = screenshot_cv.copy()
                cv2.rectangle(current_img, start_point, end_point, (0, 255, 0), 2)
                cv2.imshow(window_name, current_img)
        
        cv2.setMouseCallback(window_name, mouse_callback)
        cv2.imshow(window_name, screenshot_cv)
        
        while True:
            key = cv2.waitKey(1) & 0xFF
            
            if key == 13:  # ENTER
                if start_point and end_point:
                    break
                else:
                    print("Selecione uma área primeiro!")
            
            elif key == 27:  # ESC
                cv2.destroyAllWindows()
                print("Captura cancelada pelo usuário")
                return None
        
        cv2.destroyAllWindows()
        
        # Extrai a região selecionada
        if start_point and end_point:
            x1, y1 = start_point
            x2, y2 = end_point
            
            # Garante que as coordenadas estejam na ordem correta
            x1, x2 = min(x1, x2), max(x1, x2)
            y1, y2 = min(y1, y2), max(y1, y2)
            
            template = screenshot_cv[y1:y2, x1:x2]
            
            if template.size > 0:
                # Salva o template
                timestamp = int(time.time())
                template_filename = f"slow_download_template_{timestamp}.png"
                template_path = os.path.join(self.templates_dir, template_filename)
                
                cv2.imwrite(template_path, template)
                print(f"Template salvo em: {template_path}")
                print(f"Dimensões: {template.shape[1]}x{template.shape[0]} pixels")
                
                return template_path
            else:
                print("Região selecionada inválida!")
                return None
        
        return None
    
    def capture_template_coordinates(self, x: int, y: int, width: int, height: int) -> str:
        """
        Captura um template usando coordenadas específicas.
        
        Args:
            x, y: Coordenadas do canto superior esquerdo
            width, height: Largura e altura da região
            
        Returns:
            Caminho do arquivo de template salvo
        """
        try:
            # Captura a região específica
            screenshot = pyautogui.screenshot(region=(x, y, width, height))
            screenshot_np = np.array(screenshot)
            template = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
            
            # Salva o template
            timestamp = int(time.time())
            template_filename = f"slow_download_template_{timestamp}.png"
            template_path = os.path.join(self.templates_dir, template_filename)
            
            cv2.imwrite(template_path, template)
            print(f"Template capturado e salvo em: {template_path}")
            print(f"Dimensões: {width}x{height} pixels")
            
            return template_path
            
        except Exception as e:
            print(f"Erro ao capturar template: {e}")
            return None
    
    def test_template(self, template_path: str) -> bool:
        """
        Testa um template contra a tela atual.
        
        Args:
            template_path: Caminho para o arquivo de template
            
        Returns:
            True se o template foi encontrado, False caso contrário
        """
        try:
            if not os.path.exists(template_path):
                print(f"Template não encontrado: {template_path}")
                return False
            
            # Carrega o template
            template = cv2.imread(template_path, cv2.IMREAD_COLOR)
            if template is None:
                print("Erro ao carregar template")
                return False
            
            # Captura a tela
            screenshot = pyautogui.screenshot()
            screenshot_np = np.array(screenshot)
            screenshot_cv = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
            
            # Template matching
            result = cv2.matchTemplate(screenshot_cv, template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            
            print(f"Confiança máxima encontrada: {max_val:.3f}")
            
            if max_val >= 0.8:
                print("✓ Template encontrado na tela!")
                
                # Mostra a localização encontrada
                h, w = template.shape[:2]
                top_left = max_loc
                bottom_right = (top_left[0] + w, top_left[1] + h)
                
                result_img = screenshot_cv.copy()
                cv2.rectangle(result_img, top_left, bottom_right, (0, 255, 0), 3)
                
                cv2.namedWindow("Template Encontrado", cv2.WINDOW_NORMAL)
                cv2.resizeWindow("Template Encontrado", 1200, 800)
                cv2.imshow("Template Encontrado", result_img)
                
                print("Pressione qualquer tecla para fechar a visualização...")
                cv2.waitKey(0)
                cv2.destroyAllWindows()
                
                return True
            else:
                print("✗ Template não encontrado na tela (confiança insuficiente)")
                return False
                
        except Exception as e:
            print(f"Erro ao testar template: {e}")
            return False
    
    def list_templates(self):
        """Lista todos os templates disponíveis."""
        templates = []
        for filename in os.listdir(self.templates_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
                templates.append(os.path.join(self.templates_dir, filename))
        
        if templates:
            print("Templates disponíveis:")
            for i, template in enumerate(templates, 1):
                print(f"{i}. {template}")
        else:
            print("Nenhum template encontrado!")
        
        return templates


def main():
    """Função principal para utilitário de template."""
    creator = TemplateCreator()
    
    while True:
        print("\n=== Utilitário de Template - Nexus Auto Clicker ===")
        print("1. Capturar template interativo")
        print("2. Capturar template por coordenadas")
        print("3. Testar template existente")
        print("4. Listar templates")
        print("5. Sair")
        
        choice = input("\nEscolha uma opção: ").strip()
        
        if choice == '1':
            result = creator.capture_template_interactive()
            if result:
                print(f"Template criado com sucesso: {result}")
            
        elif choice == '2':
            try:
                print("Digite as coordenadas da região do botão:")
                x = int(input("X (canto superior esquerdo): "))
                y = int(input("Y (canto superior esquerdo): "))
                width = int(input("Largura: "))
                height = int(input("Altura: "))
                
                result = creator.capture_template_coordinates(x, y, width, height)
                if result:
                    print(f"Template criado com sucesso: {result}")
            except ValueError:
                print("Coordenadas inválidas!")
        
        elif choice == '3':
            templates = creator.list_templates()
            if templates:
                try:
                    index = int(input("Digite o número do template para testar: ")) - 1
                    if 0 <= index < len(templates):
                        creator.test_template(templates[index])
                    else:
                        print("Número inválido!")
                except ValueError:
                    print("Entrada inválida!")
            
        elif choice == '4':
            creator.list_templates()
        
        elif choice == '5':
            print("Saindo...")
            break
        
        else:
            print("Opção inválida!")


if __name__ == "__main__":
    main()
