from flask import Flask, request, Response, send_from_directory
import subprocess
import os
import json

app = Flask(__name__)

# Define the download directory
DOWNLOAD_DIR = os.path.expanduser("~/Downloads/ytdlp_downloads")

# Ensure download directory exists
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

@app.route('/download', methods=['POST'])
def download():
    """Handle download requests with real-time streaming"""
    try:
        # Get JSON data from request
        data = request.get_json()
        if not data or 'url' not in data or 'format' not in data:
            return Response("Invalid request data", status=400)

        url = data['url']
        format_option = data['format']

        # Construct yt-dlp command based on format
        if format_option == 'best':
            cmd = ['yt-dlp', '-f', 'best', '--progress', '-o', f'{DOWNLOAD_DIR}/%(title)s.%(ext)s', url]
        elif format_option == 'bestaudio-m4a':
            cmd = ['yt-dlp', '-f', 'bestaudio', '--extract-audio', '--audio-format', 'm4a', '--progress', '-o', f'{DOWNLOAD_DIR}/%(title)s.%(ext)s', url]
        elif format_option == 'bestaudio-mp3':
            cmd = ['yt-dlp', '-f', 'bestaudio', '--extract-audio', '--audio-format', 'mp3', '--progress', '-o', f'{DOWNLOAD_DIR}/%(title)s.%(ext)s', url]
        else:
            return Response("Invalid format option", status=400)

        def generate():
            """Generator function to stream yt-dlp output"""
            try:
                # Start the subprocess
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                    universal_newlines=True
                )

                # Stream output line by line
                while True:
                    output = process.stdout.readline()
                    if output == '' and process.poll() is not None:
                        break
                    if output:
                        # Send the output as SSE
                        yield f"data: {json.dumps({'output': output.strip()})}\n\n"

                # Wait for process to complete
                process.wait()

                # Send completion message
                if process.returncode == 0:
                    yield f"data: {json.dumps({'output': 'Download completed successfully!', 'done': True})}\n\n"
                else:
                    yield f"data: {json.dumps({'output': f'Download failed with exit code {process.returncode}', 'done': True})}\n\n"

            except Exception as e:
                yield f"data: {json.dumps({'output': f'Error: {str(e)}', 'done': True})}\n\n"

        return Response(generate(), mimetype='text/event-stream')

    except Exception as e:
        return Response(f"Server error: {str(e)}", status=500)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)