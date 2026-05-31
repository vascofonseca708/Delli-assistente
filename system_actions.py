#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ações do Sistema - DELLI

Executa ações no sistema operacional:
- Abrir pastas e arquivos
- Abrir aplicativos
- Reproduzir mídia
"""

import os
import sys
import logging
import subprocess
from pathlib import Path
import platform


class SystemActions:
    """
    Executa ações no sistema operacional.
    """

    def __init__(self, config):
        """Inicializa ações do sistema.
        
        Args:
            config (dict): Configuração do assistente
        """
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.system = platform.system()

    def open_python_env(self):
        """Abre ambiente Python ou IDE configurada."""
        try:
            # Tenta abrir IDE configurada
            ide_path = self.config['paths'].get('python_ide')
            
            if ide_path and os.path.exists(ide_path):
                self.logger.info(f"Abrindo IDE: {ide_path}")
                self._execute_command(ide_path)
                return
            
            # Fallback: tenta abrir VSCode
            if self._execute_command('code .'):
                self.logger.info("VSCode aberto")
                return
            
            # Fallback: tenta abrir Python IDLE
            if self.system == "Windows":
                self._execute_command('python -m idlelib.idle')
            else:
                self._execute_command('python3 -m idlelib.idle')
            
            self.logger.info("Ambiente Python aberto")
        
        except Exception as e:
            self.logger.error(f"Erro ao abrir ambiente Python: {str(e)}")

    def open_folder(self, folder_name=None):
        """Abre pasta no explorador de arquivos.
        
        Args:
            folder_name (str): Nome da pasta a abrir
        """
        try:
            # Se nenhuma pasta especificada, abre pasta padrão
            if not folder_name:
                folder_path = self.config['paths'].get('default_folder')
                if not folder_path:
                    folder_path = str(Path.home() / "Downloads")
            else:
                # Tenta encontrar a pasta
                folder_path = self._find_folder(folder_name)
            
            if not os.path.exists(folder_path):
                self.logger.warning(f"Pasta não encontrada: {folder_path}")
                return
            
            self.logger.info(f"Abrindo pasta: {folder_path}")
            
            if self.system == "Windows":
                os.startfile(folder_path)
            elif self.system == "Darwin":  # macOS
                self._execute_command(f"open '{folder_path}'")
            else:  # Linux
                self._execute_command(f"xdg-open '{folder_path}'")
        
        except Exception as e:
            self.logger.error(f"Erro ao abrir pasta: {str(e)}")

    def play_music(self):
        """Toca música da pasta configurada."""
        try:
            music_folder = self.config['paths'].get('music_folder')
            
            if not music_folder or not os.path.exists(music_folder):
                music_folder = str(Path.home() / "Music")
            
            self.logger.info(f"Tocando música de: {music_folder}")
            
            if self.system == "Windows":
                os.startfile(music_folder)
            elif self.system == "Darwin":
                self._execute_command(f"open '{music_folder}'")
            else:
                self._execute_command(f"xdg-open '{music_folder}'")
        
        except Exception as e:
            self.logger.error(f"Erro ao tocar música: {str(e)}")

    def open_videos(self):
        """Abre pasta de vídeos ou reprodutor."""
        try:
            videos_folder = self.config['paths'].get('videos_folder')
            
            if not videos_folder or not os.path.exists(videos_folder):
                videos_folder = str(Path.home() / "Videos")
            
            self.logger.info(f"Abrindo vídeos de: {videos_folder}")
            
            if self.system == "Windows":
                os.startfile(videos_folder)
            elif self.system == "Darwin":
                self._execute_command(f"open '{videos_folder}'")
            else:
                self._execute_command(f"xdg-open '{videos_folder}'")
        
        except Exception as e:
            self.logger.error(f"Erro ao abrir vídeos: {str(e)}")

    def _find_folder(self, folder_name):
        """Procura pasta pelo nome.
        
        Args:
            folder_name (str): Nome da pasta
            
        Returns:
            str: Caminho da pasta encontrada
        """
        # Procura em locais comuns
        search_paths = [
            Path.home(),
            Path.home() / "Desktop",
            Path.home() / "Documents",
            Path.home() / "Downloads",
            Path.home() / "Music",
            Path.home() / "Videos"
        ]
        
        folder_lower = folder_name.lower()
        
        for search_path in search_paths:
            if search_path.exists():
                for item in search_path.iterdir():
                    if item.is_dir() and folder_lower in item.name.lower():
                        return str(item)
        
        # Se não encontrar, retorna o nome como está
        return folder_name

    def _execute_command(self, command):
        """Executa comando no shell.
        
        Args:
            command (str): Comando a executar
            
        Returns:
            bool: True se sucesso, False caso contrário
        """
        try:
            if self.system == "Windows":
                subprocess.Popen(command, shell=True)
            else:
                subprocess.Popen(command, shell=True)
            return True
        except Exception as e:
            self.logger.error(f"Erro ao executar comando: {str(e)}")
            return False
