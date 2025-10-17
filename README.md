# yt-dlp Web UI

A minimal web-based user interface for the yt-dlp command-line tool. This application runs locally on your machine and provides a clean interface for downloading videos and audio from various platforms.

## Features

- **Clean Web Interface**: Simple, responsive UI built with Tailwind CSS
- **Real-time Progress**: Live streaming of download progress and output
- **Multiple Formats**: Support for video and audio downloads in different formats
- **Local Operation**: Runs entirely on your local machine

## Prerequisites

- **Python 3.6+** installed on your system
- **yt-dlp** installed and accessible in your system's PATH
- **Flask** (will be installed via pip)

### Installing yt-dlp

If you don't have yt-dlp installed, you can install it using one of these methods:

**Using pip:**
```bash
pip install yt-dlp
```

**Using Homebrew (macOS):**
```bash
brew install yt-dlp
```

**Using other package managers:**
- Ubuntu/Debian: `sudo apt install yt-dlp`
- Arch Linux: `sudo pacman -S yt-dlp`
- Windows (Chocolatey): `choco install yt-dlp`

## Installation & Setup

1. **Clone or download** this repository to your local machine

2. **Install Flask** (the only required Python dependency):
   ```bash
   pip install flask
   ```

3. **Navigate to the project directory**:
   ```bash
   cd yt-dlp-web
   ```

## Running the Application

1. **Start the Flask server**:
   ```bash
   python app.py
   ```

2. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Start downloading**: Paste a video URL, select your preferred format, and click "Download"

## Usage

### Supported Formats

- **Best Quality (Video + Audio)**: Downloads the best available video and audio quality
- **Best Audio Only (M4A)**: Downloads only audio in M4A format
- **Best Audio Only (MP3)**: Downloads only audio in MP3 format

### Download Location

All downloads are saved to:
```
~/Downloads/ytdlp_downloads/
```

The application will automatically create this directory if it doesn't exist.

### Real-time Output

The interface displays live progress updates from yt-dlp, including:
- Download progress percentage
- File size information
- Speed and ETA
- Any errors or warnings

## Troubleshooting

### yt-dlp not found
If you get an error about yt-dlp not being found:
- Ensure yt-dlp is installed and in your PATH
- Try running `yt-dlp --version` in your terminal to verify installation
- On macOS, you might need to restart your terminal after installation

### Port already in use
If port 5000 is already in use:
- Edit `app.py` and change the port number in the last line
- Or kill the process using the port: `lsof -ti:5000 | xargs kill -9`

### Permission issues
If you encounter permission errors when creating the download directory:
- Ensure you have write permissions to your Downloads folder
- You can modify the `DOWNLOAD_DIR` variable in `app.py` to use a different location

## Security Note

This application runs a local web server and executes yt-dlp commands on your system. It is intended for personal use only and should not be exposed to the internet or used in untrusted networks.

## License

This project is open source and available under the MIT License.