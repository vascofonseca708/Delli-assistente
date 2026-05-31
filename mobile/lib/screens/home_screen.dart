import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/delli_provider.dart';
import '../widgets/chat_widget.dart';
import '../widgets/voice_button_widget.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        elevation: 0,
        centerTitle: true,
        title: const Text(
          '🤖 DELLI',
          style: TextStyle(
            fontSize: 24,
            fontWeight: FontWeight.bold,
          ),
        ),
        actions: [
          IconButton(
            icon: const Icon(Icons.info_outline),
            onPressed: () => _showAbout(context),
          ),
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: () =>
                Provider.of<DelliProvider>(context, listen: false)
                    .clearHistory(),
          ),
        ],
      ),
      body: Column(
        children: [
          Expanded(
            child: Consumer<DelliProvider>(
              builder: (context, provider, _) {
                if (provider.chatHistory.isEmpty) {
                  return Center(
                    child: Column(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text(
                          '🤖',
                          style: Theme.of(context)
                              .textTheme
                              .displayLarge
                              ?.copyWith(fontSize: 80),
                        ),
                        const SizedBox(height: 24),
                        Text(
                          'Bem-vindo ao DELLI',
                          style: Theme.of(context).textTheme.headlineSmall,
                        ),
                        const SizedBox(height: 12),
                        Text(
                          'Seu assistente inteligente offline',
                          style: Theme.of(context)
                              .textTheme
                              .bodyMedium
                              ?.copyWith(
                                color: Colors.grey,
                              ),
                        ),
                        const SizedBox(height: 32),
                        Text(
                          'Pressione o botão e fale',
                          style: Theme.of(context)
                              .textTheme
                              .bodyLarge
                              ?.copyWith(
                                color: Colors.grey[600],
                              ),
                        ),
                      ],
                    ),
                  );
                }

                return ChatWidget(messages: provider.chatHistory);
              },
            ),
          ),
          const VoiceButtonWidget(),
        ],
      ),
    );
  }

  void _showAbout(BuildContext context) {
    showDialog(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Sobre DELLI'),
        content: const Column(
          mainAxisSize: MainAxisSize.min,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Versão: 1.0.0'),
            SizedBox(height: 12),
            Text(
              'Um assistente inteligente offline inspirado no JARVIS do Homem de Ferro.',
            ),
            SizedBox(height: 12),
            Text('Desenvolvido por: Vasco Fonseca'),
            SizedBox(height: 12),
            Text('GitHub: @vascofonseca708'),
          ],
        ),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('Fechar'),
          ),
        ],
      ),
    );
  }
}
