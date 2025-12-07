import os
import logging
import tempfile
import subprocess
from pathlib import Path
import whisper
import requests
from urllib.parse import urlparse

logger = logging.getLogger(__name__)


class VideoTranscriber:
    """Handles video download and transcription using Whisper."""
    
    def __init__(self, model_name='base'):
        """
        Initialize the transcriber.
        
        Args:
            model_name: Whisper model to use (tiny, base, small, medium, large)
        """
        self.model_name = model_name
        self.model = None
        self.download_dir = Path('downloads')
        self.download_dir.mkdir(exist_ok=True)
        
        logger.info(f"Initializing Whisper model: {model_name}")
        self._load_model()
    
    def _load_model(self):
        """Load the Whisper model (done once at startup)."""
        try:
            self.model = whisper.load_model(self.model_name)
            logger.info(f"Whisper model '{self.model_name}' loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Whisper model: {e}")
            raise
    
    def download_video(self, video_url, output_path=None):
        """
        Download video from URL.
        
        Args:
            video_url: URL of the video
            output_path: Optional output path (auto-generated if not provided)
            
        Returns:
            Path to downloaded video file
        """
        try:
            if not output_path:
                # Generate temp filename
                temp_file = tempfile.NamedTemporaryFile(
                    delete=False, 
                    suffix='.mp4',
                    dir=self.download_dir
                )
                output_path = temp_file.name
                temp_file.close()
            
            logger.info(f"Downloading video from: {video_url[:100]}...")
            
            # Try using yt-dlp first (best for various platforms)
            try:
                result = subprocess.run(
                    ['yt-dlp', '-o', output_path, video_url],
                    capture_output=True,
                    text=True,
                    timeout=300
                )
                
                if result.returncode == 0 and os.path.exists(output_path):
                    logger.info(f"Video downloaded successfully: {output_path}")
                    return output_path
                else:
                    logger.warning(f"yt-dlp failed: {result.stderr}")
            except FileNotFoundError:
                logger.warning("yt-dlp not found, falling back to direct download")
            except subprocess.TimeoutExpired:
                logger.warning("yt-dlp timed out")
            
            # Fallback: direct download with requests
            logger.info("Attempting direct download with requests...")
            response = requests.get(video_url, stream=True, timeout=60)
            response.raise_for_status()
            
            with open(output_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            logger.info(f"Video downloaded successfully (direct): {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Failed to download video: {e}")
            raise
    
    def extract_audio(self, video_path, audio_path=None):
        """
        Extract audio from video file using ffmpeg.
        
        Args:
            video_path: Path to video file
            audio_path: Optional output audio path (auto-generated if not provided)
            
        Returns:
            Path to extracted audio file
        """
        try:
            if not audio_path:
                audio_path = str(Path(video_path).with_suffix('.wav'))
            
            logger.info(f"Extracting audio from: {video_path}")
            
            # Use ffmpeg to extract audio
            result = subprocess.run([
                'ffmpeg',
                '-i', video_path,
                '-vn',  # No video
                '-acodec', 'pcm_s16le',  # PCM 16-bit
                '-ar', '16000',  # 16kHz sample rate
                '-ac', '1',  # Mono
                '-y',  # Overwrite
                audio_path
            ], capture_output=True, text=True, timeout=300)
            
            if result.returncode != 0:
                logger.error(f"ffmpeg error: {result.stderr}")
                raise Exception(f"Audio extraction failed: {result.stderr}")
            
            logger.info(f"Audio extracted successfully: {audio_path}")
            return audio_path
            
        except FileNotFoundError:
            logger.error("ffmpeg not found. Please install ffmpeg.")
            raise Exception("ffmpeg is required but not installed. Please install it.")
        except Exception as e:
            logger.error(f"Failed to extract audio: {e}")
            raise
    
    def transcribe_audio(self, audio_path):
        """
        Transcribe audio file using Whisper.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Transcription text
        """
        try:
            if not self.model:
                self._load_model()
            
            logger.info(f"Transcribing audio: {audio_path}")
            
            # Transcribe with Whisper
            result = self.model.transcribe(
                audio_path,
                language='en',  # Auto-detect if not English
                task='transcribe',
                verbose=False
            )
            
            transcription = result['text'].strip()
            logger.info(f"Transcription completed: {len(transcription)} characters")
            
            return transcription
            
        except Exception as e:
            logger.error(f"Failed to transcribe audio: {e}")
            raise
    
    def transcribe_video(self, video_url):
        """
        Complete pipeline: download video, extract audio, transcribe.
        
        Args:
            video_url: URL of the video to transcribe
            
        Returns:
            Transcription text
        """
        video_path = None
        audio_path = None
        
        try:
            # Step 1: Download video
            video_path = self.download_video(video_url)
            
            # Step 2: Extract audio
            audio_path = self.extract_audio(video_path)
            
            # Step 3: Transcribe
            transcription = self.transcribe_audio(audio_path)
            
            return transcription
            
        finally:
            # Cleanup temporary files
            if video_path and os.path.exists(video_path):
                try:
                    os.remove(video_path)
                    logger.info(f"Cleaned up video file: {video_path}")
                except Exception as e:
                    logger.warning(f"Failed to remove video file: {e}")
            
            if audio_path and os.path.exists(audio_path):
                try:
                    os.remove(audio_path)
                    logger.info(f"Cleaned up audio file: {audio_path}")
                except Exception as e:
                    logger.warning(f"Failed to remove audio file: {e}")
    
    def cleanup_old_files(self, max_age_hours=24):
        """
        Clean up old downloaded files.
        
        Args:
            max_age_hours: Maximum age of files to keep (in hours)
        """
        try:
            import time
            current_time = time.time()
            max_age_seconds = max_age_hours * 3600
            
            for file_path in self.download_dir.iterdir():
                if file_path.is_file():
                    file_age = current_time - file_path.stat().st_mtime
                    if file_age > max_age_seconds:
                        file_path.unlink()
                        logger.info(f"Removed old file: {file_path}")
        
        except Exception as e:
            logger.warning(f"Failed to cleanup old files: {e}")


# Test function
if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python transcriber.py <video_url>")
        sys.exit(1)
    
    video_url = sys.argv[1]
    
    print(f"\nTranscribing video from: {video_url}\n")
    
    transcriber = VideoTranscriber(model_name='base')
    
    try:
        transcription = transcriber.transcribe_video(video_url)
        print("\n=== Transcription ===")
        print(transcription)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

