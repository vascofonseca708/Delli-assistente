#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Processador de Comandos - DELLI

Responsável por:
- Identificar comandos
- Extrair parâmetros
- Mapear para ações
"""

import logging
from difflib import SequenceMatcher


class CommandProcessor:
    """
    Processa e identifica comandos de voz.
    """

    def __init__(self, config):
        """Inicializa processador de comandos.
        
        Args:
            config (dict): Configuração do assistente
        """
        self.config = config
        self.logger = logging.getLogger(__name__)
        self.commands = config['commands']

    def extract_command(self, full_command):
        """Extrai comando após palavra de ativação.
        
        Args:
            full_command (str): Comando completo incluindo palavra de ativação
            
        Returns:
            str: Comando extraído
        """
        wake_word = self.config['assistant']['wake_word'].lower()
        command = full_command.lower()
        
        # Remove palavra de ativação
        if wake_word in command:
            command = command.split(wake_word, 1)[1].strip()
            return command
        
        return command

    def identify_command(self, command):
        """Identifica qual ação executar baseado no comando.
        
        Args:
            command (str): Comando extraído
            
        Returns:
            str: ID da ação a executar
        """
        command = command.lower().strip()
        
        # Busca match em cada categoria de comandos
        for action, triggers in self.commands.items():
            for trigger in triggers:
                similarity = self._calculate_similarity(command, trigger)
                # Se 70% de similaridade ou mais, considera um match
                if similarity > 0.7 or trigger in command:
                    self.logger.info(f"Comando identificado: {action}")
                    return action
        
        self.logger.warning(f"Comando não identificado: {command}")
        return None

    def extract_folder(self, command):
        """Extrai nome da pasta do comando.
        
        Args:
            command (str): Comando contendo nome da pasta
            
        Returns:
            str: Nome da pasta
        """
        keywords = ['pasta', 'diretório', 'abrir']
        command = command.lower()
        
        # Remove palavras-chave
        for keyword in keywords:
            command = command.replace(keyword, '').strip()
        
        return command if command else None

    def _calculate_similarity(self, text1, text2):
        """Calcula similaridade entre dois textos.
        
        Args:
            text1 (str): Primeiro texto
            text2 (str): Segundo texto
            
        Returns:
            float: Valor de similaridade (0-1)
        """
        return SequenceMatcher(None, text1, text2).ratio()
