import 'package:flutter/foundation.dart';
import 'package:speech_to_text/speech_to_text.dart';
import 'package:flutter_tts/flutter_tts.dart';
import '../models/command_model.dart';
import '../services/command_service.dart';

class DelliProvider extends ChangeNotifier {
  final SpeechToText _speechToText = SpeechToText();
  final FlutterTts _tts = FlutterTts();
  final CommandService _commandService = CommandService();

  bool _isListening = false;
  bool _isSpeaking = false;
  String _transcript = '';
  String _assistantResponse = '';
  List<ChatMessage> _chatHistory = [];
  double _confidence = 0.0;

  bool get isListening => _isListening;
  bool get isSpeaking => _isSpeaking;
  String get transcript => _transcript;
  String get assistantResponse => _assistantResponse;
  List<ChatMessage> get chatHistory => _chatHistory;
  double get confidence => _confidence;

  DelliProvider() {
    _initializeSpeech();
    _initializeTts();
  }

  Future<void> _initializeSpeech() async {
    try {
      await _speechToText.initialize(
        onError: (error) => debugPrint('Speech Error: $error'),
        onStatus: (status) => debugPrint('Speech Status: $status'),
      );
    } catch (e) {
      debugPrint('Error initializing speech: $e');
    }
  }

  Future<void> _initializeTts() async {
    try {
      await _tts.setLanguage('pt-BR');
      await _tts.setSpeechRate(0.8);
      await _tts.setVolume(1.0);
      await _tts.setPitch(1.0);
    } catch (e) {
      debugPrint('Error initializing TTS: $e');
    }
  }

  Future<void> startListening() async {
    if (!_speechToText.isAvailable) {
      _assistantResponse = 'Microfone não disponível';
      notifyListeners();
      return;
    }

    if (_isListening) return;

    _isListening = true;
    _transcript = '';
    _confidence = 0.0;
    notifyListeners();

    try {
      await _speechToText.listen(
        onResult: (result) {
          _transcript = result.recognizedWords;
          _confidence = result.confidence;
          notifyListeners();

          if (result.finalResult) {
            stopListening();
            _processCommand(_transcript);
          }
        },
        localeId: 'pt_BR',
      );
    } catch (e) {
      debugPrint('Error listening: $e');
      _isListening = false;
      notifyListeners();
    }
  }

  Future<void> stopListening() async {
    _isListening = false;
    await _speechToText.stop();
    notifyListeners();
  }

  void _processCommand(String command) {
    final result = _commandService.processCommand(command);
    _assistantResponse = result.response;

    // Add to chat history
    _chatHistory.add(
      ChatMessage(
        text: command,
        isUser: true,
        timestamp: DateTime.now(),
      ),
    );

    _chatHistory.add(
      ChatMessage(
        text: _assistantResponse,
        isUser: false,
        timestamp: DateTime.now(),
      ),
    );

    notifyListeners();
    _speakResponse(_assistantResponse);
  }

  Future<void> _speakResponse(String text) async {
    _isSpeaking = true;
    notifyListeners();

    try {
      await _tts.speak(text);
      await Future.delayed(const Duration(milliseconds: 500));
    } catch (e) {
      debugPrint('Error speaking: $e');
    } finally {
      _isSpeaking = false;
      notifyListeners();
    }
  }

  void clearHistory() {
    _chatHistory.clear();
    _transcript = '';
    _assistantResponse = '';
    notifyListeners();
  }

  @override
  void dispose() {
    _tts.stop();
    _speechToText.cancel();
    super.dispose();
  }
}

class ChatMessage {
  final String text;
  final bool isUser;
  final DateTime timestamp;

  ChatMessage({
    required this.text,
    required this.isUser,
    required this.timestamp,
  });
}
