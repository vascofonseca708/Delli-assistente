# DELLI - Assistente de IA Offline 🤖

> Um assistente inteligente similar ao JARVIS do Homem de Ferro, desenvolvido para rodar offline com várias funcionalidades.

## 🎯 Características Principais

- ✅ **Ativação por voz**: Diga "Delli" para ativar
- ✅ **Abrir pastas e arquivos**: Gerencie diretórios
- ✅ **Controlar playlists**: Abra e gerencie vídeos
- ✅ **Tocar músicas**: Reproduza áudio local
- ✅ **Ambiente Python**: Abra IDE e ambiente de desenvolvimento
- ✅ **Resposta por voz**: Feedback audível em tempo real
- ✅ **Customizável**: Configure conforme suas necessidades
- ✅ **Offline**: Funciona completamente offline

## 📋 Requisitos

- Python 3.8+
- Microfone funcionando
- Caixas de som/fones para áudio
- Windows, macOS ou Linux

## 🚀 Instalação

### 1. Clone o repositório
```bash
git clone https://github.com/vascofonseca708/Delli-assistente.git
cd Delli-assistente
```

### 2. Crie um ambiente virtual (opcional mas recomendado)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

## ⚙️ Configuração

Edite o arquivo `config.json` para personalizar:

```json
{
  "assistant_name": "Delli",
  "wake_word": "delli",
  "language": "pt-BR",
  "debug": true,
  "commands": {
    "open_python_env": ["abrir ambiente", "abrir python"],
    "open_folder": ["abrir pasta", "abrir diretório"],
    "play_music": ["tocar música", "toca uma música"],
    "open_videos": ["abrir vídeos", "abrir playlist"]
  },
  "paths": {
    "python_ide": "C:\\Users\\YOUR_USERNAME\\AppData\\Local\\Programs\\Python\\Python39\\pythonw.exe",
    "music_folder": "C:\\Users\\YOUR_USERNAME\\Music",
    "videos_folder": "C:\\Users\\YOUR_USERNAME\\Videos"
  }
}
```

## 🎮 Como Usar

### Iniciar o DELLI
```bash
python main.py
```

Você verá:
```
🤖 DELLI Assistente iniciado...
🎤 Aguardando comando de ativação... (diga "Delli")
```

### Exemplos de Comandos

1. **Abrir Ambiente Python**
   - Diga: "Delli, abrir meu ambiente de desenvolvimento"
   - Resposta: "Abrindo ambiente Python..."

2. **Tocar Música**
   - Diga: "Delli, toca uma música"
   - Resposta: "Tocando música..."

3. **Abrir Pasta**
   - Diga: "Delli, abrir pasta Downloads"
   - Resposta: "Abrindo pasta..."

4. **Abrir Playlist de Vídeos**
   - Diga: "Delli, abrir minha playlist"
   - Resposta: "Abrindo vídeos..."

## 📁 Estrutura do Projeto

```
Delli-assistente/
├── main.py                 # Arquivo principal
├── voice_engine.py        # Motor de reconhecimento de voz
├── command_processor.py   # Processador de comandos
├── system_actions.py      # Ações do sistema
├── config.json            # Configurações
├── requirements.txt       # Dependências
├── README.md             # Este arquivo
├── SETUP_GUIDE.md        # Guia detalhado de setup
├── logs/                 # Pasta de logs
└── sounds/               # Áudios customizados (opcional)
```

## 🔧 Arquivos Principais

### main.py
Arquivo principal que inicializa e gerencia o assistente.

### voice_engine.py
Gerencia reconhecimento de voz e síntese de áudio.

### command_processor.py
Processa comandos e triggers.

### system_actions.py
Executa ações do sistema (abrir pastas, aplicativos, etc).

### config.json
Arquivo de configuração customizável.

## 🎨 Personalizações

### Adicionar Novo Comando

1. Abra `config.json`
2. Adicione em `commands`:
```json
"new_command": ["trigger 1", "trigger 2"]
```

3. Abra `command_processor.py` e adicione o handler:
```python
elif "trigger" in command:
    system_actions.execute_new_command()
```

### Mudar Voz
Edite em `voice_engine.py`:
```python
self.engine.setProperty('voice', voice_id)
self.engine.setProperty('rate', 150)  # Velocidade
```

## 🐛 Troubleshooting

### Microfone não funciona
- Verifique permissões de áudio
- Teste o microfone em outro aplicativo
- Reinicie o script

### Reconhecimento de voz ruim
- Reduza ruído de fundo
- Fale mais claramente
- Ajuste sensibilidade em `config.json`

### Aplicativos não abrem
- Verifique os caminhos em `config.json`
- Use caminhos absolutos completos

## 📝 Logs

Os logs são salvos em `logs/delli.log`.

Para debug, ative em `config.json`:
```json
"debug": true
```

## 🤝 Contribuindo

Sinta-se livre para fazer fork e melhorar o projeto!

## 📄 Licença

MIT License - Veja LICENSE.md

## 👨‍💻 Autor

**Vasco Fonseca**  
GitHub: [@vascofonseca708](https://github.com/vascofonseca708)

---

**DELLI** © 2026 - Seu assistente pessoal offline 🚀
