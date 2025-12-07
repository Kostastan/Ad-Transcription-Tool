import logging
import time
import re
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

logger = logging.getLogger(__name__)


class MetaAdsScraper:
    """Scraper for Meta Ads Library using Playwright."""
    
    def __init__(self, headless=True):
        """
        Initialize the scraper.
        
        Args:
            headless: Whether to run browser in headless mode
        """
        self.headless = headless
        self.playwright = None
        self.browser = None
    
    def __enter__(self):
        """Context manager entry."""
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(headless=self.headless)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
    
    def scrape_ad(self, url):
        """
        Scrape a Meta ad from the Ads Library.
        
        Args:
            url: Meta Ads Library URL
            
        Returns:
            Dictionary containing ad data or None if scraping failed
        """
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=self.headless)
                context = browser.new_context(
                    viewport={'width': 1920, 'height': 1080},
                    user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
                )
                page = context.new_page()
                
                logger.info(f"Navigating to: {url}")
                page.goto(url, wait_until='networkidle', timeout=60000)
                
                # Wait for content to load
                time.sleep(3)
                
                # Extract ad data
                ad_data = {
                    'video_url': None,
                    'ad_copy': '',
                    'run_duration': 'Unknown',
                    'page_name': 'Unknown',
                    'platform': 'Unknown'
                }
                
                # Extract page name
                try:
                    page_name_element = page.query_selector('h1, [role="heading"]')
                    if page_name_element:
                        ad_data['page_name'] = page_name_element.inner_text().strip()
                        logger.info(f"Found page name: {ad_data['page_name']}")
                except Exception as e:
                    logger.warning(f"Could not extract page name: {e}")
                
                # Extract ad copy/description
                try:
                    # Look for common text containers in Meta ads
                    text_selectors = [
                        'div[class*="ad-creative"] div[dir="auto"]',
                        'div[class*="text"] div[dir="auto"]',
                        'div[data-testid*="text"]',
                        'div[class*="userContent"]',
                        '[class*="_4ik4"] [dir="auto"]',
                        'div[class*="creative"] span',
                    ]
                    
                    ad_copy_parts = []
                    for selector in text_selectors:
                        elements = page.query_selector_all(selector)
                        for el in elements:
                            text = el.inner_text().strip()
                            if text and len(text) > 10 and text not in ad_copy_parts:
                                ad_copy_parts.append(text)
                    
                    if ad_copy_parts:
                        ad_data['ad_copy'] = '\n\n'.join(ad_copy_parts)
                        logger.info(f"Found ad copy: {len(ad_data['ad_copy'])} characters")
                    else:
                        # Fallback: get all text content from the main content area
                        main_content = page.query_selector('[role="main"], main, #content')
                        if main_content:
                            ad_data['ad_copy'] = main_content.inner_text().strip()
                            logger.info(f"Found ad copy (fallback): {len(ad_data['ad_copy'])} characters")
                
                except Exception as e:
                    logger.warning(f"Could not extract ad copy: {e}")
                
                # Extract run duration/dates
                try:
                    # Look for date-related text
                    date_patterns = [
                        r'Started running on (.+?)(?:\.|$)',
                        r'Running since (.+?)(?:\.|$)',
                        r'(\d+\s+(?:day|week|month|year)s?)',
                        r'([A-Z][a-z]+\s+\d+,\s+\d{4})',
                    ]
                    
                    page_text = page.content()
                    for pattern in date_patterns:
                        match = re.search(pattern, page_text, re.IGNORECASE)
                        if match:
                            ad_data['run_duration'] = match.group(1).strip()
                            logger.info(f"Found run duration: {ad_data['run_duration']}")
                            break
                    
                    # Alternative: look for specific elements
                    date_elements = page.query_selector_all('div:has-text("Started"), div:has-text("running")')
                    for el in date_elements:
                        text = el.inner_text().strip()
                        if 'running' in text.lower() or 'started' in text.lower():
                            ad_data['run_duration'] = text
                            logger.info(f"Found run duration (element): {ad_data['run_duration']}")
                            break
                
                except Exception as e:
                    logger.warning(f"Could not extract run duration: {e}")
                
                # Extract platform information
                try:
                    platform_elements = page.query_selector_all('div:has-text("Facebook"), div:has-text("Instagram")')
                    platforms = []
                    for el in platform_elements:
                        text = el.inner_text().strip()
                        if 'Facebook' in text:
                            platforms.append('Facebook')
                        if 'Instagram' in text:
                            platforms.append('Instagram')
                    
                    if platforms:
                        ad_data['platform'] = ', '.join(set(platforms))
                        logger.info(f"Found platforms: {ad_data['platform']}")
                
                except Exception as e:
                    logger.warning(f"Could not extract platform: {e}")
                
                # Extract video URL
                try:
                    # Look for video elements
                    video_element = page.query_selector('video source, video')
                    
                    if video_element:
                        # Try to get source URL
                        src = video_element.get_attribute('src')
                        if src:
                            ad_data['video_url'] = src
                            logger.info(f"Found video URL: {src[:100]}...")
                        else:
                            # Check for source child elements
                            source = page.query_selector('video source')
                            if source:
                                src = source.get_attribute('src')
                                if src:
                                    ad_data['video_url'] = src
                                    logger.info(f"Found video URL (source): {src[:100]}...")
                    
                    # Alternative: intercept network requests for video
                    if not ad_data['video_url']:
                        # Look in page content for video URLs
                        content = page.content()
                        video_url_patterns = [
                            r'https://[^"\']+\.mp4[^"\']*',
                            r'https://video[^"\']+fbcdn[^"\']+',
                        ]
                        
                        for pattern in video_url_patterns:
                            matches = re.findall(pattern, content)
                            if matches:
                                ad_data['video_url'] = matches[0]
                                logger.info(f"Found video URL (regex): {ad_data['video_url'][:100]}...")
                                break
                
                except Exception as e:
                    logger.warning(f"Could not extract video URL: {e}")
                
                browser.close()
                
                return ad_data
                
        except PlaywrightTimeoutError:
            logger.error("Timeout while loading page")
            return None
        except Exception as e:
            logger.error(f"Error scraping ad: {str(e)}", exc_info=True)
            return None


# Test function
if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python scraper.py <meta_ads_library_url>")
        sys.exit(1)
    
    url = sys.argv[1]
    scraper = MetaAdsScraper(headless=False)
    
    print(f"\nScraping ad from: {url}\n")
    ad_data = scraper.scrape_ad(url)
    
    if ad_data:
        print("\n=== Ad Data ===")
        print(f"Page Name: {ad_data['page_name']}")
        print(f"Platform: {ad_data['platform']}")
        print(f"Run Duration: {ad_data['run_duration']}")
        print(f"\nAd Copy:\n{ad_data['ad_copy'][:500]}...")
        print(f"\nVideo URL: {ad_data['video_url']}")
    else:
        print("Failed to scrape ad data")

