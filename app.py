import os
import logging
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from scraper import MetaAdsScraper
from transcriber import VideoTranscriber

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max

# Enable CORS for all routes (allows frontend on different domain)
CORS(app, resources={
    r"/*": {
        "origins": ["*"],  # In production, specify your Vercel domain
        "methods": ["GET", "POST", "OPTIONS"],
        "allow_headers": ["Content-Type"]
    }
})

# Initialize scraper and transcriber
scraper = MetaAdsScraper()
transcriber = VideoTranscriber(model_name=os.getenv('WHISPER_MODEL', 'base'))


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/transcribe', methods=['POST'])
def transcribe():
    """
    Main endpoint to transcribe a Meta ad.
    Expects JSON with 'url' field containing Meta Ads Library URL.
    """
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({
                'success': False,
                'error': 'No URL provided. Please provide a Meta Ads Library URL.'
            }), 400
        
        url = data['url'].strip()
        
        # Validate URL
        if not url.startswith('https://www.facebook.com/ads/library'):
            return jsonify({
                'success': False,
                'error': 'Invalid URL. Please provide a valid Meta Ads Library URL (https://www.facebook.com/ads/library/...)'
            }), 400
        
        logger.info(f"Processing URL: {url}")
        
        # Step 1: Scrape the ad
        logger.info("Step 1: Scraping ad data...")
        ad_data = scraper.scrape_ad(url)
        
        if not ad_data:
            return jsonify({
                'success': False,
                'error': 'Failed to scrape ad data. The ad might not exist or the page structure has changed.'
            }), 500
        
        logger.info(f"Scraped ad data: {ad_data.get('ad_copy', '')[:100]}...")
        
        # Step 2: Download and transcribe video (if exists)
        transcription = None
        if ad_data.get('video_url'):
            logger.info("Step 2: Downloading and transcribing video...")
            try:
                transcription = transcriber.transcribe_video(ad_data['video_url'])
                logger.info(f"Transcription completed: {len(transcription)} characters")
            except Exception as e:
                logger.error(f"Transcription error: {str(e)}")
                # Continue without transcription
                transcription = f"[Transcription failed: {str(e)}]"
        else:
            logger.info("No video found in this ad")
            transcription = "[No video found in this ad]"
        
        # Step 3: Prepare response
        response_data = {
            'success': True,
            'data': {
                'transcription': transcription,
                'ad_copy': ad_data.get('ad_copy', 'No ad copy found'),
                'run_duration': ad_data.get('run_duration', 'Unknown'),
                'ad_url': url,
                'page_name': ad_data.get('page_name', 'Unknown'),
                'platform': ad_data.get('platform', 'Unknown')
            }
        }
        
        logger.info("Successfully completed transcription request")
        return jsonify(response_data), 200
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}", exc_info=True)
        return jsonify({
            'success': False,
            'error': f'An unexpected error occurred: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'whisper_model': os.getenv('WHISPER_MODEL', 'base')
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'success': False, 'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    logger.error(f"Internal error: {str(error)}")
    return jsonify({'success': False, 'error': 'Internal server error'}), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting Meta Ads Transcription Tool on port {port}")
    logger.info(f"Whisper model: {os.getenv('WHISPER_MODEL', 'base')}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)

