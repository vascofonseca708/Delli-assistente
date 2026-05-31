#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Motor de Voz e Reconhecimento - DELLI

Gerencia:
- Reconhecimento de fala
- Síntese de voz
- Processamento de áudio
"""

import logging
import speech_recognition as sr
import pyttsx3
from pathlib import Path


class VoiceEngine:
    """
    Motor de voz que gerencia entrada e saída de áudio.
    """

    def __init__(self, config):
        """Inicializa motor de voz.
        
        Args:
            config (dict): Configuração do assistente
        """
        self.config = config
        self.logger = logging.getLogger(__name__)
        
        # Inicializa reconhecedor de fala
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = config['recognition'].get('energy_threshold', 4000)
        
        # Inicializa sintetizador de voz
        self.engine = pyttsx3.init()
        self._setup_voice()
        
        self.logger.info("Motor de voz inicializado")

    def _setup_voice(self):
        """Configura propriedades da voz sintetizada."""
        try:
            # Taxa de fala
            rate = self.config['voice'].get('speech_rate', 150)
            self.engine.setProperty('rate', rate)
            
            # Volume
            volume = self.config['voice'].get('volume', 1.0)
            self.engine.setProperty('volume', volume)
            
            # Voz (tenta usar voz feminina por padrão)
            voices = self.engine.getProperty('voices')
            gender = self.config['voice'].get('voice_gender', 'female')
            
            if gender == 'female' and len(voices) > 1:
                self.engine.setProperty('voice', voices[1].id)
            elif voices:
                self.engine.setProperty('voice', voices[0].id)
            
            self.logger.info("Voz configurada com sucesso")
        
        except Exception as e:
            self.logger.error(f"Erro ao configurar voz: {str(e)}")

    def listen(self, timeout=None, phrase_time_limit=None):
        """Escuta e captura áudio do microfone.
        
        Args:
            timeout (int): Tempo máximo de espera
            phrase_time_limit (int): Duração máxima da frase
            
        Returns:
            AudioData: Dados de áudio capturados ou None
        """
        try:
            timeout = timeout or self.config['recognition'].get('timeout', 10)
            phrase_time_limit = phrase_time_limit or self.config['recognition'].get('phrase_time_limit', 5)
            
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                try:
                    audio = self.recognizer.listen(
                        source,
                        timeout=timeout,
                        phrase_time_limit=phrase_time_limit
                    )
                    return audio
                except sr.WaitTimeoutError:
                    self.logger.debug("Tempo de espera excedido")
                    return None
        
        except Exception as e:
            self.logger.error(f"Erro ao escutar: {str(e)}")
            return None

    def transcribe(self, audio):
        """Transcreve áudio em texto.
        
        Args:
            audio (AudioData): Dados de áudio a transcrever
            
        Returns:
            str: Texto transcrito ou None
        """
        if audio is None:
            return None
        
        try:
            language = self.config['recognition'].get('language', 'pt-BR')
            text = self.recognizer.recognize_google(audio, language=language)
            self.logger.debug(f"Áudio transcrito: {text}")
            return text.lower().strip()
        
        except sr.UnknownValueError:
            self.logger.debug("Áudio não foi compreendido")
            return None
        except sr.RequestError as e:
            self.logger.error(f"Erro na requisição de transcrição: {str(e)}")
            return None
        except Exception as e:
            self.logger.error(f"Erro ao transcrever: {str(e)}")
            return None

    def speak(self, text):
        """Emite texto por voz.
        
        Args:
            text (str): Texto a ser falado
        """
        try:
            if not text:
                return
            
            self.logger.debug(f"Emitindo voz: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        
        except Exception as e:
            self.logger.error(f"Erro ao emitir voz: {str(e)}")

    def stop_speaking(self):
        """Para a emissão de voz atual."""
        try:
            self.engine.stop()
        except Exception as e:
            self.logger.error(f"Erro ao parar voz: {str(e)}")
