#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DELLI - Assistente de IA Offline
Versão 1.0.0

Um assistente inteligente similar ao JARVIS do Homem de Ferro.
Desenvolvido para rodar completamente offline.

Autor: Vasco Fonseca
GitHub: https://github.com/vascofonseca708/Delli-assistente
"""

import os
import sys
import json
import logging
from pathlib import Path
from datetime import datetime

try:
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    class Fore:
        GREEN = YELLOW = RED = CYAN = MAGENTA = ""
        RESET = ""
    class Style:
        BRIGHT = RESET = ""

from voice_engine import VoiceEngine
from command_processor import CommandProcessor
from system_actions import SystemActions


class DELLI:
    """
    Classe principal do assistente DELLI.
    Gerencia inicialização, loop principal e encerramento.
    """

    def __init__(self):
        """Inicializa o assistente DELLI."""
        self.config = self._load_config()
        self.setup_logging()
        self.logger = logging.getLogger(__name__)
        
        self.logger.info("="*60)
        self.logger.info(f"🤖 DELLI Assistente v{self.config['assistant']['version']}")
        self.logger.info("="*60)
        
        self.voice_engine = VoiceEngine(self.config)
        self.command_processor = CommandProcessor(self.config)
        self.system_actions = SystemActions(self.config)
        self.running = False

    def _load_config(self):
        """Carrega arquivo de configuração."""
        config_path = Path(__file__).parent / "config.json"
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"{Fore.RED}❌ Arquivo config.json não encontrado!")
            sys.exit(1)
        except json.JSONDecodeError:
            print(f"{Fore.RED}❌ Erro ao ler config.json")
            sys.exit(1)

    def setup_logging(self):
        """Configura sistema de logging."""
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        
        log_file = log_dir / "delli.log"
        log_level = logging.DEBUG if self.config['assistant'].get('debug') else logging.INFO
        
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )

    def print_header(self):
        """Exibe header visual do DELLI."""
        print(f"{Fore.CYAN}{Style.BRIGHT}")
        print("╔═══════════════════════════════════════════════════════════╗")
        print(f"║          🤖 DELLI - Assistente Offline v1.0.0            ║")
        print("╚═══════════════════════════════════════════════════════════╝")
        print(f"{Style.RESET}")
        print(f"{Fore.YELLOW}💡 Dica: Diga 'Delli' para ativar o assistente{Style.RESET}\n")

    def start(self):
        """Inicia o loop principal do assistente."""
        self.running = True
        self.print_header()
        
        try:
            self.logger.info("Assistente iniciado com sucesso")
            print(f"{Fore.GREEN}✅ DELLI iniciado e pronto!\n")
            print(f"{Fore.CYAN}🎤 Aguardando comando de ativação...\n")
            print("Para sair, diga 'Delli, fechar' ou pressione Ctrl+C\n")
            print("-" * 60)
            
            while self.running:
                try:
                    # Aguarda comando de ativação
                    audio = self.voice_engine.listen()
                    
                    if audio is None:
                        continue
                    
                    # Transcreve áudio
                    command = self.voice_engine.transcribe(audio)
                    
                    if command is None:
                        continue
                    
                    self.logger.debug(f"Comando recebido: {command}")
                    print(f"{Fore.YELLOW}🎤 Você disse: {command}{Style.RESET}")
                    
                    # Verifica se é comando de ativação
                    if self._is_wake_word(command):
                        self.handle_command(command)
                    
                except KeyboardInterrupt:
                    self.shutdown()
                except Exception as e:
                    self.logger.error(f"Erro no loop principal: {str(e)}", exc_info=True)
                    print(f"{Fore.RED}❌ Erro: {str(e)}{Style.RESET}")
                    continue
        
        except Exception as e:
            self.logger.critical(f"Erro crítico: {str(e)}", exc_info=True)
            print(f"{Fore.RED}❌ Erro crítico: {str(e)}{Style.RESET}")
            self.shutdown()

    def _is_wake_word(self, command):
        """Verifica se o comando contém a palavra de ativação."""
        wake_word = self.config['assistant']['wake_word'].lower()
        return wake_word in command.lower()

    def handle_command(self, full_command):
        """Processa comando após ativação."""
        try:
            # Extrai comando após a palavra de ativação
            command = self.command_processor.extract_command(full_command)
            
            if not command:
                self._respond("Desculpe, não entendi o comando.")
                return
            
            self.logger.info(f"Processando comando: {command}")
            print(f"{Fore.MAGENTA}⚙️ Processando: {command}{Style.RESET}")
            
            # Identifica e executa comando
            action = self.command_processor.identify_command(command)
            
            if action == "greeting":
                self._respond(self.config['responses']['greeting'])
            
            elif action == "help":
                self._respond(self.config['responses']['help'])
            
            elif action == "open_python_env":
                self._respond(self.config['responses']['opening_python'])
                self.system_actions.open_python_env()
            
            elif action == "open_folder":
                self._respond(self.config['responses']['opening_folder'])
                folder = self.command_processor.extract_folder(command)
                self.system_actions.open_folder(folder)
            
            elif action == "play_music":
                self._respond(self.config['responses']['playing_music'])
                self.system_actions.play_music()
            
            elif action == "open_videos":
                self._respond(self.config['responses']['opening_videos'])
                self.system_actions.open_videos()
            
            elif action == "close":
                self._respond(self.config['responses']['goodbye'])
                self.shutdown()
            
            else:
                self._respond(self.config['responses']['not_understood'])
            
            print("-" * 60)
        
        except Exception as e:
            self.logger.error(f"Erro ao processar comando: {str(e)}", exc_info=True)
            self._respond(self.config['responses']['error'])

    def _respond(self, text):
        """Emite resposta por voz e texto."""
        print(f"{Fore.GREEN}🤖 DELLI: {text}{Style.RESET}")
        if self.config['features']['voice_feedback']:
            try:
                self.voice_engine.speak(text)
            except Exception as e:
                self.logger.error(f"Erro ao emitir resposta: {str(e)}")

    def shutdown(self):
        """Encerra o assistente gracefully."""
        self.running = False
        self.logger.info("Assistente encerrado")
        print(f"\n{Fore.CYAN}👋 Encerrando DELLI...\n{Style.RESET}")
        sys.exit(0)


def main():
    """Função principal."""
    try:
        delli = DELLI()
        delli.start()
    except Exception as e:
        print(f"{Fore.RED}Erro fatal: {str(e)}{Style.RESET}")
        sys.exit(1)


if __name__ == "__main__":
    main()
