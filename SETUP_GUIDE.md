# 🚀 Guia de Configuração - DELLI

## Pré-requisitos

### Sistema Operacional
- Windows 10+
- macOS 10.14+
- Linux (Ubuntu 18.04+)

### Instalação do Python

#### Windows
1. Baixe em https://www.python.org/downloads/
2. Durante instalação, **marque**: "Add Python to PATH"
3. Verifique: `python --version`

#### macOS
```bash
brew install python3
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

## Instalação Completa

### Passo 1: Clone o Repositório
```bash
git clone https://github.com/vascofonseca708/Delli-assistente.git
cd Delli-assistente
```

### Passo 2: Crie Ambiente Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Passo 3: Instale Dependências
```bash
pip install -r requirements.txt
```

### Passo 4: Configuração Inicial

Edite `config.json` com seus caminhos:

```json
"paths": {
  "python_ide": "C:\\Users\\SEU_USUARIO\\AppData\\Local\\Programs\\Python\\Python39\\pythonw.exe",
  "music_folder": "C:\\Users\\SEU_USUARIO\\Music",
  "videos_folder": "C:\\Users\\SEU_USUARIO\\Videos",
  "default_folder": "C:\\Users\\SEU_USUARIO\\Desktop"
}
```

## Como Encontrar Seus Caminhos

### Windows

**Python:**
```bash
where python
# Copie o caminho retornado
```

**Pastas:**
- Music: `C:\Users\SEU_USUARIO\Music`
- Videos: `C:\Users\SEU_USUARIO\Videos`
- Desktop: `C:\Users\SEU_USUARIO\Desktop`

**IDE Alternativas:**
- VSCode: instale extension "Python"
- PyCharm: https://www.jetbrains.com/pt-br/pycharm/

### macOS

**Python:**
```bash
which python3
```

**Pastas:**
- Music: `~/Music`
- Videos: `~/Videos`
- Desktop: `~/Desktop`

### Linux

**Python:**
```bash
which python3
```

**Pastas:**
- Music: `~/Music`
- Videos: `~/Videos`
- Desktop: `~/Desktop`

## Solução de Problemas

### ❌ "ModuleNotFoundError: No module named 'speech_recognition'"

```bash
pip install SpeechRecognition
```

### ❌ "Microfone não funciona"

**Windows:**
- Verifique: Configurações > Som > Entrada
- Teste em outro aplicativo (Discord, Skype)

**macOS/Linux:**
```bash
record -r 16000 -b 16 -c 1 test.wav
```

### ❌ "Erro: esperar por microfone..."

1. Reinicie o DELLI
2. Verifique a entrada de áudio
3. Reduza ruído de fundo

### ❌ "IDE não abre"

1. Verifique caminho em `config.json`
2. Use caminho absoluto completo
3. Verifique permissões (Windows: Execute como Admin)

## Testes

### Testar Reconhecimento de Voz

```bash
python -c "import speech_recognition as sr; print('Microfone OK')"
```

### Testar Síntese de Voz

```bash
python -c "import pyttsx3; e = pyttsx3.init(); e.say('Olá'); e.runAndWait()"
```

## Iniciando DELLI

```bash
python main.py
```

Você verá:
```
╔═══════════════════════════════════════════════════════════╗
║          🤖 DELLI - Assistente Offline v1.0.0            ║
╚═══════════════════════════════════════════════════════════╝

💡 Dica: Diga 'Delli' para ativar o assistente

✅ DELLI iniciado e pronto!

🎤 Aguardando comando de ativação...
```

## Próximos Passos

1. ✅ Diga "Delli" para ativar
2. ✅ Teste: "Delli, abrir ambiente"
3. ✅ Teste: "Delli, toca uma música"
4. ✅ Teste: "Delli, abrir pasta downloads"

## Suporte

Se tiver problemas:
1. Verifique `logs/delli.log`
2. Ative debug em `config.json`: `"debug": true`
3. Abra issue em: https://github.com/vascofonseca708/Delli-assistente/issues

---

**Happy Testing! 🚀**
