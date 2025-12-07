"""
Test script to verify the Meta Ads Transcription Tool setup and functionality.
"""

import os
import sys
from pathlib import Path


def test_file_structure():
    """Test that all required files exist."""
    print("Testing file structure...")
    
    required_files = [
        'app.py',
        'scraper.py',
        'transcriber.py',
        'requirements.txt',
        'README.md',
        'setup.sh',
        'templates/index.html',
        'static/style.css',
        'static/script.js',
    ]
    
    required_dirs = [
        'templates',
        'static',
        'downloads',
    ]
    
    all_good = True
    
    # Check files
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} - MISSING")
            all_good = False
    
    # Check directories
    for dir_path in required_dirs:
        if os.path.isdir(dir_path):
            print(f"  ✓ {dir_path}/")
        else:
            print(f"  ✗ {dir_path}/ - MISSING")
            all_good = False
    
    return all_good


def test_imports():
    """Test that all modules can be imported."""
    print("\nTesting imports...")
    
    modules = {
        'flask': 'Flask',
        'playwright': 'Playwright',
        'whisper': 'Whisper',
        'requests': 'requests',
        'dotenv': 'python-dotenv',
    }
    
    all_good = True
    
    for module, package_name in modules.items():
        try:
            __import__(module)
            print(f"  ✓ {package_name}")
        except ImportError:
            print(f"  ✗ {package_name} - NOT INSTALLED")
            all_good = False
    
    return all_good


def test_ffmpeg():
    """Test that ffmpeg is installed."""
    print("\nTesting ffmpeg...")
    
    import subprocess
    
    try:
        result = subprocess.run(
            ['ffmpeg', '-version'],
            capture_output=True,
            timeout=5
        )
        if result.returncode == 0:
            print("  ✓ ffmpeg is installed")
            return True
        else:
            print("  ✗ ffmpeg error")
            return False
    except FileNotFoundError:
        print("  ✗ ffmpeg is NOT installed")
        print("    Install with: brew install ffmpeg (macOS)")
        return False
    except Exception as e:
        print(f"  ✗ ffmpeg test failed: {e}")
        return False


def test_yt_dlp():
    """Test that yt-dlp is installed."""
    print("\nTesting yt-dlp...")
    
    import subprocess
    
    try:
        result = subprocess.run(
            ['yt-dlp', '--version'],
            capture_output=True,
            timeout=5
        )
        if result.returncode == 0:
            print("  ✓ yt-dlp is installed")
            return True
        else:
            print("  ⚠ yt-dlp not found (optional but recommended)")
            return True  # Not critical
    except FileNotFoundError:
        print("  ⚠ yt-dlp not found (optional but recommended)")
        return True  # Not critical
    except Exception as e:
        print(f"  ⚠ yt-dlp test failed: {e}")
        return True  # Not critical


def test_playwright_browsers():
    """Test that Playwright browsers are installed."""
    print("\nTesting Playwright browsers...")
    
    try:
        from playwright.sync_api import sync_playwright
        
        with sync_playwright() as p:
            try:
                browser = p.chromium.launch(headless=True)
                browser.close()
                print("  ✓ Chromium browser is installed")
                return True
            except Exception as e:
                print(f"  ✗ Chromium browser not found")
                print("    Install with: playwright install chromium")
                return False
    except Exception as e:
        print(f"  ✗ Playwright test failed: {e}")
        return False


def test_whisper_model():
    """Test that Whisper can load."""
    print("\nTesting Whisper model...")
    
    try:
        import whisper
        print("  ✓ Whisper module loaded")
        print("  Note: Whisper will download model on first use (~140MB for base)")
        return True
    except Exception as e:
        print(f"  ✗ Whisper test failed: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("Meta Ads Transcription Tool - System Test")
    print("=" * 60)
    print()
    
    results = []
    
    results.append(("File Structure", test_file_structure()))
    results.append(("Python Imports", test_imports()))
    results.append(("ffmpeg", test_ffmpeg()))
    results.append(("yt-dlp", test_yt_dlp()))
    results.append(("Playwright Browsers", test_playwright_browsers()))
    results.append(("Whisper", test_whisper_model()))
    
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    for test_name, passed in results:
        status = "✓ PASSED" if passed else "✗ FAILED"
        print(f"  {test_name}: {status}")
    
    all_passed = all(result[1] for result in results)
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All tests passed! You're ready to run the app.")
        print("\nTo start the application:")
        print("  python app.py")
        print("\nThen open: http://localhost:5000")
    else:
        print("✗ Some tests failed. Please fix the issues above.")
        return 1
    
    print("=" * 60)
    return 0


if __name__ == '__main__':
    sys.exit(main())

