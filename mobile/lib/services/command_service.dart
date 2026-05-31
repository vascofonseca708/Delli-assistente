import 'package:delli_mobile/models/command_model.dart';

class CommandService {
  late List<Command> commands;

  CommandService() {
    _initializeCommands();
  }

  void _initializeCommands() {
    commands = [
      Command(
        id: 'greeting',
        name: 'Saudação',
        triggers: ['oi', 'olá', 'e aí', 'como vai'],
        response: 'Olá! Sou o Delli, seu assistente inteligente. Como posso ajudá-lo?',
      ),
      Command(
        id: 'help',
        name: 'Ajuda',
        triggers: ['ajuda', 'o que você faz', 'quais comandos', 'me ajuda'],
        response:
            'Posso ajudá-lo com informações, responder perguntas, contar piadas e muito mais. Teste: "Delli, conte uma piada" ou "Delli, qual é a hora?"',
      ),
      Command(
        id: 'time',
        name: 'Hora',
        triggers: ['que horas são', 'qual é a hora', 'horário', 'me diga a hora'],
        response: _getTimeResponse(),
      ),
      Command(
        id: 'date',
        name: 'Data',
        triggers: ['qual é a data', 'que dia é hoje', 'me diga a data'],
        response: _getDateResponse(),
      ),
      Command(
        id: 'joke',
        name: 'Piada',
        triggers: ['conte uma piada', 'uma piada', 'me faz rir', 'faça-me rir'],
        response:
            'Por que o livro de matemática se suicidou? Porque tinha muitos problemas!',
      ),
      Command(
        id: 'info',
        name: 'Informação',
        triggers: ['quem é você', 'sobre você', 'o que você é'],
        response:
            'Eu sou DELLI, um assistente inteligente offline inspirado no JARVIS. Estou aqui para ajudá-lo no seu dia a dia!',
      ),
      Command(
        id: 'goodbye',
        name: 'Despedida',
        triggers: ['tchau', 'adeus', 'até logo', 'falou', 'até'],
        response: 'Até logo! Foi um prazer ajudá-lo!',
      ),
    ];
  }

  CommandResult processCommand(String userInput) {
    final input = userInput.toLowerCase().trim();

    // Check if input contains wake word
    if (!input.contains('delli') && input.length > 0) {
      return CommandResult(
        action: 'none',
        response: 'Diga "Delli" antes do comando. Por exemplo: "Delli, que horas são?"',
      );
    }

    // Remove wake word
    String command = input.replaceFirst('delli', '').trim();
    if (command.startsWith(',')) {
      command = command.substring(1).trim();
    }

    // Find matching command
    for (final cmd in commands) {
      for (final trigger in cmd.triggers) {
        if (command.contains(trigger)) {
          return CommandResult(
            action: cmd.id,
            response: cmd.response,
          );
        }
      }
    }

    return CommandResult(
      action: 'unknown',
      response:
          'Desculpe, não entendi o comando. Tente "Delli, ajuda" para ver o que posso fazer.',
    );
  }

  static String _getTimeResponse() {
    final now = DateTime.now();
    final hours = now.hour.toString().padLeft(2, '0');
    final minutes = now.minute.toString().padLeft(2, '0');
    return 'Agora são ${hours}h${minutes}.';
  }

  static String _getDateResponse() {
    final now = DateTime.now();
    final months = [
      'janeiro',
      'fevereiro',
      'março',
      'abril',
      'maio',
      'junho',
      'julho',
      'agosto',
      'setembro',
      'outubro',
      'novembro',
      'dezembro',
    ];
    return 'Hoje é ${now.day} de ${months[now.month - 1]} de ${now.year}.';
  }
}
