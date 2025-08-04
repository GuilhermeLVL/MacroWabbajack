import cv2
import numpy as np
import pyautogui
import time
import threading
import keyboard
import os
from typing import Tuple, Optional
import logging
from datetime import datetime


class NexusAutoClicker:
    """
    Macro para clique automático no botão 'Slow Download' do Nexus durante instalação do Wabbajack.
    
    Features:
    - Reconhecimento visual do botão usando template matching
    - Operação em segundo plano
    - Configurável para diferentes resoluções
    - Sistema de cooldown para evitar cliques múltiplos
    - Logging detalhado de ações
    """
    
    def __init__(self, template_path: str = "templates/slow_download_button.png"):
        """
        Inicializa o auto-clicker.
        
        Args:
            template_path: Caminho para a imagem modelo do botão
        """
        self.template_path = template_path
        self.template = None
        self.running = False
        self.last_click_time = 0
        
        # Configurações
        self.confidence_threshold = 0.8  # Limiar de confiança para detecção
        self.scan_interval = 1.0  # Intervalo entre verificações (segundos)
        self.click_cooldown = 5.0  # Tempo mínimo entre cliques (segundos)
        self.search_region = None  # Região da tela para buscar (x, y, width, height)
        self.mouse_offset = (-200, -100)  # Offset para mover mouse após clique (x, y) - AUMENTADO
        self.auto_scroll = True  # Scroll automático quando botão não encontrado
        self.scroll_attempts = 0  # Contador de tentativas de scroll
        self.max_scroll_attempts = 3  # Máximo de scrolls antes de resetar
        
        # Setup logging
        self._setup_logging()
        
        # Configurações do PyAutoGUI
        pyautogui.FAILSAFE = True  # Move mouse para canto superior esquerdo para parar
        pyautogui.PAUSE = 0.1  # Pausa pequena entre ações
        
        self.logger.info("NexusAutoClicker inicializado")
    
    def _setup_logging(self):
        """Configura o sistema de logging."""
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        log_filename = f"nexus_autoclicker_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        log_path = os.path.join(log_dir, log_filename)
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_path),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def load_template(self) -> bool:
        """
        Carrega a imagem modelo do botão.
        
        Returns:
            True se carregou com sucesso, False caso contrário
        """
        try:
            if not os.path.exists(self.template_path):
                self.logger.error(f"Template não encontrado: {self.template_path}")
                return False
            
            self.template = cv2.imread(self.template_path, cv2.IMREAD_COLOR)
            if self.template is None:
                self.logger.error("Falha ao carregar template")
                return False
            
            self.logger.info(f"Template carregado: {self.template.shape}")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao carregar template: {e}")
            return False
    
    def capture_screen(self) -> np.ndarray:
        """
        Captura a tela ou região específica.
        
        Returns:
            Array numpy com a imagem capturada
        """
        try:
            if self.search_region:
                x, y, w, h = self.search_region
                screenshot = pyautogui.screenshot(region=(x, y, w, h))
            else:
                screenshot = pyautogui.screenshot()
            
            # Converte PIL para OpenCV format
            screenshot_np = np.array(screenshot)
            screenshot_cv = cv2.cvtColor(screenshot_np, cv2.COLOR_RGB2BGR)
            
            return screenshot_cv
        except Exception as e:
            self.logger.error(f"Erro ao capturar tela: {e}")
            return None
    
    def find_button(self, screenshot: np.ndarray) -> Optional[Tuple[int, int]]:
        """
        Procura o botão na screenshot usando template matching.
        
        Args:
            screenshot: Imagem da tela capturada
            
        Returns:
            Tupla (x, y) com coordenadas do centro do botão, ou None se não encontrado
        """
        try:
            if self.template is None:
                return None
            
            # Template matching
            result = cv2.matchTemplate(screenshot, self.template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
            
            self.logger.debug(f"Confiança do template matching: {max_val:.3f}")
            
            if max_val >= self.confidence_threshold:
                # Calcula o centro do botão
                h, w = self.template.shape[:2]
                center_x = max_loc[0] + w // 2
                center_y = max_loc[1] + h // 2
                
                # Ajusta coordenadas se usando região específica
                if self.search_region:
                    center_x += self.search_region[0]
                    center_y += self.search_region[1]
                
                self.logger.info(f"Botão encontrado em ({center_x}, {center_y}) com confiança {max_val:.3f}")
                return (center_x, center_y)
            
            return None
        except Exception as e:
            self.logger.error(f"Erro na detecção do botão: {e}")
            return None
    
    def click_button(self, position: Tuple[int, int]) -> bool:
        """
        Clica no botão na posição especificada.
        
        Args:
            position: Tupla (x, y) com as coordenadas do clique
            
        Returns:
            True se clicou com sucesso, False caso contrário
        """
        try:
            current_time = time.time()
            
            # Verifica cooldown
            if current_time - self.last_click_time < self.click_cooldown:
                remaining = self.click_cooldown - (current_time - self.last_click_time)
                self.logger.debug(f"Cooldown ativo, aguardando {remaining:.1f}s")
                return False
            
            x, y = position
            
            # Move o mouse e clica
            pyautogui.moveTo(x, y, duration=0.2)
            time.sleep(0.1)
            pyautogui.click()
            
            # Move o mouse para longe do botão para evitar hover
            # Usa o offset configurado (agora com distância maior)
            offset_x = x + self.mouse_offset[0]
            offset_y = y + self.mouse_offset[1]
            
            # Garante que não saia da tela (com margens maiores)
            screen_width, screen_height = pyautogui.size()
            offset_x = max(50, min(offset_x, screen_width - 50))
            offset_y = max(50, min(offset_y, screen_height - 50))
            
            # Move o mouse para a nova posição com movimento mais rápido
            pyautogui.moveTo(offset_x, offset_y, duration=0.2)
            
            self.last_click_time = current_time
            self.logger.info(f"Clique realizado em ({x}, {y}) - Mouse movido para ({offset_x}, {offset_y})")
            
            return True
        except Exception as e:
            self.logger.error(f"Erro ao clicar: {e}")
            return False
    
    def auto_scroll_page(self):
        """
        Faz scroll automático na página para procurar o botão.
        """
        try:
            if not self.auto_scroll:
                return
            
            # Scroll para baixo (3 roladas da roda do mouse)
            pyautogui.scroll(-3)
            self.scroll_attempts += 1
            
            self.logger.info(f"Scroll automático #{self.scroll_attempts} realizado")
            
            # Se tentou muito, volta para o topo
            if self.scroll_attempts >= self.max_scroll_attempts:
                pyautogui.scroll(10)  # Scroll para cima (volta ao topo)
                self.scroll_attempts = 0
                self.logger.info("Voltando ao topo da página")
                
        except Exception as e:
            self.logger.error(f"Erro no scroll automático: {e}")
    
    def scan_and_click(self):
        """Loop principal de varredura e clique."""
        self.logger.info("Iniciando varredura...")
        
        while self.running:
            try:
                # Captura a tela
                screenshot = self.capture_screen()
                if screenshot is None:
                    time.sleep(self.scan_interval)
                    continue
                
                # Procura o botão
                button_position = self.find_button(screenshot)
                
                if button_position:
                    # Tenta clicar no botão
                    if self.click_button(button_position):
                        self.logger.info("Clique automático realizado com sucesso!")
                
                # Aguarda antes da próxima verificação
                time.sleep(self.scan_interval)
                
            except Exception as e:
                self.logger.error(f"Erro no loop principal: {e}")
                time.sleep(self.scan_interval)
    
    def start(self):
        """Inicia o macro em uma thread separada."""
        if not self.load_template():
            self.logger.error("Não foi possível carregar o template. Macro não iniciado.")
            return False
        
        self.running = True
        self.scan_thread = threading.Thread(target=self.scan_and_click, daemon=True)
        self.scan_thread.start()
        
        self.logger.info("Macro iniciado! Pressione 'q' para parar ou mova o mouse para o canto superior esquerdo.")
        return True
    
    def stop(self):
        """Para o macro."""
        self.running = False
        if hasattr(self, 'scan_thread'):
            self.scan_thread.join(timeout=2)
        self.logger.info("Macro parado")
    
    def set_search_region(self, x: int, y: int, width: int, height: int):
        """
        Define uma região específica da tela para buscar o botão.
        
        Args:
            x, y: Coordenadas do canto superior esquerdo
            width, height: Largura e altura da região
        """
        self.search_region = (x, y, width, height)
        self.logger.info(f"Região de busca definida: {self.search_region}")
    
    def set_confidence_threshold(self, threshold: float):
        """Define o limiar de confiança para detecção."""
        self.confidence_threshold = max(0.0, min(1.0, threshold))
        self.logger.info(f"Limiar de confiança: {self.confidence_threshold}")
    
    def set_scan_interval(self, interval: float):
        """Define o intervalo entre verificações."""
        self.scan_interval = max(0.1, interval)
        self.logger.info(f"Intervalo de verificação: {self.scan_interval}s")
    
    def set_click_cooldown(self, cooldown: float):
        """Define o tempo mínimo entre cliques."""
        self.click_cooldown = max(0.0, cooldown)
        self.logger.info(f"Cooldown entre cliques: {self.click_cooldown}s")
    
    def set_mouse_offset(self, offset_x: int, offset_y: int):
        """
        Define o offset para mover o mouse após o clique.
        
        Args:
            offset_x: Pixels para mover horizontalmente (negativo = esquerda)
            offset_y: Pixels para mover verticalmente (negativo = acima)
        """
        self.mouse_offset = (offset_x, offset_y)
        self.logger.info(f"Offset do mouse: {self.mouse_offset}")


def main():
    """Função principal para execução do macro."""
    print("=== Nexus Auto Clicker para Wabbajack ===")
    print("Pressione 'q' para parar o macro a qualquer momento")
    print("Ou mova o mouse para o canto superior esquerdo da tela")
    print()
    
    # Inicializa o auto-clicker
    clicker = NexusAutoClicker()
    
    # Configurações opcionais (descomente para usar)
    # clicker.set_confidence_threshold(0.8)
    # clicker.set_scan_interval(1.0)
    # clicker.set_click_cooldown(5.0)
    # clicker.set_mouse_offset(-100, -50)  # Move mouse 100px esquerda, 50px acima
    # clicker.set_search_region(0, 0, 1920, 1080)  # Para monitor 1920x1080
    # clicker.set_search_region(0, 0, 1920, 1080)  # Para monitor 1920x1080
    
    # Inicia o macro
    if not clicker.start():
        print("Falha ao iniciar o macro!")
        return
    
    try:
        # Loop principal - aguarda comando para parar
        while clicker.running:
            if keyboard.is_pressed('q'):
                print("\nParando macro...")
                break
            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nInterrompido pelo usuário")
    except Exception as e:
        print(f"Erro: {e}")
    finally:
        clicker.stop()
        print("Macro finalizado!")


if __name__ == "__main__":
    main()
