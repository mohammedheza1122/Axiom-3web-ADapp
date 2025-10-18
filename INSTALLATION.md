# Installation Guide

This guide will help you install and set up the Video Content Growth and Optimization System on your machine.

## System Requirements

### Minimum Requirements
- **Operating System**: Windows 10, macOS 10.14, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 8 GB (16 GB recommended for large videos)
- **Storage**: 10 GB free space (for models and temporary files)
- **Internet**: Required for initial model downloads and API access

### Recommended Requirements
- **RAM**: 16 GB or more
- **Storage**: SSD with 20+ GB free space
- **GPU**: NVIDIA GPU with CUDA support (optional, for faster processing)

## Installation Methods

### Method 1: Quick Install (Recommended)

1. **Clone the repository**:
```bash
git clone https://github.com/video-optimizer/video-optimizer.git
cd video-optimizer
```

2. **Create virtual environment**:
```bash
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Test installation**:
```bash
python video_optimizer_cli.py --help
```

### Method 2: Development Install

For developers who want to modify the code:

1. **Clone and setup**:
```bash
git clone https://github.com/video-optimizer/video-optimizer.git
cd video-optimizer
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
```

2. **Install in development mode**:
```bash
pip install -e .
pip install -r requirements-dev.txt
```

3. **Run tests**:
```bash
pytest tests/
```

### Method 3: Docker Install

If you prefer using Docker:

1. **Build Docker image**:
```bash
git clone https://github.com/video-optimizer/video-optimizer.git
cd video-optimizer
docker build -t video-optimizer .
```

2. **Run container**:
```bash
docker run -v $(pwd)/videos:/app/videos -v $(pwd)/results:/app/results video-optimizer process-file /app/videos/your_video.mp4
```

## Platform-Specific Instructions

### Windows

1. **Install Python**:
   - Download from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Install Git**:
   - Download from [git-scm.com](https://git-scm.com/download/win)

3. **Install Visual Studio Build Tools** (if you encounter compilation errors):
   - Download from [Microsoft](https://visualstudio.microsoft.com/visual-cpp-build-tools/)

4. **Install FFmpeg** (required for video processing):
   ```cmd
   # Using chocolatey (recommended)
   choco install ffmpeg
   
   # Or download from https://ffmpeg.org/download.html
   ```

### macOS

1. **Install Homebrew** (if not already installed):
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

2. **Install dependencies**:
```bash
brew install python git ffmpeg
```

3. **Install Xcode Command Line Tools** (if needed):
```bash
xcode-select --install
```

### Linux (Ubuntu/Debian)

1. **Update system and install dependencies**:
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv git ffmpeg libsndfile1 portaudio19-dev
```

2. **For CentOS/RHEL/Fedora**:
```bash
sudo dnf install python3 python3-pip git ffmpeg libsndfile portaudio-devel
# or for older versions:
sudo yum install python3 python3-pip git ffmpeg libsndfile portaudio-devel
```

## GPU Support (Optional)

For faster processing with NVIDIA GPUs:

1. **Install CUDA Toolkit**:
   - Download from [NVIDIA CUDA](https://developer.nvidia.com/cuda-downloads)
   - Follow platform-specific installation instructions

2. **Install GPU-enabled PyTorch**:
```bash
pip install torch torchaudio --index-url https://download.pytorch.org/whl/cu118
```

3. **Verify GPU support**:
```python
import torch
print(torch.cuda.is_available())  # Should return True
```

## API Setup

### YouTube API Setup

1. **Create Google Cloud Project**:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project or select existing one

2. **Enable YouTube Data API v3**:
   - Go to "APIs & Services" > "Library"
   - Search for "YouTube Data API v3" and enable it

3. **Create OAuth2 Credentials**:
   - Go to "APIs & Services" > "Credentials"
   - Click "Create Credentials" > "OAuth 2.0 Client IDs"
   - Choose "Desktop Application"
   - Download the JSON file

4. **Configure credentials**:
```bash
# Copy your credentials file to the project directory
cp ~/Downloads/client_secret_*.json youtube_credentials.json
```

### TikTok API Setup (Optional)

**Note**: TikTok API access requires approval and is limited.

1. **Apply for TikTok Developer Access**:
   - Visit [TikTok for Developers](https://developers.tiktok.com/)
   - Submit application (approval process can take weeks)

2. **Configure credentials** (once approved):
```bash
# Create .env file from template
cp .env.example .env

# Edit .env file with your TikTok credentials
TIKTOK_ACCESS_TOKEN=your_token_here
TIKTOK_CLIENT_KEY=your_client_key_here
```

## Configuration

1. **Create configuration file**:
```bash
cp .env.example .env
```

2. **Edit configuration** (optional):
```bash
# Edit .env file with your preferred settings
nano .env  # or use your preferred editor
```

3. **Key configuration options**:
   - `WHISPER_MODEL`: Choose model size (tiny/base/small/medium/large)
   - `ENABLE_GPU`: Set to true if you have CUDA GPU
   - `LOG_LEVEL`: Set logging verbosity
   - `OUTPUT_FORMAT`: Choose output format (json/csv/yaml)

## Verification

### Test Basic Functionality

1. **Test CLI help**:
```bash
python video_optimizer_cli.py --help
```

2. **Test video processing** (with sample video):
```bash
# Download a sample video or use your own
python video_optimizer_cli.py process-file sample_video.mp4 --output test_results.json
```

3. **Test YouTube integration** (if configured):
```bash
python video_optimizer_cli.py process-youtube "https://www.youtube.com/watch?v=dQw4w9WgXcQ" --output youtube_test.json
```

### Run Example Scripts

```bash
# Run usage examples
python examples/example_usage.py
```

## Troubleshooting

### Common Issues

#### "ModuleNotFoundError: No module named 'video_optimizer'"
```bash
# Make sure you're in the correct directory and virtual environment is activated
cd video-optimizer
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -e .
```

#### "FFmpeg not found"
```bash
# Install FFmpeg for your platform
# Windows (with chocolatey):
choco install ffmpeg

# macOS:
brew install ffmpeg

# Linux:
sudo apt install ffmpeg
```

#### "CUDA out of memory" (GPU users)
```bash
# Use smaller Whisper model or disable GPU
export CUDA_VISIBLE_DEVICES=""  # Disable GPU
# or
python video_optimizer_cli.py process-file video.mp4 --whisper-model tiny
```

#### "YouTube API quota exceeded"
- Wait for quota reset (daily limit)
- Request quota increase in Google Cloud Console
- Use multiple API keys for higher throughput

#### "Permission denied" errors
```bash
# Make sure scripts are executable
chmod +x video_optimizer_cli.py
chmod +x examples/example_usage.py
```

### Performance Optimization

1. **For large videos**:
   - Use smaller Whisper models (`tiny` or `base`)
   - Increase system RAM or use swap file
   - Process videos in segments

2. **For batch processing**:
   - Use SSD storage for faster I/O
   - Process during off-peak hours for API calls
   - Consider using multiple API keys

3. **Memory optimization**:
```bash
# Limit memory usage
export OMP_NUM_THREADS=2
export MKL_NUM_THREADS=2
```

## Getting Help

If you encounter issues:

1. **Check the logs**:
```bash
# Enable debug logging
export LOG_LEVEL=DEBUG
python video_optimizer_cli.py process-file video.mp4
```

2. **Search existing issues**:
   - Check [GitHub Issues](https://github.com/video-optimizer/video-optimizer/issues)

3. **Create new issue**:
   - Include system information
   - Provide error logs
   - Describe steps to reproduce

4. **Community support**:
   - Join our [Discord server](https://discord.gg/video-optimizer)
   - Follow [@VideoOptimizer](https://twitter.com/VideoOptimizer) on Twitter

## Next Steps

After successful installation:

1. **Read the [README.md](README.md)** for usage instructions
2. **Try the [examples](examples/example_usage.py)** to understand features
3. **Configure API access** for YouTube/TikTok integration
4. **Start optimizing your videos!**

---

**Installation complete!** 🎉 You're ready to start optimizing your video content for maximum growth and engagement.