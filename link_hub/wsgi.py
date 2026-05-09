"""
WSGI config for LinkHub project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'link_hub.settings')

application = get_wsgi_application()
