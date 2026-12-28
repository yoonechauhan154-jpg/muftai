"""Global configuration for MuftAI site generator."""
import os
from datetime import datetime, timezone

BASE_URL = 'https://muftai.pages.dev'
SITE_NAME = 'MuftAI'
SITE_TAGLINE = 'Discover the best free AI tools for video, image, text, audio, code, and open models.'
SITE_DESCRIPTION = 'MuftAI is a curated directory of 27+ free AI tools with guides, comparisons, and reviews for creators, developers, and teams in 2026.'
SITE_AUTHOR = 'MuftAI Editorial Team'
SITE_LANGUAGE = 'en'
THEME_COLOR = '#0f172a'
OG_IMAGE_PATH = 'images/fable5-og.png'
OG_IMAGE_WIDTH = '1200'
OG_IMAGE_HEIGHT = '630'

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = BASE_DIR
ASSETS_DIR = os.path.join(ROOT_DIR, 'assets')
TOOLS_DIR = os.path.join(ROOT_DIR, 'tools')
PAGES_DIR = os.path.join(ROOT_DIR, 'pages')
BLOG_DIR = os.path.join(PAGES_DIR, 'blog')

NOW = datetime(2026, 7, 28, tzinfo=timezone.utc)
ISO_DATE = NOW.strftime('%Y-%m-%dT%H:%M:%S+00:00')
DISPLAY_DATE = NOW.strftime('%B %d, %Y')
UPDATED_MONTH = NOW.strftime('%B %Y')

# Global page registry
ALL_PAGES = []
