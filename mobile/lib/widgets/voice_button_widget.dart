import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/delli_provider.dart';

class VoiceButtonWidget extends StatelessWidget {
  const VoiceButtonWidget({Key? key}) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return Consumer<DelliProvider>(
      builder: (context, provider, _) {
        return Container(
          padding: const EdgeInsets.all(24),
          decoration: BoxDecoration(
            border: Border(
              top: BorderSide(
                color: Colors.grey[300]!,
                width: 1,
              ),
            ),
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              if (provider.transcript.isNotEmpty)
                Container(
                  padding: const EdgeInsets.all(16),
                  margin: const EdgeInsets.only(bottom: 16),
                  decoration: BoxDecoration(
                    color: Colors.grey[100],
                    borderRadius: BorderRadius.circular(12),
                  ),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Você disse:',
                        style: Theme.of(context)
                            .textTheme
                            .labelSmall
                            ?.copyWith(
                              color: Colors.grey[600],
                            ),
                      ),
                      const SizedBox(height: 8),
                      Text(
                        provider.transcript,
                        style: Theme.of(context).textTheme.bodyMedium,
                      ),
                      const SizedBox(height: 8),
                      LinearProgressIndicator(
                        value: provider.confidence,
                        minHeight: 4,
                      ),
                      const SizedBox(height: 4),
                      Text(
                        'Confiança: ${(provider.confidence * 100).toStringAsFixed(0)}%',
                        style: Theme.of(context)
                            .textTheme
                            .labelSmall
                            ?.copyWith(
                              color: Colors.grey[600],
                            ),
                      ),
                    ],
                  ),
                ),
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  FloatingActionButton.extended(
                    heroTag: null,
                    onPressed: provider.isListening
                        ? () => provider.stopListening()
                        : () => provider.startListening(),
                    backgroundColor: provider.isListening
                        ? Colors.red
                        : const Color(0xFF6366F1),
                    label: Text(
                      provider.isListening ? 'Parar' : 'Falar',
                    ),
                    icon: Icon(
                      provider.isListening ? Icons.stop : Icons.mic,
                    ),
                  ),
                  const SizedBox(width: 12),
                  if (provider.isSpeaking)
                    FloatingActionButton(
                      heroTag: null,
                      mini: true,
                      onPressed: () {},
                      backgroundColor: Colors.orange,
                      child: const Icon(Icons.volume_up),
                    ),
                ],
              ),
            ],
          ),
        );
      },
    );
  }
}
