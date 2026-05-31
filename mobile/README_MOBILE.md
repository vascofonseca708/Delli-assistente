# 📱 DELLI Mobile - Assistente iOS/Android

> Versão mobile do DELLI para iOS e Android usando Flutter

## 🎯 Features

- ✅ Reconhecimento de voz offline
- ✅ Síntese de voz em português
- ✅ Interface moderna e responsiva
- ✅ Histórico de chat
- ✅ Múltiplos comandos predefinidos
- ✅ Funciona 100% offline

## 📋 Pré-requisitos

- Flutter 3.0+
- Dart 3.0+
- iOS 11+ (para iPhone)
- Android 7.0+ (API 24+)
- Xcode (para iOS)
- Android Studio (para Android)

## 🚀 Instalação

### 1. Instale Flutter

**macOS/Linux:**
```bash
git clone https://github.com/flutter/flutter.git -b stable
export PATH="$PATH:`pwd`/flutter/bin"
```

**Windows:**
Baixe em: https://flutter.dev/docs/get-started/install/windows

### 2. Clone o projeto

```bash
cd Delli-assistente/mobile
flutter pub get
```

### 3. Conecte um dispositivo ou emulador

**iOS (macOS):**
```bash
open -a Simulator
flutter run
```

**Android:**
```bash
# Conecte via USB ou use emulador
flutter run
```

## 📱 Testando

### 1. Inicie o app
```bash
flutter run
```

### 2. Pressione o botão de microfone

### 3. Fale um comando

**Exemplos:**
- "Delli, que horas são?"
- "Delli, qual é a data?"
- "Delli, conte uma piada"
- "Delli, quem é você?"
- "Delli, ajuda"
- "Delli, tchau"

## 🎤 Comandos Disponíveis

| Comando | Triggers | Resposta |
|---------|----------|----------|
| Saudação | "oi", "olá" | Cumprimento personalizado |
| Hora | "que horas", "horário" | Hora atual |
| Data | "qual é a data" | Data atual |
| Piada | "conte uma piada" | Uma piada |
| Info | "quem é você" | Informações sobre DELLI |
| Ajuda | "ajuda", "o que você faz" | Lista de comandos |
| Despedida | "tchau", "adeus" | Mensagem de despedida |

## 🏗️ Estrutura do Projeto

```
mobile/
├── lib/
│   ├── main.dart                    # Entry point
│   ├── providers/
│   │   └── delli_provider.dart     # State management
│   ├── screens/
│   │   └── home_screen.dart        # Tela principal
│   ├── widgets/
│   │   ├── chat_widget.dart        # Widget de chat
│   │   └── voice_button_widget.dart # Botão de voz
│   ├── services/
│   │   └── command_service.dart    # Processamento de comandos
│   └── models/
│       └── command_model.dart      # Modelos de dados
├── android/                         # Configurações Android
├── ios/                            # Configurações iOS
├── pubspec.yaml                    # Dependências
└── README_MOBILE.md               # Este arquivo
```

## 🔧 Configuração de Permissões

### Android

Arquivo: `android/app/src/main/AndroidManifest.xml`

```xml
<uses-permission android:name="android.permission.RECORD_AUDIO" />
<uses-permission android:name="android.permission.INTERNET" />
```

### iOS

Arquivo: `ios/Runner/Info.plist`

```xml
<key>NSMicrophoneUsageDescription</key>
<string>DELLI precisa acessar seu microfone para ouvir seus comandos</string>
<key>NSSpeechRecognitionUsageDescription</key>
<string>DELLI precisa do reconhecimento de fala para processar seus comandos</string>
```

## 🎨 Personalização

### Mudar cores

Edite em `lib/main.dart`:

```dart
colorScheme: ColorScheme.fromSeed(
  seedColor: const Color(0xFF6366F1), // Mude esta cor
  brightness: Brightness.light,
)
```

### Adicionar novos comandos

Edite em `lib/services/command_service.dart`:

```dart
Command(
  id: 'seu_comando',
  name: 'Nome do Comando',
  triggers: ['trigger1', 'trigger2'],
  response: 'Resposta aqui',
),
```

### Mudar idioma

Edite em `lib/services/command_service.dart` e `lib/providers/delli_provider.dart`:

```dart
await _tts.setLanguage('en-US'); // Para inglês
// localeId: 'en_US' para reconhecimento
```

## 🐛 Troubleshooting

### Microfone não funciona

1. Verifique permissões do app
2. Reinicie o app
3. Verifique conexão de áudio

### Síntese de voz não funciona

1. Instale idioma português em Settings
2. Reinicie o app
3. Verifique volume do dispositivo

### Build falha

```bash
# Limpe cache
flutter clean

# Reinstale dependências
flutter pub get

# Tente novamente
flutter run
```

## 📦 Build para Produção

### Android
```bash
flutter build apk --release
```

### iOS
```bash
flutter build ios --release
```

## 🤝 Contribuindo

Sinta-se livre para fazer fork e melhorar!

## 📄 Licença

MIT License - Veja LICENSE no repositório

## 👨‍💻 Autor

**Vasco Fonseca**
GitHub: [@vascofonseca708](https://github.com/vascofonseca708)

---

**DELLI Mobile** © 2026 - Seu assistente inteligente no seu bolso 📱
