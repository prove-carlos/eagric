#!/usr/bin/env python3
"""
E-AGRICULTURE SYSTEM FOR YOUTH EMPOWERMENT IN FARMING
Luweero District, Uganda
Complete Single-File Django Project Generator
"""

import os
import sys
import django
import webbrowser
import subprocess
from pathlib import Path
from datetime import datetime, date, timedelta

# ===========================================================
# CONFIGURATION - Change these if needed
# ===========================================================

PROJECT_NAME = "eagri_system"
PORT = 8000
CREATE_SUPERUSER = True
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"
ADMIN_EMAIL = "admin@eagri.ug"
LOAD_SAMPLE_DATA = True

# ===========================================================
# SUCCESS MESSAGE
# ===========================================================

SETUP_COMPLETE_MESSAGE = f"""
╔══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║     ✅ E-AGRICULTURE SYSTEM SUCCESSFULLY SETUP!                 ║
║                                                                  ║
║     📊 Project: {PROJECT_NAME}                                       
║     🌍 Location: Luweero District, Uganda                        ║
║     👥 Youth Empowerment in Farming                             ║
║                                                                  ║
║     🚀 Server: http://127.0.0.1:{PORT}                                 
║     👑 Admin: http://127.0.0.1:{PORT}/admin                           
║     📚 API Docs: http://127.0.0.1:{PORT}/swagger/                     
║                                                                  ║
║     🔑 Admin Login:                                             ║
║        Username: {ADMIN_USERNAME}                                         
║        Password: {ADMIN_PASSWORD}                                        
║                                                                  ║
║     📱 Features:                                                ║
║        • Farm Management                                        ║
║        • Digital Marketplace                                    ║
║        • Training Center                                        ║
║        • Weather Alerts                                         ║
║        • Mobile API Ready                                       ║
║                                                                  ║
║     🌱 Empowering Uganda's Youth Farmers!                      ║
║                                                                  ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ===========================================================
# STEP 1: CREATE PROJECT STRUCTURE
# ===========================================================

BASE_DIR = Path(__file__).resolve().parent / PROJECT_NAME

def create_project_structure():
    """Create all necessary directories and files"""
    print("\n📁 Creating project structure...")
    
    directories = [
        PROJECT_NAME,
        f"{PROJECT_NAME}/eagri",
        f"{PROJECT_NAME}/core",
        f"{PROJECT_NAME}/core/migrations",
        f"{PROJECT_NAME}/core/management",
        f"{PROJECT_NAME}/core/management/commands",
        f"{PROJECT_NAME}/templates",
        f"{PROJECT_NAME}/templates/account",
        f"{PROJECT_NAME}/static",
        f"{PROJECT_NAME}/static/css",
        f"{PROJECT_NAME}/static/js",
        f"{PROJECT_NAME}/static/images",
        f"{PROJECT_NAME}/media",
        f"{PROJECT_NAME}/media/crops",
        f"{PROJECT_NAME}/media/listings",
        f"{PROJECT_NAME}/media/activity_images",
        f"{PROJECT_NAME}/media/harvests",
        f"{PROJECT_NAME}/media/profiles",
        f"{PROJECT_NAME}/media/advisory",
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"  ✅ Created: {directory}")
    
    # Create __init__.py files
    Path(f"{PROJECT_NAME}/core/__init__.py").touch()
    Path(f"{PROJECT_NAME}/core/migrations/__init__.py").touch()
    Path(f"{PROJECT_NAME}/core/management/__init__.py").touch()
    Path(f"{PROJECT_NAME}/core/management/commands/__init__.py").touch()
    Path(f"{PROJECT_NAME}/eagri/__init__.py").touch()
    
    return True

# ===========================================================
# STEP 2: CREATE REQUIREMENTS.TXT
# ===========================================================

def create_requirements():
    """Create requirements.txt with all dependencies"""
    content = """Django==4.2.7
djangorestframework==3.14.0
django-cors-headers==4.3.1
django-filter==23.3
djangorestframework-simplejwt==5.3.0
drf-yasg==1.21.7
Pillow==10.1.0
django-crispy-forms==2.1
crispy-bootstrap5==0.7
django-widget-tweaks==1.5.0
whitenoise==6.6.0
"""
    with open(f"{PROJECT_NAME}/requirements.txt", 'w') as f:
        f.write(content)
    print("  ✅ Created: requirements.txt")
    return True

# ===========================================================
# STEP 3: CREATE .ENV FILE
# ===========================================================

def create_env_file():
    """Create environment variables file"""
    content = f"""# Django Settings
SECRET_KEY=django-insecure-eagri-youth-empowerment-luweero-2024-{os.urandom(5).hex()}
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_ENGINE=django.db.backends.sqlite3
DB_NAME=db.sqlite3

# Admin
ADMIN_USERNAME={ADMIN_USERNAME}
ADMIN_EMAIL={ADMIN_EMAIL}
ADMIN_PASSWORD={ADMIN_PASSWORD}

# Time Zone
TIME_ZONE=Africa/Kampala
"""
    with open(f"{PROJECT_NAME}/.env", 'w') as f:
        f.write(content)
    print("  ✅ Created: .env")
    return True

# ===========================================================
# STEP 4: CREATE MANAGE.PY
# ===========================================================

def create_manage_py():
    """Create manage.py"""
    content = f"""#!/usr/bin/env python
\"\"\"Django's command-line utility for administrative tasks.\"\"\"
import os
import sys


def main():
    \"\"\"Run administrative tasks.\"\"\"
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eagri.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed?\\n"
            "Did you forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
"""
    with open(f"{PROJECT_NAME}/manage.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: manage.py")
    return True

# ===========================================================
# STEP 5: CREATE DJANGO SETTINGS
# ===========================================================

def create_settings():
    """Complete Django settings with all configurations"""
    content = f"""\"\"\"
Django settings for E-Agriculture System
Youth Empowerment in Farming - Luweero District, Uganda
\"\"\"

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-eagri-youth-empowerment-luweero-2024'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '*']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.humanize',
    
    # Third party
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'django_filters',
    'drf_yasg',
    'crispy_forms',
    'crispy_bootstrap5',
    'widget_tweaks',
    
    # Local
    'core',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'eagri.urls'

TEMPLATES = [
    {{
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {{
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        }},
    }},
]

WSGI_APPLICATION = 'eagri.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {{
    'default': {{
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }}
}


# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {{
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    }},
    {{
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    }},
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Kampala'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Crispy Forms
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# Django REST Framework
REST_FRAMEWORK = {{
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20,
}}

# JWT Settings
from datetime import timedelta
SIMPLE_JWT = {{
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=30),
    'ROTATE_REFRESH_TOKENS': False,
    'BLACKLIST_AFTER_ROTATION': False,
}}

# CORS
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True

# Login URLs
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'index'
"""
    with open(f"{PROJECT_NAME}/eagri/settings.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: eagri/settings.py")
    return True

# ===========================================================
# STEP 6: CREATE URLS
# ===========================================================

def create_main_urls():
    """Main URL configuration"""
    content = f"""\"\"\"
Main URL Configuration for E-Agriculture System
\"\"\"
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

# API Documentation
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="E-Agriculture API",
        default_version='v1',
        description="Youth Empowerment in Farming - Luweero District",
        contact=openapi.Contact(email="info@eagri.ug"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

def redirect_to_home(request):
    return redirect('index')

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),
    
    # Core App
    path('', include('core.urls')),
    
    # API
    path('api/', include('core.api_urls')),
    
    # API Documentation
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
"""
    with open(f"{PROJECT_NAME}/eagri/urls.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: eagri/urls.py")
    return True

# ===========================================================
# STEP 7: CREATE WSGI/ASGI
# ===========================================================

def create_wsgi():
    """WSGI configuration"""
    content = """\"\"\"
WSGI config for eagri project.
\"\"\"

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eagri.settings')
application = get_wsgi_application()
"""
    with open(f"{PROJECT_NAME}/eagri/wsgi.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: eagri/wsgi.py")
    return True

def create_asgi():
    """ASGI configuration"""
    content = """\"\"\"
ASGI config for eagri project.
\"\"\"

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eagri.settings')
application = get_asgi_application()
"""
    with open(f"{PROJECT_NAME}/eagri/asgi.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: eagri/asgi.py")
    return True

# ===========================================================
# STEP 8: CREATE CORE MODELS
# ===========================================================

def create_models():
    """Complete Django models for the entire system"""
    content = f"""\"\"\"
Complete Database Models for E-Agriculture System
Youth Empowerment in Farming - Luweero District, Uganda
\"\"\"

from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from datetime import date
import uuid

# ==================== LOCATION MODELS ====================

class District(models.Model):
    \"\"\"Uganda Districts\"\"\"
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    region = models.CharField(max_length=50)
    
    class Meta:
        ordering = ['name']
        verbose_name = 'District'
        verbose_name_plural = 'Districts'
    
    def __str__(self):
        return self.name

class SubCounty(models.Model):
    \"\"\"Sub-counties within districts\"\"\"
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='subcounties')
    name = models.CharField(max_length=100)
    
    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Sub counties'
    
    def __str__(self):
        return f"{{self.name}}, {{self.district.name}}"

class Village(models.Model):
    \"\"\"Villages (lowest administrative unit)\"\"\"
    subcounty = models.ForeignKey(SubCounty, on_delete=models.CASCADE, related_name='villages')
    name = models.CharField(max_length=100)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{{self.name}}, {{self.subcounty.name}}"

# ==================== USER PROFILES ====================

class YouthFarmerProfile(models.Model):
    \"\"\"Extended profile for youth farmers (18-35 years)\"\"\"
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    EDUCATION_CHOICES = [
        ('NONE', 'No Formal Education'),
        ('PRIMARY', 'Primary'),
        ('OLEVEL', 'O-Level'),
        ('ALEVEL', 'A-Level'),
        ('DIPLOMA', 'Diploma'),
        ('DEGREE', "Bachelor's Degree"),
        ('MASTERS', "Master's Degree"),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='farmer_profile')
    farmer_id = models.CharField(max_length=20, unique=True, editable=False)
    phone = models.CharField(max_length=15, unique=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    education_level = models.CharField(max_length=20, choices=EDUCATION_CHOICES, default='NONE')
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True, blank=True)
    total_farm_size = models.DecimalField(max_digits=6, decimal_places=2, default=0.0, validators=[MinValueValidator(0)])
    years_farming = models.IntegerField(default=0)
    primary_activity = models.CharField(max_length=100, blank=True)
    registration_date = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
    profile_picture = models.ImageField(upload_to='profiles/', null=True, blank=True)
    
    class Meta:
        ordering = ['-registration_date']
        verbose_name = 'Youth Farmer Profile'
    
    def save(self, *args, **kwargs):
        if not self.farmer_id:
            self.farmer_id = f"FARMER-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{{self.user.get_full_name()|default:self.user.username}} - {{self.farmer_id}}"
    
    @property
    def age(self):
        today = date.today()
        born = self.date_of_birth
        return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

# ==================== FARM MANAGEMENT ====================

class FarmPlot(models.Model):
    \"\"\"Individual farm plots\"\"\"
    SOIL_TYPE_CHOICES = [
        ('LOAM', 'Loam'),
        ('CLAY', 'Clay'),
        ('SANDY', 'Sandy'),
        ('SILT', 'Silt'),
        ('PEAT', 'Peat'),
        ('CHALK', 'Chalk'),
    ]
    
    farmer = models.ForeignKey(YouthFarmerProfile, on_delete=models.CASCADE, related_name='plots')
    plot_name = models.CharField(max_length=100)
    size_acres = models.DecimalField(max_digits=6, decimal_places=2, validators=[MinValueValidator(0)])
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True, blank=True)
    soil_type = models.CharField(max_length=20, choices=SOIL_TYPE_CHOICES, blank=True)
    is_active = models.BooleanField(default=True)
    date_added = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date_added']
    
    def __str__(self):
        return f"{{self.plot_name}} ({{self.size_acres}} acres)"

class CropType(models.Model):
    \"\"\"Types of crops grown\"\"\"
    CATEGORY_CHOICES = [
        ('CEREAL', 'Cereal'),
        ('LEGUME', 'Legume'),
        ('VEGETABLE', 'Vegetable'),
        ('FRUIT', 'Fruit'),
        ('ROOT', 'Root/Tuber'),
        ('CASH', 'Cash Crop'),
        ('HERB', 'Herb/Spice'),
    ]
    
    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    local_names = models.CharField(max_length=300, blank=True)
    growing_season_days = models.IntegerField(default=90)
    image = models.ImageField(upload_to='crops/', null=True, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name

class CropVariety(models.Model):
    \"\"\"Specific varieties of crops\"\"\"
    crop_type = models.ForeignKey(CropType, on_delete=models.CASCADE, related_name='varieties')
    variety_name = models.CharField(max_length=100)
    maturity_days = models.IntegerField(validators=[MinValueValidator(30)])
    yield_potential = models.CharField(max_length=100, blank=True)
    
    class Meta:
        ordering = ['crop_type__name', 'variety_name']
        verbose_name_plural = 'Crop varieties'
    
    def __str__(self):
        return f"{{self.crop_type.name}} - {{self.variety_name}}"

class FarmingActivity(models.Model):
    \"\"\"Record of farming activities\"\"\"
    ACTIVITY_TYPES = [
        ('LAND_PREP', 'Land Preparation'),
        ('PLANTING', 'Planting'),
        ('WEEDING', 'Weeding'),
        ('FERTILIZING', 'Fertilizer Application'),
        ('PEST_CONTROL', 'Pest Control'),
        ('IRRIGATION', 'Irrigation'),
        ('HARVESTING', 'Harvesting'),
        ('OTHER', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('PLANNED', 'Planned'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    farmer = models.ForeignKey(YouthFarmerProfile, on_delete=models.CASCADE, related_name='activities')
    plot = models.ForeignKey(FarmPlot, on_delete=models.CASCADE, related_name='activities')
    crop_variety = models.ForeignKey(CropVariety, on_delete=models.SET_NULL, null=True, blank=True)
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    activity_date = models.DateField()
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='COMPLETED')
    labor_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    material_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    image = models.ImageField(upload_to='activity_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-activity_date']
        verbose_name_plural = 'Farming activities'
    
    @property
    def total_cost(self):
        return self.labor_cost + self.material_cost
    
    def __str__(self):
        return f"{{self.get_activity_type_display()}} - {{self.plot.plot_name}} - {{self.activity_date}}"

class HarvestRecord(models.Model):
    \"\"\"Records of harvests\"\"\"
    plot = models.ForeignKey(FarmPlot, on_delete=models.CASCADE, related_name='harvests')
    crop_variety = models.ForeignKey(CropVariety, on_delete=models.CASCADE)
    harvest_date = models.DateField()
    quantity_kg = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    grade_a = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    grade_b = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    grade_c = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    damaged = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    harvest_image = models.ImageField(upload_to='harvests/', null=True, blank=True)
    recorded_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-harvest_date']
        verbose_name = 'Harvest record'
    
    @property
    def total_usable(self):
        return self.grade_a + self.grade_b + self.grade_c
    
    def __str__(self):
        return f"Harvest - {{self.crop_variety}} - {{self.harvest_date}} ({{self.total_usable}}kg)"

# ==================== MARKETPLACE ====================

class ProduceListing(models.Model):
    \"\"\"Market listings for produce\"\"\"
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('SOLD', 'Sold'),
        ('EXPIRED', 'Expired'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    GRADE_CHOICES = [
        ('A', 'Grade A - Premium'),
        ('B', 'Grade B - Standard'),
        ('C', 'Grade C - Economy'),
    ]
    
    farmer = models.ForeignKey(YouthFarmerProfile, on_delete=models.CASCADE, related_name='listings')
    harvest = models.ForeignKey(HarvestRecord, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=200)
    quantity_kg = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    price_per_kg = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    location = models.CharField(max_length=200)
    grade = models.CharField(max_length=1, choices=GRADE_CHOICES, default='B')
    organic_certified = models.BooleanField(default=False)
    delivery_available = models.BooleanField(default=False)
    image = models.ImageField(upload_to='listings/', null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    listed_date = models.DateTimeField(auto_now_add=True)
    expiry_date = models.DateTimeField()
    view_count = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-listed_date']
    
    @property
    def total_value(self):
        return self.quantity_kg * self.price_per_kg
    
    @property
    def is_active(self):
        return self.status == 'ACTIVE' and timezone.now() < self.expiry_date
    
    def save(self, *args, **kwargs):
        if not self.expiry_date:
            self.expiry_date = timezone.now() + timedelta(days=30)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{{self.title}} - UGX {{self.price_per_kg}}/kg"

class MarketInquiry(models.Model):
    \"\"\"Buyer inquiries for listings\"\"\"
    listing = models.ForeignKey(ProduceListing, on_delete=models.CASCADE, related_name='inquiries')
    buyer_name = models.CharField(max_length=100)
    buyer_phone = models.CharField(max_length=15)
    buyer_email = models.EmailField(blank=True)
    message = models.TextField()
    desired_quantity = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    inquiry_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-inquiry_date']
        verbose_name_plural = 'Market inquiries'
    
    def __str__(self):
        return f"Inquiry: {{self.buyer_name}} - {{self.listing.title}}"

# ==================== LEARNING CENTER ====================

class AdvisoryContent(models.Model):
    \"\"\"Training and advisory content\"\"\"
    CONTENT_TYPES = [
        ('ARTICLE', 'Article'),
        ('VIDEO', 'Video'),
        ('PDF', 'PDF'),
        ('TUTORIAL', 'Tutorial'),
    ]
    
    TOPICS = [
        ('CROP_PROD', 'Crop Production'),
        ('SOIL', 'Soil Management'),
        ('PEST', 'Pest Control'),
        ('MARKET', 'Marketing'),
        ('FINANCE', 'Agricultural Finance'),
        ('IRRIGATION', 'Irrigation'),
        ('LIVESTOCK', 'Livestock'),
        ('ORGANIC', 'Organic Farming'),
    ]
    
    title = models.CharField(max_length=200)
    content_type = models.CharField(max_length=20, choices=CONTENT_TYPES)
    topic = models.CharField(max_length=20, choices=TOPICS)
    summary = models.TextField()
    content = models.TextField()
    image = models.ImageField(upload_to='advisory/', null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    publish_date = models.DateTimeField(auto_now_add=True)
    view_count = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-publish_date']
        verbose_name = 'Advisory content'
    
    def __str__(self):
        return self.title

# ==================== WEATHER ALERTS ====================

class WeatherAlert(models.Model):
    \"\"\"Weather alerts for farmers\"\"\"
    SEVERITY = [
        ('LOW', 'Low'),
        ('MODERATE', 'Moderate'),
        ('HIGH', 'High'),
        ('SEVERE', 'Severe'),
    ]
    
    ALERT_TYPES = [
        ('RAINFALL', 'Heavy Rainfall'),
        ('DROUGHT', 'Drought'),
        ('STORM', 'Storm'),
        ('FLOOD', 'Flood'),
        ('HAIL', 'Hail'),
        ('FROST', 'Frost'),
    ]
    
    title = models.CharField(max_length=200)
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    severity = models.CharField(max_length=20, choices=SEVERITY)
    districts = models.ManyToManyField(District)
    description = models.TextField()
    recommended_actions = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-start_date']
    
    def __str__(self):
        return f"{{self.title}} - {{self.get_severity_display()}}"

# ==================== NOTIFICATIONS ====================

class Notification(models.Model):
    \"\"\"User notifications\"\"\"
    NOTIFICATION_TYPES = [
        ('MARKET', 'Market'),
        ('WEATHER', 'Weather'),
        ('SYSTEM', 'System'),
        ('ACTIVITY', 'Activity'),
        ('TRAINING', 'Training'),
    ]
    
    farmer = models.ForeignKey(YouthFarmerProfile, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{{self.title}} - {{self.farmer.user.get_full_name()}}"
"""
    with open(f"{PROJECT_NAME}/core/models.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/models.py")
    return True

# ===========================================================
# STEP 9: CREATE ADMIN.PY
# ===========================================================

def create_admin():
    """Django admin configuration"""
    content = f"""\"\"\"
Django Admin Configuration for E-Agriculture System
\"\"\"
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from .models import *

# Custom User Admin with Profile Inline
class YouthFarmerProfileInline(admin.StackedInline):
    model = YouthFarmerProfile
    can_delete = False
    verbose_name_plural = 'Farmer Profile'
    fieldsets = (
        ('Personal Information', {{
            'fields': ('farmer_id', 'phone', 'gender', 'date_of_birth', 'education_level')
        }}),
        ('Farming Information', {{
            'fields': ('village', 'total_farm_size', 'years_farming', 'primary_activity', 'is_verified')
        }}),
        ('Media', {{
            'fields': ('profile_picture',)
        }}),
    )
    readonly_fields = ('farmer_id', 'registration_date')

class CustomUserAdmin(UserAdmin):
    inlines = (YouthFarmerProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'groups')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('-date_joined',)

# Unregister default User admin and register custom
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Location Models
@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'region')
    search_fields = ('name', 'code')
    list_filter = ('region',)

@admin.register(SubCounty)
class SubCountyAdmin(admin.ModelAdmin):
    list_display = ('name', 'district')
    list_filter = ('district',)
    search_fields = ('name', 'district__name')

@admin.register(Village)
class VillageAdmin(admin.ModelAdmin):
    list_display = ('name', 'subcounty')
    list_filter = ('subcounty__district',)
    search_fields = ('name', 'subcounty__name')

# Farmer Profile Admin
@admin.register(YouthFarmerProfile)
class YouthFarmerProfileAdmin(admin.ModelAdmin):
    list_display = ('farmer_id', 'user', 'phone', 'village', 'age', 'is_verified')
    list_filter = ('is_verified', 'gender', 'education_level', 'registration_date')
    search_fields = ('farmer_id', 'user__username', 'user__first_name', 'user__last_name', 'phone')
    readonly_fields = ('farmer_id', 'registration_date')
    fieldsets = (
        ('User Information', {{
            'fields': ('user', 'farmer_id')
        }}),
        ('Personal Details', {{
            'fields': ('phone', 'gender', 'date_of_birth', 'education_level', 'profile_picture')
        }}),
        ('Farming Details', {{
            'fields': ('village', 'total_farm_size', 'years_farming', 'primary_activity')
        }}),
        ('Status', {{
            'fields': ('is_verified', 'registration_date')
        }}),
    )

# Farm Management
@admin.register(FarmPlot)
class FarmPlotAdmin(admin.ModelAdmin):
    list_display = ('plot_name', 'farmer', 'size_acres', 'village', 'soil_type', 'is_active')
    list_filter = ('is_active', 'soil_type', 'date_added')
    search_fields = ('plot_name', 'farmer__user__username')
    date_hierarchy = 'date_added'

@admin.register(CropType)
class CropTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'growing_season_days', 'display_image')
    list_filter = ('category',)
    search_fields = ('name', 'local_names')
    
    def display_image(self, obj):
        if obj.image:
            return format_html('<img src="{{}}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return "No image"
    display_image.short_description = 'Image'

@admin.register(CropVariety)
class CropVarietyAdmin(admin.ModelAdmin):
    list_display = ('variety_name', 'crop_type', 'maturity_days', 'yield_potential')
    list_filter = ('crop_type',)
    search_fields = ('variety_name', 'crop_type__name')

@admin.register(FarmingActivity)
class FarmingActivityAdmin(admin.ModelAdmin):
    list_display = ('activity_type', 'farmer', 'plot', 'activity_date', 'status', 'total_cost')
    list_filter = ('activity_type', 'status', 'activity_date')
    search_fields = ('farmer__user__username', 'plot__plot_name', 'description')
    date_hierarchy = 'activity_date'
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {{
            'fields': ('farmer', 'plot', 'crop_variety', 'activity_type')
        }}),
        ('Activity Details', {{
            'fields': ('activity_date', 'status', 'description', 'image')
        }}),
        ('Costs', {{
            'fields': ('labor_cost', 'material_cost')
        }}),
        ('Timestamps', {{
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }}),
    )

@admin.register(HarvestRecord)
class HarvestRecordAdmin(admin.ModelAdmin):
    list_display = ('crop_variety', 'plot', 'harvest_date', 'quantity_kg', 'total_usable', 'grade_percentage')
    list_filter = ('harvest_date', 'crop_variety__crop_type')
    search_fields = ('plot__plot_name', 'crop_variety__variety_name')
    date_hierarchy = 'harvest_date'
    
    def grade_percentage(self, obj):
        if obj.quantity_kg > 0:
            percentage = (obj.total_usable / obj.quantity_kg) * 100
            return f"{{percentage:.1f}}% usable"
        return "0%"
    grade_percentage.short_description = 'Quality Grade'

# Marketplace
@admin.register(ProduceListing)
class ProduceListingAdmin(admin.ModelAdmin):
    list_display = ('title', 'farmer', 'quantity_kg', 'price_per_kg', 'status', 'is_active', 'view_count')
    list_filter = ('status', 'grade', 'organic_certified', 'listed_date')
    search_fields = ('title', 'farmer__user__username', 'location')
    readonly_fields = ('view_count', 'listed_date')
    date_hierarchy = 'listed_date'
    
    fieldsets = (
        ('Listing Information', {{
            'fields': ('farmer', 'harvest', 'title', 'description')
        }}),
        ('Product Details', {{
            'fields': ('quantity_kg', 'price_per_kg', 'grade', 'organic_certified')
        }}),
        ('Location & Status', {{
            'fields': ('location', 'delivery_available', 'status', 'expiry_date')
        }}),
        ('Media & Stats', {{
            'fields': ('image', 'view_count', 'listed_date')
        }}),
    )

@admin.register(MarketInquiry)
class MarketInquiryAdmin(admin.ModelAdmin):
    list_display = ('listing', 'buyer_name', 'buyer_phone', 'desired_quantity', 'inquiry_date', 'is_read')
    list_filter = ('is_read', 'inquiry_date')
    search_fields = ('buyer_name', 'buyer_phone', 'listing__title')
    date_hierarchy = 'inquiry_date'
    readonly_fields = ('inquiry_date',)

# Learning Center
@admin.register(AdvisoryContent)
class AdvisoryContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'content_type', 'topic', 'author', 'publish_date', 'view_count', 'is_featured')
    list_filter = ('content_type', 'topic', 'is_featured', 'publish_date')
    search_fields = ('title', 'summary', 'content')
    readonly_fields = ('view_count', 'publish_date')
    date_hierarchy = 'publish_date'
    
    fieldsets = (
        ('Content Information', {{
            'fields': ('title', 'content_type', 'topic', 'author')
        }}),
        ('Content', {{
            'fields': ('summary', 'content', 'image')
        }}),
        ('Status', {{
            'fields': ('is_featured', 'view_count', 'publish_date')
        }}),
    )

# Weather
@admin.register(WeatherAlert)
class WeatherAlertAdmin(admin.ModelAdmin):
    list_display = ('title', 'alert_type', 'severity', 'start_date', 'end_date', 'is_active')
    list_filter = ('severity', 'alert_type', 'is_active', 'start_date')
    search_fields = ('title', 'description')
    filter_horizontal = ('districts',)
    date_hierarchy = 'start_date'

# Notifications
@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('title', 'farmer', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'message', 'farmer__user__username')
    date_hierarchy = 'created_at'
    readonly_fields = ('created_at',)
"""
    with open(f"{PROJECT_NAME}/core/admin.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/admin.py")
    return True

# ===========================================================
# STEP 10: CREATE VIEWS
# ===========================================================

def create_views():
    """Complete Django views for the web interface"""
    content = f"""\"\"\"
Complete Views for E-Agriculture System
Youth Empowerment in Farming - Luweero District, Uganda
\"\"\"

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count, Avg
from django.utils import timezone
from datetime import date, timedelta
from .models import *

# ==================== HOME & AUTH ====================

def index(request):
    \"\"\"Homepage\"\"\"
    listings = ProduceListing.objects.filter(
        status='ACTIVE', 
        expiry_date__gt=timezone.now()
    ).order_by('-listed_date')[:6]
    
    crops = CropType.objects.all()[:8]
    advisory = AdvisoryContent.objects.filter(is_featured=True)[:3]
    
    context = {{
        'listings': listings,
        'crops': crops,
        'advisory': advisory,
        'farmer_count': YouthFarmerProfile.objects.count(),
        'listing_count': ProduceListing.objects.filter(status='ACTIVE').count(),
    }}
    return render(request, 'index.html', context)

def user_login(request):
    \"\"\"Login view\"\"\"
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {{user.get_full_name()|default:user.username}}!')
            
            # Check if user has farmer profile
            if hasattr(user, 'farmer_profile'):
                return redirect('dashboard')
            else:
                return redirect('create_profile')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')

def user_logout(request):
    \"\"\"Logout view\"\"\"
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('index')

def register(request):
    \"\"\"User registration\"\"\"
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        
        # Validation
        if password != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'register.html')
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'register.html')
        
        if email and User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return render(request, 'register.html')
        
        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        messages.success(request, 'Registration successful! Please complete your farmer profile.')
        login(request, user)
        return redirect('create_profile')
    
    return render(request, 'register.html')

@login_required
def create_profile(request):
    \"\"\"Create farmer profile after registration\"\"\"
    if hasattr(request.user, 'farmer_profile'):
        return redirect('dashboard')
    
    if request.method == 'POST':
        # Create farmer profile
        profile = YouthFarmerProfile(user=request.user)
        profile.phone = request.POST.get('phone')
        profile.gender = request.POST.get('gender')
        profile.date_of_birth = request.POST.get('date_of_birth')
        profile.education_level = request.POST.get('education_level')
        
        # Get or create village
        village_name = request.POST.get('village')
        subcounty_name = request.POST.get('subcounty')
        district_name = request.POST.get('district', 'Luweero')
        
        # Simplified location creation
        district, _ = District.objects.get_or_create(name=district_name, defaults={{'code': 'LW', 'region': 'Central'}})
        subcounty, _ = SubCounty.objects.get_or_create(name=subcounty_name or 'Luweero Town Council', district=district)
        village, _ = Village.objects.get_or_create(name=village_name or 'Kikyusa', subcounty=subcounty)
        
        profile.village = village
        profile.total_farm_size = request.POST.get('total_farm_size', 0)
        profile.years_farming = request.POST.get('years_farming', 0)
        profile.primary_activity = request.POST.get('primary_activity', '')
        profile.is_verified = True  # Auto-verify for now
        
        profile.save()
        
        messages.success(request, 'Farmer profile created successfully!')
        return redirect('dashboard')
    
    return render(request, 'create_profile.html')

# ==================== DASHBOARD ====================

@login_required
def dashboard(request):
    \"\"\"Farmer dashboard\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    farmer = request.user.farmer_profile
    
    # Get statistics
    plots = FarmPlot.objects.filter(farmer=farmer, is_active=True)
    activities = FarmingActivity.objects.filter(farmer=farmer).order_by('-activity_date')[:5]
    listings = ProduceListing.objects.filter(farmer=farmer).order_by('-listed_date')[:5]
    harvests = HarvestRecord.objects.filter(plot__farmer=farmer).order_by('-harvest_date')[:5]
    
    # Calculate totals
    total_harvest = HarvestRecord.objects.filter(plot__farmer=farmer).aggregate(
        total=Sum('quantity_kg')
    )['total'] or 0
    
    total_listings = ProduceListing.objects.filter(farmer=farmer).count()
    active_listings = ProduceListing.objects.filter(farmer=farmer, status='ACTIVE').count()
    
    # Get recent notifications
    notifications = Notification.objects.filter(farmer=farmer, is_read=False)[:5]
    
    context = {{
        'farmer': farmer,
        'plots': plots,
        'activities': activities,
        'listings': listings,
        'harvests': harvests,
        'plot_count': plots.count(),
        'activity_count': FarmingActivity.objects.filter(farmer=farmer).count(),
        'listing_count': active_listings,
        'total_listings': total_listings,
        'harvest_total': total_harvest,
        'notifications': notifications,
    }}
    
    return render(request, 'dashboard.html', context)

# ==================== FARM MANAGEMENT ====================

@login_required
def farm_plots(request):
    \"\"\"List farm plots\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        messages.error(request, 'Please complete your farmer profile first.')
        return redirect('create_profile')
    
    plots = FarmPlot.objects.filter(farmer=request.user.farmer_profile, is_active=True)
    inactive_plots = FarmPlot.objects.filter(farmer=request.user.farmer_profile, is_active=False)
    
    context = {{
        'plots': plots,
        'inactive_plots': inactive_plots,
        'total_size': plots.aggregate(total=Sum('size_acres'))['total'] or 0,
    }}
    return render(request, 'farm_plots.html', context)

@login_required
def add_plot(request):
    \"\"\"Add farm plot\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    if request.method == 'POST':
        plot = FarmPlot(farmer=request.user.farmer_profile)
        plot.plot_name = request.POST.get('plot_name')
        plot.size_acres = request.POST.get('size_acres')
        plot.soil_type = request.POST.get('soil_type')
        plot.is_active = True
        
        # Get or create village
        village_name = request.POST.get('village')
        if village_name:
            # Simplified - assume Luweero district
            district, _ = District.objects.get_or_create(name='Luweero', defaults={{'code': 'LW', 'region': 'Central'}})
            subcounty, _ = SubCounty.objects.get_or_create(name='Luweero Town Council', district=district)
            village, _ = Village.objects.get_or_create(name=village_name, subcounty=subcounty)
            plot.village = village
        
        plot.save()
        
        messages.success(request, f'Farm plot "{{plot.plot_name}}" added successfully!')
        return redirect('farm_plots')
    
    return render(request, 'add_plot.html')

@login_required
def farm_activities(request):
    \"\"\"List farming activities\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    activities = FarmingActivity.objects.filter(
        farmer=request.user.farmer_profile
    ).order_by('-activity_date')
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        activities = activities.filter(status=status)
    
    context = {{
        'activities': activities,
        'total_cost': activities.aggregate(total=Sum('total_cost'))['total'] or 0,
    }}
    return render(request, 'farm_activities.html', context)

@login_required
def add_activity(request):
    \"\"\"Add farming activity\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    if request.method == 'POST':
        activity = FarmingActivity(farmer=request.user.farmer_profile)
        activity.plot_id = request.POST.get('plot')
        activity.activity_type = request.POST.get('activity_type')
        activity.activity_date = request.POST.get('activity_date')
        activity.description = request.POST.get('description', '')
        activity.status = request.POST.get('status', 'COMPLETED')
        activity.labor_cost = request.POST.get('labor_cost', 0)
        activity.material_cost = request.POST.get('material_cost', 0)
        
        crop_variety_id = request.POST.get('crop_variety')
        if crop_variety_id:
            activity.crop_variety_id = crop_variety_id
        
        activity.save()
        
        messages.success(request, 'Farming activity recorded successfully!')
        return redirect('farm_activities')
    
    plots = FarmPlot.objects.filter(farmer=request.user.farmer_profile, is_active=True)
    crop_varieties = CropVariety.objects.select_related('crop_type').all()
    
    context = {{
        'plots': plots,
        'crop_varieties': crop_varieties,
        'activity_types': FarmingActivity.ACTIVITY_TYPES,
        'status_choices': FarmingActivity.STATUS_CHOICES,
    }}
    return render(request, 'add_activity.html', context)

@login_required
def harvest_records(request):
    \"\"\"List harvest records\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    harvests = HarvestRecord.objects.filter(
        plot__farmer=request.user.farmer_profile
    ).order_by('-harvest_date')
    
    total_harvest = harvests.aggregate(total=Sum('quantity_kg'))['total'] or 0
    total_usable = harvests.aggregate(total=Sum('total_usable'))['total'] or 0
    
    context = {{
        'harvests': harvests,
        'total_harvest': total_harvest,
        'total_usable': total_usable,
        'loss_rate': ((total_harvest - total_usable) / total_harvest * 100) if total_harvest > 0 else 0,
    }}
    return render(request, 'harvest_records.html', context)

@login_required
def add_harvest(request):
    \"\"\"Add harvest record\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    if request.method == 'POST':
        harvest = HarvestRecord()
        harvest.plot_id = request.POST.get('plot')
        harvest.crop_variety_id = request.POST.get('crop_variety')
        harvest.harvest_date = request.POST.get('harvest_date')
        harvest.quantity_kg = request.POST.get('quantity_kg')
        harvest.grade_a = request.POST.get('grade_a', 0)
        harvest.grade_b = request.POST.get('grade_b', 0)
        harvest.grade_c = request.POST.get('grade_c', 0)
        harvest.damaged = request.POST.get('damaged', 0)
        harvest.notes = request.POST.get('notes', '')
        
        harvest.save()
        
        messages.success(request, f'Harvest of {{harvest.quantity_kg}}kg recorded successfully!')
        return redirect('harvest_records')
    
    plots = FarmPlot.objects.filter(farmer=request.user.farmer_profile, is_active=True)
    crop_varieties = CropVariety.objects.select_related('crop_type').all()
    
    context = {{
        'plots': plots,
        'crop_varieties': crop_varieties,
    }}
    return render(request, 'add_harvest.html', context)

# ==================== MARKETPLACE ====================

def marketplace(request):
    \"\"\"Browse marketplace listings\"\"\"
    listings = ProduceListing.objects.filter(
        status='ACTIVE', 
        expiry_date__gt=timezone.now()
    ).select_related('farmer__user', 'harvest__crop_variety')
    
    # Apply filters
    crop = request.GET.get('crop')
    if crop:
        listings = listings.filter(harvest__crop_variety__crop_type__name__icontains=crop)
    
    location = request.GET.get('location')
    if location:
        listings = listings.filter(location__icontains=location)
    
    min_price = request.GET.get('min_price')
    if min_price:
        listings = listings.filter(price_per_kg__gte=min_price)
    
    max_price = request.GET.get('max_price')
    if max_price:
        listings = listings.filter(price_per_kg__lte=max_price)
    
    organic = request.GET.get('organic')
    if organic:
        listings = listings.filter(organic_certified=True)
    
    # Search
    query = request.GET.get('q')
    if query:
        listings = listings.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(location__icontains=query)
        )
    
    context = {{
        'listings': listings,
        'crop_types': CropType.objects.all(),
        'total_listings': listings.count(),
    }}
    return render(request, 'marketplace.html', context)

def listing_detail(request, pk):
    \"\"\"View single listing\"\"\"
    listing = get_object_or_404(
        ProduceListing.objects.select_related('farmer__user', 'harvest__crop_variety'),
        pk=pk
    )
    
    # Increment view count
    listing.view_count += 1
    listing.save()
    
    # Get related listings
    related = ProduceListing.objects.filter(
        harvest__crop_variety=listing.harvest.crop_variety,
        status='ACTIVE'
    ).exclude(pk=pk)[:4]
    
    context = {{
        'listing': listing,
        'related': related,
    }}
    return render(request, 'listing_detail.html', context)

@login_required
def my_listings(request):
    \"\"\"View farmer's listings\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    listings = ProduceListing.objects.filter(
        farmer=request.user.farmer_profile
    ).order_by('-listed_date')
    
    active_listings = listings.filter(status='ACTIVE')
    sold_listings = listings.filter(status='SOLD')
    expired_listings = listings.filter(status='EXPIRED')
    
    context = {{
        'listings': listings,
        'active_listings': active_listings,
        'sold_listings': sold_listings,
        'expired_listings': expired_listings,
        'total_value': active_listings.aggregate(total=Sum('total_value'))['total'] or 0,
    }}
    return render(request, 'my_listings.html', context)

@login_required
def add_listing(request):
    \"\"\"Create new listing\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    if request.method == 'POST':
        listing = ProduceListing(farmer=request.user.farmer_profile)
        listing.harvest_id = request.POST.get('harvest')
        listing.title = request.POST.get('title')
        listing.description = request.POST.get('description', '')
        listing.quantity_kg = request.POST.get('quantity_kg')
        listing.price_per_kg = request.POST.get('price_per_kg')
        listing.location = request.POST.get('location')
        listing.grade = request.POST.get('grade', 'B')
        listing.organic_certified = request.POST.get('organic_certified') == 'on'
        listing.delivery_available = request.POST.get('delivery_available') == 'on'
        
        # Handle image upload
        if 'image' in request.FILES:
            listing.image = request.FILES['image']
        
        listing.save()
        
        messages.success(request, 'Your produce has been listed successfully!')
        return redirect('my_listings')
    
    # Get harvests that aren't fully listed
    harvests = HarvestRecord.objects.filter(
        plot__farmer=request.user.farmer_profile
    ).exclude(
        id__in=ProduceListing.objects.values('harvest_id')
    )
    
    context = {{
        'harvests': harvests,
        'grade_choices': ProduceListing.GRADE_CHOICES,
    }}
    return render(request, 'add_listing.html', context)

@login_required
def send_inquiry(request, pk):
    \"\"\"Send inquiry for a listing\"\"\"
    listing = get_object_or_404(ProduceListing, pk=pk)
    
    if request.method == 'POST':
        inquiry = MarketInquiry(listing=listing)
        inquiry.buyer_name = request.POST.get('buyer_name')
        inquiry.buyer_phone = request.POST.get('buyer_phone')
        inquiry.buyer_email = request.POST.get('buyer_email', '')
        inquiry.message = request.POST.get('message')
        inquiry.desired_quantity = request.POST.get('desired_quantity')
        inquiry.save()
        
        messages.success(request, 'Your inquiry has been sent successfully!')
        
        # Create notification for farmer
        Notification.objects.create(
            farmer=listing.farmer,
            title=f'New inquiry for {{listing.title}}',
            message=f'{{inquiry.buyer_name}} is interested in buying {{inquiry.desired_quantity}}kg of your produce.',
            notification_type='MARKET',
            link=f'/market/listing/{listing.id}/'
        )
    
    return redirect('listing_detail', pk=pk)

# ==================== LEARNING CENTER ====================

def learning_center(request):
    \"\"\"Browse learning materials\"\"\"
    topic = request.GET.get('topic')
    content_type = request.GET.get('type')
    
    content = AdvisoryContent.objects.filter(publish_date__lte=timezone.now())
    
    if topic:
        content = content.filter(topic=topic)
    if content_type:
        content = content.filter(content_type=content_type)
    
    featured = AdvisoryContent.objects.filter(is_featured=True)[:3]
    
    context = {{
        'content': content,
        'topics': AdvisoryContent.TOPICS,
        'content_types': AdvisoryContent.CONTENT_TYPES,
        'featured': featured,
        'selected_topic': topic,
        'selected_type': content_type,
    }}
    return render(request, 'learning_center.html', context)

def content_detail(request, pk):
    \"\"\"View single content item\"\"\"
    content = get_object_or_404(AdvisoryContent, pk=pk)
    
    # Increment view count
    content.view_count += 1
    content.save()
    
    # Get related content
    related = AdvisoryContent.objects.filter(
        topic=content.topic
    ).exclude(pk=pk)[:3]
    
    context = {{
        'content': content,
        'related': related,
    }}
    return render(request, 'content_detail.html', context)

# ==================== WEATHER ALERTS ====================

def weather_alerts(request):
    \"\"\"View weather alerts\"\"\"
    alerts = WeatherAlert.objects.filter(
        is_active=True, 
        end_date__gte=date.today()
    )
    
    # If user is logged in and has a village, filter by district
    if request.user.is_authenticated and hasattr(request.user, 'farmer_profile'):
        farmer = request.user.farmer_profile
        if farmer.village:
            alerts = alerts.filter(districts=farmer.village.subcounty.district)
    
    context = {{
        'alerts': alerts,
        'severity_choices': WeatherAlert.SEVERITY,
    }}
    return render(request, 'weather_alerts.html', context)

# ==================== USER PROFILE ====================

@login_required
def profile(request):
    \"\"\"View user profile\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    farmer = request.user.farmer_profile
    
    context = {{
        'user': request.user,
        'farmer': farmer,
    }}
    return render(request, 'profile.html', context)

@login_required
def edit_profile(request):
    \"\"\"Edit user profile\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    farmer = request.user.farmer_profile
    
    if request.method == 'POST':
        # Update user
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.email = request.POST.get('email', '')
        request.user.save()
        
        # Update farmer profile
        farmer.phone = request.POST.get('phone')
        farmer.education_level = request.POST.get('education_level')
        farmer.total_farm_size = request.POST.get('total_farm_size', 0)
        farmer.years_farming = request.POST.get('years_farming', 0)
        farmer.primary_activity = request.POST.get('primary_activity', '')
        
        if 'profile_picture' in request.FILES:
            farmer.profile_picture = request.FILES['profile_picture']
        
        farmer.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    
    context = {{
        'user': request.user,
        'farmer': farmer,
        'education_choices': YouthFarmerProfile.EDUCATION_CHOICES,
    }}
    return render(request, 'edit_profile.html', context)

# ==================== REPORTS ====================

@login_required
def reports(request):
    \"\"\"Generate farm reports\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    farmer = request.user.farmer_profile
    
    # Get date range
    end_date = date.today()
    start_date = end_date - timedelta(days=30)
    
    if request.GET.get('start_date'):
        start_date = request.GET.get('start_date')
    if request.GET.get('end_date'):
        end_date = request.GET.get('end_date')
    
    # Production summary
    harvests = HarvestRecord.objects.filter(
        plot__farmer=farmer,
        harvest_date__gte=start_date,
        harvest_date__lte=end_date
    )
    
    total_harvest = harvests.aggregate(total=Sum('quantity_kg'))['total'] or 0
    harvest_by_crop = harvests.values('crop_variety__crop_type__name').annotate(
        total=Sum('quantity_kg')
    ).order_by('-total')
    
    # Activities summary
    activities = FarmingActivity.objects.filter(
        farmer=farmer,
        activity_date__gte=start_date,
        activity_date__lte=end_date
    )
    
    total_cost = activities.aggregate(total=Sum('total_cost'))['total'] or 0
    activities_by_type = activities.values('activity_type').annotate(
        count=Count('id'),
        cost=Sum('total_cost')
    )
    
    # Sales summary
    sales = ProduceListing.objects.filter(
        farmer=farmer,
        status='SOLD',
        listed_date__gte=start_date,
        listed_date__lte=end_date
    )
    
    total_sales = sales.aggregate(total=Sum('total_value'))['total'] or 0
    sales_count = sales.count()
    
    context = {{
        'farmer': farmer,
        'start_date': start_date,
        'end_date': end_date,
        'total_harvest': total_harvest,
        'harvest_by_crop': harvest_by_crop,
        'total_activities': activities.count(),
        'total_cost': total_cost,
        'activities_by_type': activities_by_type,
        'total_sales': total_sales,
        'sales_count': sales_count,
    }}
    return render(request, 'reports.html', context)

# ==================== NOTIFICATIONS ====================

@login_required
def notifications(request):
    \"\"\"View notifications\"\"\"
    if not hasattr(request.user, 'farmer_profile'):
        return redirect('create_profile')
    
    notifications = Notification.objects.filter(
        farmer=request.user.farmer_profile
    ).order_by('-created_at')
    
    # Mark as read
    notifications.filter(is_read=False).update(is_read=True)
    
    context = {{
        'notifications': notifications,
    }}
    return render(request, 'notifications.html', context)

# ==================== ERROR HANDLERS ====================

def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)
"""
    with open(f"{PROJECT_NAME}/core/views.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/views.py")
    return True

# ===========================================================
# STEP 11: CREATE URLS.PY FOR CORE
# ===========================================================

def create_core_urls():
    """Core app URL configuration"""
    content = f"""\"\"\"
Core app URL patterns
\"\"\"
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.index, name='index'),
    
    # Authentication
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('profile/create/', views.create_profile, name='create_profile'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Farm Management
    path('farm/plots/', views.farm_plots, name='farm_plots'),
    path('farm/plots/add/', views.add_plot, name='add_plot'),
    path('farm/activities/', views.farm_activities, name='farm_activities'),
    path('farm/activities/add/', views.add_activity, name='add_activity'),
    path('farm/harvests/', views.harvest_records, name='harvest_records'),
    path('farm/harvests/add/', views.add_harvest, name='add_harvest'),
    
    # Marketplace
    path('market/', views.marketplace, name='marketplace'),
    path('market/listing/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('market/my-listings/', views.my_listings, name='my_listings'),
    path('market/add-listing/', views.add_listing, name='add_listing'),
    path('market/inquiry/<int:pk>/', views.send_inquiry, name='send_inquiry'),
    
    # Learning Center
    path('learn/', views.learning_center, name='learning_center'),
    path('learn/content/<int:pk>/', views.content_detail, name='content_detail'),
    
    # Weather
    path('weather/', views.weather_alerts, name='weather_alerts'),
    
    # Profile
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    
    # Reports
    path('reports/', views.reports, name='reports'),
    
    # Notifications
    path('notifications/', views.notifications, name='notifications'),
]
"""
    with open(f"{PROJECT_NAME}/core/urls.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/urls.py")
    return True

# ===========================================================
# STEP 12: CREATE API URLS
# ===========================================================

def create_api_urls():
    """API endpoints for mobile app"""
    content = f"""\"\"\"
REST API URLs for Mobile Application
\"\"\"
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

router = DefaultRouter()
router.register(r'plots', api_views.FarmPlotViewSet)
router.register(r'activities', api_views.FarmingActivityViewSet)
router.register(r'harvests', api_views.HarvestRecordViewSet)
router.register(r'listings', api_views.ProduceListingViewSet)
router.register(r'crops', api_views.CropTypeViewSet)
router.register(r'advisory', api_views.AdvisoryContentViewSet)
router.register(r'weather', api_views.WeatherAlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/', include('rest_framework.urls')),
]
"""
    with open(f"{PROJECT_NAME}/core/api_urls.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/api_urls.py")
    return True

# ===========================================================
# STEP 13: CREATE SERIALIZERS
# ===========================================================

def create_serializers():
    """API serializers"""
    content = f"""\"\"\"
REST API Serializers for Mobile App
\"\"\"
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name', 'email']

class YouthFarmerProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    age = serializers.ReadOnlyField()
    
    class Meta:
        model = YouthFarmerProfile
        fields = '__all__'

class FarmPlotSerializer(serializers.ModelSerializer):
    farmer_name = serializers.CharField(source='farmer.user.get_full_name', read_only=True)
    
    class Meta:
        model = FarmPlot
        fields = '__all__'

class CropTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = CropType
        fields = '__all__'

class CropVarietySerializer(serializers.ModelSerializer):
    crop_type_name = serializers.CharField(source='crop_type.name', read_only=True)
    
    class Meta:
        model = CropVariety
        fields = '__all__'

class FarmingActivitySerializer(serializers.ModelSerializer):
    total_cost = serializers.ReadOnlyField()
    activity_type_display = serializers.CharField(source='get_activity_type_display', read_only=True)
    
    class Meta:
        model = FarmingActivity
        fields = '__all__'

class HarvestRecordSerializer(serializers.ModelSerializer):
    total_usable = serializers.ReadOnlyField()
    crop_name = serializers.CharField(source='crop_variety.crop_type.name', read_only=True)
    variety_name = serializers.CharField(source='crop_variety.variety_name', read_only=True)
    
    class Meta:
        model = HarvestRecord
        fields = '__all__'

class ProduceListingSerializer(serializers.ModelSerializer):
    is_active = serializers.ReadOnlyField()
    total_value = serializers.ReadOnlyField()
    farmer_name = serializers.CharField(source='farmer.user.get_full_name', read_only=True)
    farmer_phone = serializers.CharField(source='farmer.phone', read_only=True)
    crop_name = serializers.CharField(source='harvest.crop_variety.crop_type.name', read_only=True)
    
    class Meta:
        model = ProduceListing
        fields = '__all__'

class AdvisoryContentSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.get_full_name', read_only=True)
    
    class Meta:
        model = AdvisoryContent
        fields = '__all__'

class WeatherAlertSerializer(serializers.ModelSerializer):
    severity_display = serializers.CharField(source='get_severity_display', read_only=True)
    
    class Meta:
        model = WeatherAlert
        fields = '__all__'
"""
    with open(f"{PROJECT_NAME}/core/serializers.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/serializers.py")
    return True

# ===========================================================
# STEP 14: CREATE API VIEWS
# ===========================================================

def create_api_views():
    """REST API views"""
    content = f"""\"\"\"
REST API Views for Mobile App
\"\"\"
from rest_framework import viewsets, permissions, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import *
from .serializers import *

class IsFarmer(permissions.BasePermission):
    \"\"\"Custom permission to only allow farmers to edit their own data\"\"\"
    
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions are only allowed to the farmer
        if hasattr(obj, 'farmer'):
            return obj.farmer.user == request.user
        return False

class FarmPlotViewSet(viewsets.ModelViewSet):
    \"\"\"API endpoint for farm plots\"\"\"
    permission_classes = [permissions.IsAuthenticated, IsFarmer]
    serializer_class = FarmPlotSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_active', 'soil_type']
    search_fields = ['plot_name']
    ordering_fields = ['date_added', 'size_acres']
    
    def get_queryset(self):
        if self.request.user.is_authenticated and hasattr(self.request.user, 'farmer_profile'):
            return FarmPlot.objects.filter(farmer=self.request.user.farmer_profile)
        return FarmPlot.objects.none()
    
    def perform_create(self, serializer):
        serializer.save(farmer=self.request.user.farmer_profile)

class FarmingActivityViewSet(viewsets.ModelViewSet):
    \"\"\"API endpoint for farming activities\"\"\"
    permission_classes = [permissions.IsAuthenticated, IsFarmer]
    serializer_class = FarmingActivitySerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['plot', 'activity_type', 'status']
    ordering_fields = ['activity_date']
    
    def get_queryset(self):
        if self.request.user.is_authenticated and hasattr(self.request.user, 'farmer_profile'):
            return FarmingActivity.objects.filter(farmer=self.request.user.farmer_profile)
        return FarmingActivity.objects.none()
    
    def perform_create(self, serializer):
        serializer.save(farmer=self.request.user.farmer_profile)

class HarvestRecordViewSet(viewsets.ModelViewSet):
    \"\"\"API endpoint for harvest records\"\"\"
    permission_classes = [permissions.IsAuthenticated, IsFarmer]
    serializer_class = HarvestRecordSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['plot', 'crop_variety']
    ordering_fields = ['harvest_date']
    
    def get_queryset(self):
        if self.request.user.is_authenticated and hasattr(self.request.user, 'farmer_profile'):
            return HarvestRecord.objects.filter(plot__farmer=self.request.user.farmer_profile)
        return HarvestRecord.objects.none()

class ProduceListingViewSet(viewsets.ModelViewSet):
    \"\"\"API endpoint for produce listings\"\"\"
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    serializer_class = ProduceListingSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'grade', 'organic_certified']
    search_fields = ['title', 'location', 'description']
    ordering_fields = ['listed_date', 'price_per_kg']
    
    def get_queryset(self):
        if self.action == 'list':
            return ProduceListing.objects.filter(
                status='ACTIVE', 
                expiry_date__gt=timezone.now()
            ).select_related('farmer__user', 'harvest__crop_variety')
        return ProduceListing.objects.all()
    
    def perform_create(self, serializer):
        if self.request.user.is_authenticated and hasattr(self.request.user, 'farmer_profile'):
            serializer.save(farmer=self.request.user.farmer_profile)
    
    @action(detail=True, methods=['post'])
    def inquire(self, request, pk=None):
        \"\"\"Create an inquiry for a listing\"\"\"
        listing = self.get_object()
        serializer = MarketInquirySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(listing=listing)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CropTypeViewSet(viewsets.ReadOnlyModelViewSet):
    \"\"\"API endpoint for crop types (read-only)\"\"\"
    permission_classes = [permissions.AllowAny]
    queryset = CropType.objects.all()
    serializer_class = CropTypeSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'category']

class AdvisoryContentViewSet(viewsets.ReadOnlyModelViewSet):
    \"\"\"API endpoint for advisory content (read-only)\"\"\"
    permission_classes = [permissions.AllowAny]
    queryset = AdvisoryContent.objects.filter(publish_date__lte=timezone.now())
    serializer_class = AdvisoryContentSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['topic', 'content_type', 'is_featured']
    search_fields = ['title', 'summary']

class WeatherAlertViewSet(viewsets.ReadOnlyModelViewSet):
    \"\"\"API endpoint for weather alerts (read-only)\"\"\"
    permission_classes = [permissions.AllowAny]
    queryset = WeatherAlert.objects.filter(is_active=True, end_date__gte=timezone.now())
    serializer_class = WeatherAlertSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['severity', 'alert_type']

class MarketInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketInquiry
        fields = ['buyer_name', 'buyer_phone', 'buyer_email', 'message', 'desired_quantity']
"""
    with open(f"{PROJECT_NAME}/core/api_views.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/api_views.py")
    return True

# ===========================================================
# STEP 15: CREATE APPS.PY
# ===========================================================

def create_apps():
    """Core app configuration"""
    content = """from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    verbose_name = 'E-Agriculture Core'
"""
    with open(f"{PROJECT_NAME}/core/apps.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: core/apps.py")
    return True

# ===========================================================
# STEP 16: CREATE STATIC CSS
# ===========================================================

def create_css():
    """Main CSS file"""
    content = """/* 
=============================================
E-AGRICULTURE SYSTEM - YOUTH EMPOWERMENT
Luweero District, Uganda
=============================================
*/

:root {
    --primary-color: #2E7D32;
    --secondary-color: #4CAF50;
    --accent-color: #8BC34A;
    --light-green: #C8E6C9;
    --dark-green: #1B5E20;
    --text-color: #333333;
    --light-bg: #F5F5F5;
    --white: #FFFFFF;
    --shadow: 0 2px 4px rgba(0,0,0,0.1);
    --shadow-hover: 0 4px 8px rgba(0,0,0,0.15);
    --border-radius: 8px;
    --transition: all 0.3s ease;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    background-color: var(--light-bg);
    color: var(--text-color);
    line-height: 1.6;
    min-height: 100vh;
    display: flex;
    flex-direction: column;
}

main {
    flex: 1;
}

/* Navbar */
.navbar {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    padding: 1rem 2rem;
    box-shadow: var(--shadow);
}

.navbar-brand {
    color: white !important;
    font-size: 1.5rem;
    font-weight: bold;
}

.navbar-brand i {
    margin-right: 10px;
}

.nav-link {
    color: rgba(255,255,255,0.9) !important;
    margin: 0 5px;
    transition: var(--transition);
    font-weight: 500;
}

.nav-link:hover {
    color: white !important;
    transform: translateY(-2px);
}

/* Hero Section */
.hero-section {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    color: white;
    padding: 80px 0;
    text-align: center;
    position: relative;
    overflow: hidden;
}

.hero-section::before {
    content: "🌱";
    position: absolute;
    font-size: 200px;
    opacity: 0.1;
    right: -20px;
    bottom: -40px;
    transform: rotate(15deg);
}

.hero-section h1 {
    font-size: 2.5rem;
    margin-bottom: 20px;
    font-weight: 700;
}

.hero-section p {
    font-size: 1.2rem;
    margin-bottom: 30px;
    opacity: 0.95;
}

/* Cards */
.card {
    border: none;
    border-radius: var(--border-radius);
    box-shadow: var(--shadow);
    transition: var(--transition);
    margin-bottom: 20px;
    overflow: hidden;
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: var(--shadow-hover);
}

.card-header {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    color: white;
    border-radius: var(--border-radius) var(--border-radius) 0 0 !important;
    padding: 15px 20px;
    font-weight: 600;
}

.stat-card {
    border-left: 4px solid var(--primary-color);
    background: var(--white);
}

.stat-card .stat-number {
    font-size: 2rem;
    font-weight: bold;
    color: var(--primary-color);
}

.stat-card i {
    opacity: 0.2;
}

/* Buttons */
.btn-primary {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    border: none;
    padding: 10px 25px;
    border-radius: 25px;
    transition: var(--transition);
    font-weight: 500;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(46, 125, 50, 0.3);
    background: linear-gradient(135deg, var(--dark-green), var(--primary-color));
}

.btn-outline-primary {
    border: 2px solid var(--primary-color);
    color: var(--primary-color);
    border-radius: 25px;
    padding: 8px 20px;
    transition: var(--transition);
    font-weight: 500;
}

.btn-outline-primary:hover {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    color: white;
    border-color: transparent;
}

.btn-success {
    background: var(--secondary-color);
    border: none;
    border-radius: 25px;
    padding: 10px 25px;
    transition: var(--transition);
}

.btn-success:hover {
    background: var(--dark-green);
    transform: translateY(-2px);
}

/* Forms */
.form-control {
    border: 1px solid #ddd;
    border-radius: var(--border-radius);
    padding: 12px;
    transition: var(--transition);
}

.form-control:focus {
    border-color: var(--primary-color);
    box-shadow: 0 0 0 0.2rem rgba(76, 175, 80, 0.25);
}

.input-group-text {
    background: var(--light-green);
    border: 1px solid #ddd;
    color: var(--dark-green);
}

/* Tables */
.table {
    background: white;
    border-radius: var(--border-radius);
    overflow: hidden;
    margin-bottom: 0;
}

.table thead {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    color: white;
}

.table th {
    font-weight: 600;
    border: none;
    padding: 15px;
}

.table td {
    vertical-align: middle;
    padding: 15px;
}

/* Badges */
.badge-success {
    background: var(--primary-color);
    color: white;
    padding: 8px 12px;
    border-radius: 20px;
    font-weight: 500;
}

.badge-warning {
    background: #FFC107;
    color: #333;
    padding: 8px 12px;
    border-radius: 20px;
}

.badge-danger {
    background: #DC3545;
    color: white;
    padding: 8px 12px;
    border-radius: 20px;
}

/* Marketplace */
.listing-card {
    position: relative;
    overflow: hidden;
}

.listing-card img {
    height: 200px;
    object-fit: cover;
    transition: var(--transition);
}

.listing-card:hover img {
    transform: scale(1.05);
}

.price-tag {
    font-size: 1.3rem;
    font-weight: bold;
    color: var(--primary-color);
}

.listing-badge {
    position: absolute;
    top: 10px;
    right: 10px;
    background: rgba(46, 125, 50, 0.9);
    color: white;
    padding: 8px 12px;
    border-radius: 20px;
    font-size: 0.9rem;
    font-weight: 500;
}

/* Weather Alert */
.weather-alert {
    background: linear-gradient(135deg, #FFF3E0, #FFE0B2);
    border-left: 4px solid #FF9800;
    padding: 15px;
    border-radius: var(--border-radius);
    margin-bottom: 15px;
}

.weather-alert.severe {
    border-left-color: #F44336;
    background: linear-gradient(135deg, #FFEBEE, #FFCDD2);
}

.weather-alert i {
    color: #FF9800;
}

.weather-alert.severe i {
    color: #F44336;
}

/* Footer */
footer {
    background: linear-gradient(135deg, var(--primary-color), var(--dark-green));
    color: white;
    padding: 40px 0 20px;
    margin-top: 50px;
}

footer a {
    color: rgba(255,255,255,0.9);
    text-decoration: none;
    transition: color 0.3s;
}

footer a:hover {
    color: white;
    text-decoration: underline;
}

.social-links {
    margin-top: 15px;
}

.social-links a {
    display: inline-block;
    margin-right: 15px;
    font-size: 1.5rem;
    color: white;
}

.social-links a:hover {
    transform: translateY(-3px);
}

/* Dashboard */
.dashboard-stats {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
    margin-bottom: 30px;
}

.stat-icon {
    width: 50px;
    height: 50px;
    background: var(--light-green);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--primary-color);
}

/* Animations */
@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

.fade-in {
    animation: fadeIn 0.5s ease-out;
}

@keyframes slideIn {
    from { transform: translateX(-20px); opacity: 0; }
    to { transform: translateX(0); opacity: 1; }
}

.slide-in {
    animation: slideIn 0.3s ease-out;
}

/* Loading Spinner */
.spinner {
    border: 4px solid rgba(0,0,0,0.1);
    border-radius: 50%;
    border-top: 4px solid var(--primary-color);
    width: 40px;
    height: 40px;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

/* Custom Scrollbar */
::-webkit-scrollbar {
    width: 10px;
}

::-webkit-scrollbar-track {
    background: #f1f1f1;
}

::-webkit-scrollbar-thumb {
    background: var(--primary-color);
    border-radius: 5px;
}

::-webkit-scrollbar-thumb:hover {
    background: var(--dark-green);
}

/* Responsive Design */
@media (max-width: 992px) {
    .navbar {
        padding: 0.5rem 1rem;
    }
    
    .hero-section h1 {
        font-size: 2rem;
    }
    
    .hero-section p {
        font-size: 1rem;
    }
}

@media (max-width: 768px) {
    .hero-section {
        padding: 60px 0;
    }
    
    .hero-section h1 {
        font-size: 1.8rem;
    }
    
    .dashboard-stats {
        grid-template-columns: 1fr;
    }
    
    .table-responsive {
        border: 0;
    }
}

@media (max-width: 576px) {
    .hero-section h1 {
        font-size: 1.5rem;
    }
    
    .btn {
        width: 100%;
        margin-bottom: 10px;
    }
}

/* Print Styles */
@media print {
    .navbar, footer, .btn {
        display: none !important;
    }
    
    .card {
        box-shadow: none;
        border: 1px solid #ddd;
    }
}
"""
    with open(f"{PROJECT_NAME}/static/css/style.css", 'w') as f:
        f.write(content)
    print("  ✅ Created: static/css/style.css")
    return True

# ===========================================================
# STEP 17: CREATE JAVASCRIPT
# ===========================================================

def create_js():
    """Main JavaScript file"""
    content = """// 
// E-AGRICULTURE SYSTEM - MAIN JAVASCRIPT
// Youth Empowerment in Farming - Luweero District, Uganda
//

// Wait for DOM to load
document.addEventListener('DOMContentLoaded', function() {
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
    
    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
    
    // Confirm delete actions
    var deleteButtons = document.querySelectorAll('.confirm-delete');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
                e.preventDefault();
            }
        });
    });
    
    // Price calculator for marketplace
    var quantityInput = document.getElementById('id_quantity');
    var priceInput = document.getElementById('id_price_per_kg');
    var totalDisplay = document.getElementById('total_price');
    
    if (quantityInput && priceInput && totalDisplay) {
        function calculateTotal() {
            var quantity = parseFloat(quantityInput.value) || 0;
            var price = parseFloat(priceInput.value) || 0;
            var total = quantity * price;
            totalDisplay.textContent = 'UGX ' + total.toLocaleString();
        }
        
        quantityInput.addEventListener('input', calculateTotal);
        priceInput.addEventListener('input', calculateTotal);
    }
    
    // Form validation
    var forms = document.querySelectorAll('.needs-validation');
    Array.prototype.slice.call(forms).forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });
    
    // Date picker enhancements
    var dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(function(input) {
        if (!input.value) {
            var today = new Date();
            var yyyy = today.getFullYear();
            var mm = String(today.getMonth() + 1).padStart(2, '0');
            var dd = String(today.getDate()).padStart(2, '0');
            input.value = yyyy + '-' + mm + '-' + dd;
        }
    });
    
    // Smooth scroll to top
    var scrollTopBtn = document.getElementById('scroll-top');
    if (scrollTopBtn) {
        scrollTopBtn.addEventListener('click', function() {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
        
        window.addEventListener('scroll', function() {
            if (window.pageYOffset > 100) {
                scrollTopBtn.style.display = 'block';
            } else {
                scrollTopBtn.style.display = 'none';
            }
        });
    }
    
    // Mobile menu auto-close
    var navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    var navbarCollapse = document.querySelector('.navbar-collapse');
    
    navLinks.forEach(function(link) {
        link.addEventListener('click', function() {
            if (navbarCollapse && navbarCollapse.classList.contains('show')) {
                bootstrap.Collapse.getInstance(navbarCollapse).hide();
            }
        });
    });
});

// Chart.js configurations
function initializeCharts() {
    // Production chart
    var productionCtx = document.getElementById('productionChart');
    if (productionCtx) {
        new Chart(productionCtx, {
            type: 'line',
            data: {
                labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
                datasets: [{
                    label: 'Harvest (kg)',
                    data: [120, 190, 300, 250, 400, 350],
                    borderColor: '#2E7D32',
                    backgroundColor: 'rgba(46, 125, 50, 0.1)',
                    tension: 0.4,
                    fill: true
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    }
                }
            }
        });
    }
    
    // Crop distribution chart
    var cropCtx = document.getElementById('cropChart');
    if (cropCtx) {
        new Chart(cropCtx, {
            type: 'doughnut',
            data: {
                labels: ['Maize', 'Beans', 'Tomatoes', 'Cassava'],
                datasets: [{
                    data: [40, 25, 20, 15],
                    backgroundColor: ['#2E7D32', '#4CAF50', '#8BC34A', '#C8E6C9'],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom'
                    }
                }
            }
        });
    }
}

// Load charts when DOM is ready
document.addEventListener('DOMContentLoaded', initializeCharts);
"""
    with open(f"{PROJECT_NAME}/static/js/main.js", 'w') as f:
        f.write(content)
    print("  ✅ Created: static/js/main.js")
    return True

# ===========================================================
# STEP 18: CREATE HTML TEMPLATES
# ===========================================================

def create_base_template():
    """Base HTML template"""
    content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}E-Agri Youth Hub - Luweero, Uganda{% endblock %}</title>
    
    <!-- Bootstrap 5 CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Font Awesome 6 -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <!-- Custom CSS -->
    {% load static %}
    <link rel="stylesheet" href="{% static 'css/style.css' %}">
    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Navigation -->
    <nav class="navbar navbar-expand-lg navbar-dark sticky-top">
        <div class="container">
            <a class="navbar-brand" href="{% url 'index' %}">
                <i class="fas fa-seedling"></i> E-Agri Youth Hub
            </a>
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse" id="navbarNav">
                <ul class="navbar-nav ms-auto">
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'index' %}"><i class="fas fa-home"></i> Home</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'marketplace' %}"><i class="fas fa-store"></i> Marketplace</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'learning_center' %}"><i class="fas fa-graduation-cap"></i> Learn</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'weather_alerts' %}"><i class="fas fa-cloud-sun-rain"></i> Weather</a>
                    </li>
                    {% if user.is_authenticated %}
                    <li class="nav-item dropdown">
                        <a class="nav-link dropdown-toggle" href="#" id="userDropdown" role="button" data-bs-toggle="dropdown">
                            <i class="fas fa-user-circle"></i> {{ user.get_full_name|default:user.username }}
                        </a>
                        <ul class="dropdown-menu dropdown-menu-end">
                            <li><a class="dropdown-item" href="{% url 'dashboard' %}"><i class="fas fa-tachometer-alt"></i> Dashboard</a></li>
                            <li><a class="dropdown-item" href="{% url 'farm_plots' %}"><i class="fas fa-tractor"></i> My Farm</a></li>
                            <li><a class="dropdown-item" href="{% url 'my_listings' %}"><i class="fas fa-store"></i> My Listings</a></li>
                            <li><a class="dropdown-item" href="{% url 'profile' %}"><i class="fas fa-user"></i> Profile</a></li>
                            <li><a class="dropdown-item" href="{% url 'notifications' %}">
                                <i class="fas fa-bell"></i> Notifications
                                {% with unread=user.farmer_profile.notifications.all %}
                                    {% if unread %}<span class="badge bg-danger">{{ unread }}</span>{% endif %}
                                {% endwith %}
                            </a></li>
                            <li><hr class="dropdown-divider"></li>
                            <li><a class="dropdown-item" href="{% url 'logout' %}"><i class="fas fa-sign-out-alt"></i> Logout</a></li>
                        </ul>
                    </li>
                    {% else %}
                    <li class="nav-item">
                        <a class="nav-link" href="{% url 'login' %}"><i class="fas fa-sign-in-alt"></i> Login</a>
                    </li>
                    <li class="nav-item">
                        <a class="nav-link btn btn-outline-light ms-2" href="{% url 'register' %}"><i class="fas fa-user-plus"></i> Register</a>
                    </li>
                    {% endif %}
                </ul>
            </div>
        </div>
    </nav>

    <!-- Messages -->
    {% if messages %}
    <div class="container mt-3">
        {% for message in messages %}
        <div class="alert alert-{{ message.tags }} alert-dismissible fade show" role="alert">
            <i class="fas fa-{% if message.tags == 'success' %}check-circle{% elif message.tags == 'error' %}exclamation-circle{% else %}info-circle{% endif %}"></i>
            {{ message }}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
        {% endfor %}
    </div>
    {% endif %}

    <!-- Main Content -->
    <main>
        {% block content %}{% endblock %}
    </main>

    <!-- Footer -->
    <footer>
        <div class="container">
            <div class="row">
                <div class="col-md-4 mb-4">
                    <h5><i class="fas fa-seedling"></i> E-Agri Youth Hub</h5>
                    <p>Empowering youth farmers through technology in Luweero District, Uganda.</p>
                    <div class="social-links">
                        <a href="#" target="_blank"><i class="fab fa-facebook"></i></a>
                        <a href="#" target="_blank"><i class="fab fa-twitter"></i></a>
                        <a href="#" target="_blank"><i class="fab fa-whatsapp"></i></a>
                        <a href="#" target="_blank"><i class="fab fa-youtube"></i></a>
                    </div>
                </div>
                <div class="col-md-4 mb-4">
                    <h5>Quick Links</h5>
                    <ul class="list-unstyled">
                        <li><a href="{% url 'index' %}"><i class="fas fa-chevron-right"></i> Home</a></li>
                        <li><a href="{% url 'marketplace' %}"><i class="fas fa-chevron-right"></i> Marketplace</a></li>
                        <li><a href="{% url 'learning_center' %}"><i class="fas fa-chevron-right"></i> Learning Center</a></li>
                        <li><a href="{% url 'weather_alerts' %}"><i class="fas fa-chevron-right"></i> Weather Alerts</a></li>
                    </ul>
                </div>
                <div class="col-md-4 mb-4">
                    <h5>Contact Us</h5>
                    <ul class="list-unstyled">
                        <li><i class="fas fa-map-marker-alt"></i> Luweero District, Uganda</li>
                        <li><i class="fas fa-phone"></i> +256 700 123 456</li>
                        <li><i class="fas fa-envelope"></i> info@eagri.ug</li>
                        <li><i class="fas fa-clock"></i> Mon-Fri: 8:00 AM - 5:00 PM</li>
                    </ul>
                </div>
            </div>
            <hr>
            <div class="text-center">
                <p class="mb-0">&copy; 2024 E-Agriculture System for Youth Empowerment. All rights reserved.</p>
                <p class="mb-0"><small>Made with <i class="fas fa-heart text-danger"></i> for Ugandan Farmers</small></p>
            </div>
        </div>
    </footer>

    <!-- Scroll to Top Button -->
    <button id="scroll-top" class="btn btn-primary rounded-circle position-fixed bottom-0 end-0 m-4" style="display: none;">
        <i class="fas fa-arrow-up"></i>
    </button>

    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <!-- Custom JS -->
    <script src="{% static 'js/main.js' %}"></script>
    {% block extra_js %}{% endblock %}
</body>
</html>
"""
    with open(f"{PROJECT_NAME}/templates/base.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/base.html")
    return True

def create_index_template():
    """Homepage template"""
    content = """{% extends 'base.html' %}
{% load humanize %}

{% block title %}E-Agri Youth Hub - Empowering Youth Farmers in Luweero{% endblock %}

{% block content %}
<!-- Hero Section -->
<section class="hero-section">
    <div class="container">
        <h1 class="display-4 fade-in">Empowering Youth in Agriculture</h1>
        <p class="lead fade-in">Digital solutions for modern farming in Luweero District, Uganda</p>
        <div class="mt-4 fade-in">
            {% if not user.is_authenticated %}
            <a href="{% url 'register' %}" class="btn btn-light btn-lg me-2">
                <i class="fas fa-user-plus"></i> Get Started
            </a>
            <a href="{% url 'marketplace' %}" class="btn btn-outline-light btn-lg">
                <i class="fas fa-store"></i> Browse Market
            </a>
            {% else %}
            <a href="{% url 'dashboard' %}" class="btn btn-light btn-lg">
                <i class="fas fa-tachometer-alt"></i> Go to Dashboard
            </a>
            {% endif %}
        </div>
    </div>
</section>

<!-- Stats Section -->
<section class="py-5">
    <div class="container">
        <div class="row text-center g-4">
            <div class="col-md-4">
                <div class="card p-4 h-100">
                    <div class="stat-icon mx-auto mb-3">
                        <i class="fas fa-users fa-3x"></i>
                    </div>
                    <h3 class="stat-number">{{ farmer_count|default:"150+" }}</h3>
                    <p class="text-muted mb-0">Active Youth Farmers</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card p-4 h-100">
                    <div class="stat-icon mx-auto mb-3">
                        <i class="fas fa-store fa-3x"></i>
                    </div>
                    <h3 class="stat-number">{{ listing_count|default:"45+" }}</h3>
                    <p class="text-muted mb-0">Active Market Listings</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card p-4 h-100">
                    <div class="stat-icon mx-auto mb-3">
                        <i class="fas fa-leaf fa-3x"></i>
                    </div>
                    <h3 class="stat-number">25+</h3>
                    <p class="text-muted mb-0">Training Modules</p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Features Section -->
<section class="py-5 bg-light">
    <div class="container">
        <h2 class="text-center mb-5">Why Choose E-Agri Youth Hub?</h2>
        <div class="row g-4">
            <div class="col-md-4">
                <div class="card h-100 text-center p-4">
                    <i class="fas fa-tractor fa-4x text-success mb-3"></i>
                    <h4>Farm Management</h4>
                    <p class="text-muted">Track your farm activities, inputs, and harvests easily with our digital tools.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card h-100 text-center p-4">
                    <i class="fas fa-chart-line fa-4x text-success mb-3"></i>
                    <h4>Market Access</h4>
                    <p class="text-muted">Connect directly with buyers, get better prices, and expand your market reach.</p>
                </div>
            </div>
            <div class="col-md-4">
                <div class="card h-100 text-center p-4">
                    <i class="fas fa-graduation-cap fa-4x text-success mb-3"></i>
                    <h4>Digital Training</h4>
                    <p class="text-muted">Access modern farming techniques, best practices, and expert advice.</p>
                </div>
            </div>
        </div>
    </div>
</section>

<!-- Latest Listings -->
<section class="py-5">
    <div class="container">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2><i class="fas fa-store text-success"></i> Fresh from the Farm</h2>
            <a href="{% url 'marketplace' %}" class="btn btn-outline-success">View All <i class="fas fa-arrow-right"></i></a>
        </div>
        <div class="row">
            {% for listing in listings %}
            <div class="col-md-4 mb-4">
                <div class="card listing-card h-100">
                    {% if listing.image %}
                    <img src="{{ listing.image.url }}" class="card-img-top" alt="{{ listing.title }}">
                    {% else %}
                    <div class="card-img-top bg-light d-flex align-items-center justify-content-center" style="height: 200px;">
                        <i class="fas fa-seedling fa-4x text-success opacity-50"></i>
                    </div>
                    {% endif %}
                    <div class="card-body">
                        <span class="listing-badge">UGX {{ listing.price_per_kg|intcomma }}/kg</span>
                        <h5 class="card-title">{{ listing.title|truncatechars:30 }}</h5>
                        <p class="card-text text-muted small">
                            <i class="fas fa-map-marker-alt"></i> {{ listing.location }}<br>
                            <i class="fas fa-weight"></i> {{ listing.quantity_kg }} kg available<br>
                            <i class="fas fa-certificate"></i> Grade {{ listing.grade }}
                        </p>
                        <a href="{% url 'listing_detail' listing.id %}" class="btn btn-outline-success w-100">
                            View Details <i class="fas fa-arrow-right"></i>
                        </a>
                    </div>
                    <div class="card-footer bg-transparent">
                        <small class="text-muted">
                            <i class="far fa-clock"></i> {{ listing.listed_date|timesince }} ago
                        </small>
                    </div>
                </div>
            </div>
            {% empty %}
            <div class="col-12 text-center py-5">
                <i class="fas fa-store fa-4x text-muted mb-3"></i>
                <h4>No listings yet</h4>
                <p class="text-muted">Be the first to list your produce!</p>
                {% if user.is_authenticated %}
                <a href="{% url 'add_listing' %}" class="btn btn-success">
                    <i class="fas fa-plus"></i> List Your Produce
                </a>
                {% else %}
                <a href="{% url 'register' %}" class="btn btn-success">
                    <i class="fas fa-user-plus"></i> Register to Start Selling
                </a>
                {% endif %}
            </div>
            {% endfor %}
        </div>
    </div>
</section>

<!-- Featured Learning Content -->
<section class="py-5 bg-light">
    <div class="container">
        <div class="d-flex justify-content-between align-items-center mb-4">
            <h2><i class="fas fa-graduation-cap text-success"></i> Featured Training</h2>
            <a href="{% url 'learning_center' %}" class="btn btn-outline-success">Browse All <i class="fas fa-arrow-right"></i></a>
        </div>
        <div class="row">
            {% for item in advisory %}
            <div class="col-md-4 mb-4">
                <div class="card h-100">
                    <div class="card-body">
                        <span class="badge bg-success mb-2">{{ item.get_topic_display }}</span>
                        <h5 class="card-title">{{ item.title }}</h5>
                        <p class="card-text text-muted small">{{ item.summary|truncatechars:100 }}</p>
                        <a href="{% url 'content_detail' item.id %}" class="btn btn-link text-success p-0">
                            Read More <i class="fas fa-arrow-right"></i>
                        </a>
                    </div>
                </div>
            </div>
            {% empty %}
            <div class="col-12 text-center py-4">
                <p class="text-muted">Training materials coming soon...</p>
            </div>
            {% endfor %}
        </div>
    </div>
</section>

<!-- Call to Action -->
<section class="py-5 bg-success text-white">
    <div class="container text-center">
        <h2 class="mb-4">Ready to Transform Your Farming?</h2>
        <p class="lead mb-4">Join hundreds of youth farmers in Luweero District who are already using our platform</p>
        <a href="{% url 'register' %}" class="btn btn-light btn-lg">
            <i class="fas fa-user-plus"></i> Join Now - It's Free!
        </a>
    </div>
</section>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/index.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/index.html")
    return True

def create_login_template():
    """Login template"""
    content = """{% extends 'base.html' %}
{% load widget_tweaks %}

{% block title %}Login - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-5">
    <div class="row justify-content-center">
        <div class="col-md-6">
            <div class="card shadow">
                <div class="card-header bg-success text-white text-center py-3">
                    <h4 class="mb-0"><i class="fas fa-sign-in-alt"></i> Login to Your Account</h4>
                </div>
                <div class="card-body p-4">
                    <form method="post" class="needs-validation" novalidate>
                        {% csrf_token %}
                        <div class="mb-3">
                            <label class="form-label">Username</label>
                            <div class="input-group">
                                <span class="input-group-text"><i class="fas fa-user"></i></span>
                                <input type="text" name="username" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please enter your username.
                                </div>
                            </div>
                        </div>
                        <div class="mb-3">
                            <label class="form-label">Password</label>
                            <div class="input-group">
                                <span class="input-group-text"><i class="fas fa-lock"></i></span>
                                <input type="password" name="password" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please enter your password.
                                </div>
                            </div>
                        </div>
                        <div class="d-grid">
                            <button type="submit" class="btn btn-success btn-lg">
                                <i class="fas fa-sign-in-alt"></i> Login
                            </button>
                        </div>
                    </form>
                    <hr>
                    <div class="text-center">
                        <p class="mb-0">Don't have an account? <a href="{% url 'register' %}" class="text-success">Register here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/login.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/login.html")
    return True

def create_register_template():
    """Register template"""
    content = """{% extends 'base.html' %}

{% block title %}Register - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-5">
    <div class="row justify-content-center">
        <div class="col-md-8">
            <div class="card shadow">
                <div class="card-header bg-success text-white text-center py-3">
                    <h4 class="mb-0"><i class="fas fa-user-plus"></i> Join as a Youth Farmer</h4>
                </div>
                <div class="card-body p-4">
                    <form method="post" class="needs-validation" novalidate>
                        {% csrf_token %}
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">First Name</label>
                                <input type="text" name="first_name" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please enter your first name.
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Last Name</label>
                                <input type="text" name="last_name" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please enter your last name.
                                </div>
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Username</label>
                                <input type="text" name="username" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please choose a username.
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Email</label>
                                <input type="email" name="email" class="form-control">
                                <div class="invalid-feedback">
                                    Please enter a valid email address.
                                </div>
                            </div>
                        </div>
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Password</label>
                                <input type="password" name="password" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please enter a password.
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Confirm Password</label>
                                <input type="password" name="password2" class="form-control" required>
                                <div class="invalid-feedback">
                                    Please confirm your password.
                                </div>
                            </div>
                        </div>
                        <div class="alert alert-info">
                            <i class="fas fa-info-circle"></i> After registration, you'll create your farmer profile.
                        </div>
                        <div class="d-grid">
                            <button type="submit" class="btn btn-success btn-lg">
                                <i class="fas fa-user-plus"></i> Register
                            </button>
                        </div>
                    </form>
                    <hr>
                    <div class="text-center">
                        <p class="mb-0">Already have an account? <a href="{% url 'login' %}" class="text-success">Login here</a></p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/register.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/register.html")
    return True

def create_dashboard_template():
    """Dashboard template"""
    content = """{% extends 'base.html' %}
{% load humanize %}

{% block title %}Dashboard - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-4">
    <!-- Welcome Section -->
    <div class="d-flex justify-content-between align-items-center mb-4">
        <div>
            <h2><i class="fas fa-tachometer-alt text-success"></i> Farmer Dashboard</h2>
            <p class="text-muted">Welcome back, {{ farmer.user.get_full_name|default:farmer.user.username }}!</p>
        </div>
        <div>
            <a href="{% url 'add_activity' %}" class="btn btn-success me-2">
                <i class="fas fa-plus"></i> Log Activity
            </a>
            <a href="{% url 'add_listing' %}" class="btn btn-primary">
                <i class="fas fa-plus"></i> List Produce
            </a>
        </div>
    </div>

    <!-- Stats Cards -->
    <div class="row mb-4 g-4">
        <div class="col-md-3">
            <div class="card stat-card h-100">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6 class="text-muted mb-2">Farm Plots</h6>
                            <h2 class="stat-number mb-0">{{ plot_count }}</h2>
                            <small class="text-success">{{ total_size|default:0 }} total acres</small>
                        </div>
                        <div class="stat-icon">
                            <i class="fas fa-tractor fa-2x"></i>
                        </div>
                    </div>
                    <a href="{% url 'farm_plots' %}" class="btn btn-sm btn-outline-success mt-3">
                        View Details <i class="fas fa-arrow-right"></i>
                    </a>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card h-100">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6 class="text-muted mb-2">Activities</h6>
                            <h2 class="stat-number mb-0">{{ activity_count }}</h2>
                            <small class="text-success">Last 30 days</small>
                        </div>
                        <div class="stat-icon">
                            <i class="fas fa-calendar-check fa-2x"></i>
                        </div>
                    </div>
                    <a href="{% url 'farm_activities' %}" class="btn btn-sm btn-outline-success mt-3">
                        View All <i class="fas fa-arrow-right"></i>
                    </a>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card h-100">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6 class="text-muted mb-2">Active Listings</h6>
                            <h2 class="stat-number mb-0">{{ listing_count }}</h2>
                            <small class="text-success">UGX {{ total_value|default:0|intcomma }}</small>
                        </div>
                        <div class="stat-icon">
                            <i class="fas fa-store fa-2x"></i>
                        </div>
                    </div>
                    <a href="{% url 'my_listings' %}" class="btn btn-sm btn-outline-success mt-3">
                        Manage <i class="fas fa-arrow-right"></i>
                    </a>
                </div>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card h-100">
                <div class="card-body">
                    <div class="d-flex justify-content-between align-items-start">
                        <div>
                            <h6 class="text-muted mb-2">Total Harvest</h6>
                            <h2 class="stat-number mb-0">{{ harvest_total|floatformat:0 }} kg</h2>
                            <small class="text-success">This season</small>
                        </div>
                        <div class="stat-icon">
                            <i class="fas fa-apple-alt fa-2x"></i>
                        </div>
                    </div>
                    <a href="{% url 'harvest_records' %}" class="btn btn-sm btn-outline-success mt-3">
                        View Records <i class="fas fa-arrow-right"></i>
                    </a>
                </div>
            </div>
        </div>
    </div>

    <div class="row">
        <!-- Recent Activities -->
        <div class="col-lg-6 mb-4">
            <div class="card h-100">
                <div class="card-header d-flex justify-content-between align-items-center">
                    <h5 class="mb-0"><i class="fas fa-history"></i> Recent Activities</h5>
                    <a href="{% url 'farm_activities' %}" class="btn btn-sm btn-light">View All</a>
                </div>
                <div class="card-body">
                    {% if activities %}
                    <div class="list-group list-group-flush">
                        {% for activity in activities %}
                        <div class="list-group-item px-0">
                            <div class="d-flex justify-content-between align-items-center">
                                <div>
                                    <i class="fas fa-{% if activity.activity_type == 'PLANTING' %}seedling{% elif activity.activity_type == 'HARVESTING' %}apple-alt{% else %}tractor{% endif %} text-success me-2"></i>
                                    <strong>{{ activity.get_activity_type_display }}</strong>
                                    <br>
                                    <small class="text-muted">
                                        {{ activity.plot.plot_name }} - {{ activity.activity_date|date:"M d, Y" }}
                                    </small>
                                </div>
                                <span class="badge bg-{% if activity.status == 'COMPLETED' %}success{% elif activity.status == 'PLANNED' %}warning{% else %}secondary{% endif %}">
                                    {{ activity.get_status_display }}
                                </span>
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                    {% else %}
                    <div class="text-center py-4">
                        <i class="fas fa-calendar fa-3x text-muted mb-3"></i>
                        <p>No activities recorded yet</p>
                        <a href="{% url 'add_activity' %}" class="btn btn-success btn-sm">
                            <i class="fas fa-plus"></i> Log First Activity
                        </a>
                    </div>
                    {% endif %}
                </div>
            </div>
        </div>

        <!-- Recent Harvests -->
        <div class="col-lg-6 mb-4">
            <div class="card h-100">
                <div class="card-header d-flex justify-content-between align-items-center">
                    <h5 class="mb-0"><i class="fas fa-apple-alt"></i> Recent Harvests</h5>
                    <a href="{% url 'harvest_records' %}" class="btn btn-sm btn-light">View All</a>
                </div>
                <div class="card-body">
                    {% if harvests %}
                    <div class="list-group list-group-flush">
                        {% for harvest in harvests %}
                        <div class="list-group-item px-0">
                            <div class="d-flex justify-content-between align-items-center">
                                <div>
                                    <strong>{{ harvest.crop_variety.crop_type.name }} - {{ harvest.crop_variety.variety_name }}</strong>
                                    <br>
                                    <small class="text-muted">
                                        {{ harvest.harvest_date|date:"M d, Y" }} - {{ harvest.quantity_kg }} kg
                                    </small>
                                </div>
                                <span class="badge bg-success">
                                    {{ harvest.total_usable }} kg usable
                                </span>
                            </div>
                        </div>
                        {% endfor %}
                    </div>
                    {% else %}
                    <div class="text-center py-4">
                        <i class="fas fa-apple-alt fa-3x text-muted mb-3"></i>
                        <p>No harvests recorded yet</p>
                        <a href="{% url 'add_harvest' %}" class="btn btn-success btn-sm">
                            <i class="fas fa-plus"></i> Record Harvest
                        </a>
                    </div>
                    {% endif %}
                </div>
            </div>
        </div>
    </div>

    <!-- Notifications -->
    {% if notifications %}
    <div class="row">
        <div class="col-12 mb-4">
            <div class="card">
                <div class="card-header">
                    <h5 class="mb-0"><i class="fas fa-bell"></i> Notifications</h5>
                </div>
                <div class="card-body">
                    <div class="list-group">
                        {% for notification in notifications %}
                        <div class="list-group-item list-group-item-action">
                            <div class="d-flex w-100 justify-content-between">
                                <h6 class="mb-1">{{ notification.title }}</h6>
                                <small class="text-muted">{{ notification.created_at|timesince }} ago</small>
                            </div>
                            <p class="mb-1">{{ notification.message }}</p>
                            <small class="text-success">{{ notification.get_notification_type_display }}</small>
                        </div>
                        {% endfor %}
                    </div>
                </div>
            </div>
        </div>
    </div>
    {% endif %}

    <!-- Quick Actions -->
    <div class="row">
        <div class="col-12">
            <div class="card">
                <div class="card-header">
                    <h5 class="mb-0"><i class="fas fa-bolt"></i> Quick Actions</h5>
                </div>
                <div class="card-body">
                    <div class="row g-2">
                        <div class="col-md-3">
                            <a href="{% url 'add_plot' %}" class="btn btn-outline-success w-100">
                                <i class="fas fa-plus-circle"></i> Add Farm Plot
                            </a>
                        </div>
                        <div class="col-md-3">
                            <a href="{% url 'add_harvest' %}" class="btn btn-outline-success w-100">
                                <i class="fas fa-apple-alt"></i> Record Harvest
                            </a>
                        </div>
                        <div class="col-md-3">
                            <a href="{% url 'add_listing' %}" class="btn btn-outline-success w-100">
                                <i class="fas fa-tag"></i> List Produce
                            </a>
                        </div>
                        <div class="col-md-3">
                            <a href="{% url 'reports' %}" class="btn btn-outline-success w-100">
                                <i class="fas fa-chart-bar"></i> View Reports
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/dashboard.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/dashboard.html")
    return True

def create_create_profile_template():
    """Create farmer profile template"""
    content = """{% extends 'base.html' %}

{% block title %}Create Farmer Profile - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-5">
    <div class="row justify-content-center">
        <div class="col-md-8">
            <div class="card shadow">
                <div class="card-header bg-success text-white text-center py-3">
                    <h4 class="mb-0"><i class="fas fa-user-plus"></i> Complete Your Farmer Profile</h4>
                </div>
                <div class="card-body p-4">
                    <div class="alert alert-info">
                        <i class="fas fa-info-circle"></i> Please provide your farming details to complete registration.
                    </div>
                    <form method="post" class="needs-validation" novalidate>
                        {% csrf_token %}
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Phone Number</label>
                                <div class="input-group">
                                    <span class="input-group-text"><i class="fas fa-phone"></i></span>
                                    <input type="tel" name="phone" class="form-control" placeholder="+256..." required>
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Date of Birth</label>
                                <div class="input-group">
                                    <span class="input-group-text"><i class="fas fa-calendar"></i></span>
                                    <input type="date" name="date_of_birth" class="form-control" required>
                                </div>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Gender</label>
                                <select name="gender" class="form-select" required>
                                    <option value="">Select Gender</option>
                                    <option value="M">Male</option>
                                    <option value="F">Female</option>
                                    <option value="O">Other</option>
                                </select>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Education Level</label>
                                <select name="education_level" class="form-select" required>
                                    <option value="">Select Education</option>
                                    <option value="NONE">No Formal Education</option>
                                    <option value="PRIMARY">Primary</option>
                                    <option value="OLEVEL">O-Level</option>
                                    <option value="ALEVEL">A-Level</option>
                                    <option value="DIPLOMA">Diploma</option>
                                    <option value="DEGREE">Bachelor's Degree</option>
                                </select>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-4 mb-3">
                                <label class="form-label">District</label>
                                <input type="text" name="district" class="form-control" value="Luweero" readonly>
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Sub-county</label>
                                <input type="text" name="subcounty" class="form-control" placeholder="e.g., Luweero Town Council">
                            </div>
                            <div class="col-md-4 mb-3">
                                <label class="form-label">Village</label>
                                <input type="text" name="village" class="form-control" placeholder="e.g., Kikyusa" required>
                            </div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Total Farm Size (acres)</label>
                                <div class="input-group">
                                    <span class="input-group-text"><i class="fas fa-ruler-combined"></i></span>
                                    <input type="number" name="total_farm_size" class="form-control" step="0.01" min="0" value="0">
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Years of Farming Experience</label>
                                <div class="input-group">
                                    <span class="input-group-text"><i class="fas fa-clock"></i></span>
                                    <input type="number" name="years_farming" class="form-control" min="0" value="0">
                                </div>
                            </div>
                        </div>
                        
                        <div class="mb-3">
                            <label class="form-label">Primary Farming Activity</label>
                            <input type="text" name="primary_activity" class="form-control" placeholder="e.g., Maize farming, Vegetable production">
                        </div>
                        
                        <div class="d-grid">
                            <button type="submit" class="btn btn-success btn-lg">
                                <i class="fas fa-save"></i> Save Profile
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/create_profile.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/create_profile.html")
    return True

def create_marketplace_template():
    """Marketplace template"""
    content = """{% extends 'base.html' %}
{% load humanize %}

{% block title %}Marketplace - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-4">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <div>
            <h2><i class="fas fa-store text-success"></i> Marketplace</h2>
            <p class="text-muted">Fresh produce directly from youth farmers in Luweero</p>
        </div>
        {% if user.is_authenticated %}
        <a href="{% url 'add_listing' %}" class="btn btn-success">
            <i class="fas fa-plus"></i> Sell Your Produce
        </a>
        {% endif %}
    </div>

    <!-- Search and Filter -->
    <div class="card mb-4">
        <div class="card-body">
            <form method="get" class="row g-3">
                <div class="col-md-3">
                    <div class="input-group">
                        <span class="input-group-text"><i class="fas fa-search"></i></span>
                        <input type="text" name="q" class="form-control" placeholder="Search produce..." value="{{ request.GET.q }}">
                    </div>
                </div>
                <div class="col-md-2">
                    <select name="crop" class="form-select">
                        <option value="">All Crops</option>
                        {% for crop in crop_types %}
                        <option value="{{ crop.name }}" {% if request.GET.crop == crop.name %}selected{% endif %}>
                            {{ crop.name }}
                        </option>
                        {% endfor %}
                    </select>
                </div>
                <div class="col-md-2">
                    <select name="location" class="form-select">
                        <option value="">All Locations</option>
                        <option value="Luweero" {% if request.GET.location == 'Luweero' %}selected{% endif %}>Luweero</option>
                    </select>
                </div>
                <div class="col-md-2">
                    <div class="input-group">
                        <span class="input-group-text">UGX</span>
                        <input type="number" name="max_price" class="form-control" placeholder="Max price" value="{{ request.GET.max_price }}">
                    </div>
                </div>
                <div class="col-md-2">
                    <div class="form-check mt-2">
                        <input class="form-check-input" type="checkbox" name="organic" id="organic" {% if request.GET.organic %}checked{% endif %}>
                        <label class="form-check-label" for="organic">
                            <i class="fas fa-leaf text-success"></i> Organic Only
                        </label>
                    </div>
                </div>
                <div class="col-md-1">
                    <button type="submit" class="btn btn-primary w-100">
                        <i class="fas fa-filter"></i>
                    </button>
                </div>
            </form>
        </div>
    </div>

    <!-- Results Summary -->
    <div class="d-flex justify-content-between align-items-center mb-3">
        <p class="text-muted mb-0">Found {{ total_listings }} active listing{{ total_listings|pluralize }}</p>
        <div class="btn-group">
            <button type="button" class="btn btn-outline-secondary btn-sm active">
                <i class="fas fa-th-large"></i> Grid
            </button>
            <button type="button" class="btn btn-outline-secondary btn-sm">
                <i class="fas fa-list"></i> List
            </button>
        </div>
    </div>

    <!-- Listings Grid -->
    <div class="row">
        {% for listing in listings %}
        <div class="col-md-4 mb-4">
            <div class="card listing-card h-100">
                <div class="position-relative">
                    {% if listing.image %}
                    <img src="{{ listing.image.url }}" class="card-img-top" alt="{{ listing.title }}" style="height: 200px; object-fit: cover;">
                    {% else %}
                    <div class="card-img-top bg-light d-flex align-items-center justify-content-center" style="height: 200px;">
                        <i class="fas fa-seedling fa-4x text-success opacity-50"></i>
                    </div>
                    {% endif %}
                    <span class="listing-badge">
                        UGX {{ listing.price_per_kg|intcomma }}/kg
                    </span>
                    {% if listing.organic_certified %}
                    <span class="badge bg-success position-absolute top-0 start-0 m-2">
                        <i class="fas fa-leaf"></i> Organic
                    </span>
                    {% endif %}
                </div>
                <div class="card-body">
                    <h5 class="card-title">{{ listing.title|truncatechars:40 }}</h5>
                    <p class="card-text">
                        <small class="text-muted d-block">
                            <i class="fas fa-user"></i> {{ listing.farmer.user.get_full_name|default:listing.farmer.user.username }}
                        </small>
                        <small class="text-muted d-block">
                            <i class="fas fa-map-marker-alt"></i> {{ listing.location }}
                        </small>
                        <small class="text-muted d-block">
                            <i class="fas fa-weight"></i> {{ listing.quantity_kg }} kg available
                        </small>
                        <small class="text-muted d-block">
                            <i class="fas fa-certificate"></i> Grade {{ listing.grade }}
                        </small>
                    </p>
                    <div class="d-grid">
                        <a href="{% url 'listing_detail' listing.id %}" class="btn btn-outline-success">
                            View Details <i class="fas fa-arrow-right"></i>
                        </a>
                    </div>
                </div>
                <div class="card-footer bg-transparent">
                    <small class="text-muted">
                        <i class="far fa-clock"></i> Listed {{ listing.listed_date|timesince }} ago
                    </small>
                    <small class="text-muted float-end">
                        <i class="fas fa-eye"></i> {{ listing.view_count }}
                    </small>
                </div>
            </div>
        </div>
        {% empty %}
        <div class="col-12 text-center py-5">
            <i class="fas fa-store fa-4x text-muted mb-3"></i>
            <h4>No listings found</h4>
            <p class="text-muted">Try adjusting your search filters or be the first to list your produce!</p>
            {% if user.is_authenticated %}
            <a href="{% url 'add_listing' %}" class="btn btn-success">
                <i class="fas fa-plus"></i> List Your Produce
            </a>
            {% else %}
            <a href="{% url 'register' %}" class="btn btn-success">
                <i class="fas fa-user-plus"></i> Register to Start Selling
            </a>
            {% endif %}
        </div>
        {% endfor %}
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/marketplace.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/marketplace.html")
    return True

def create_add_plot_template():
    """Add farm plot template"""
    content = """{% extends 'base.html' %}

{% block title %}Add Farm Plot - E-Agri Youth Hub{% endblock %}

{% block content %}
<div class="container py-4">
    <div class="row justify-content-center">
        <div class="col-md-8">
            <div class="card shadow">
                <div class="card-header bg-success text-white">
                    <h4 class="mb-0"><i class="fas fa-plus-circle"></i> Add New Farm Plot</h4>
                </div>
                <div class="card-body p-4">
                    <form method="post" class="needs-validation" novalidate>
                        {% csrf_token %}
                        <div class="mb-3">
                            <label class="form-label">Plot Name</label>
                            <div class="input-group">
                                <span class="input-group-text"><i class="fas fa-tag"></i></span>
                                <input type="text" name="plot_name" class="form-control" placeholder="e.g., Garden 1, Field A" required>
                            </div>
                            <div class="form-text">Give your plot a descriptive name</div>
                        </div>
                        
                        <div class="row">
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Size (acres)</label>
                                <div class="input-group">
                                    <span class="input-group-text"><i class="fas fa-ruler-combined"></i></span>
                                    <input type="number" name="size_acres" class="form-control" step="0.01" min="0.01" required>
                                </div>
                            </div>
                            <div class="col-md-6 mb-3">
                                <label class="form-label">Soil Type</label>
                                <select name="soil_type" class="form-select">
                                    <option value="">Select Soil Type</option>
                                    <option value="LOAM">Loam</option>
                                    <option value="CLAY">Clay</option>
                                    <option value="SANDY">Sandy</option>
                                    <option value="SILT">Silt</option>
                                    <option value="PEAT">Peat</option>
                                </select>
                            </div>
                        </div>
                        
                        <div class="mb-3">
                            <label class="form-label">Village</label>
                            <div class="input-group">
                                <span class="input-group-text"><i class="fas fa-map-marker-alt"></i></span>
                                <input type="text" name="village" class="form-control" placeholder="e.g., Kikyusa, Butuntumula" required>
                            </div>
                            <div class="form-text">Enter the village where this plot is located</div>
                        </div>
                        
                        <hr class="my-4">
                        
                        <div class="d-flex justify-content-between">
                            <a href="{% url 'farm_plots' %}" class="btn btn-outline-secondary">
                                <i class="fas fa-arrow-left"></i> Cancel
                            </a>
                            <button type="submit" class="btn btn-success">
                                <i class="fas fa-save"></i> Save Plot
                            </button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</div>
{% endblock %}
"""
    with open(f"{PROJECT_NAME}/templates/add_plot.html", 'w') as f:
        f.write(content)
    print("  ✅ Created: templates/add_plot.html")
    return True

# ===========================================================
# STEP 19: CREATE SAMPLE DATA LOADER
# ===========================================================

def create_sample_data_loader():
    """Create management command to load sample data"""
    content = """# core/management/commands/load_sample_data.py
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import date, timedelta
from core.models import *
import random

class Command(BaseCommand):
    help = 'Loads sample data for testing'

    def handle(self, *args, **kwargs):
        self.stdout.write('Loading sample data...')
        
        # Create districts
        district, _ = District.objects.get_or_create(
            name='Luweero',
            defaults={'code': 'LW', 'region': 'Central'}
        )
        
        # Create subcounty
        subcounty, _ = SubCounty.objects.get_or_create(
            district=district,
            name='Luweero Town Council'
        )
        
        # Create villages
        villages = ['Kikyusa', 'Butuntumula', 'Zirobwe', 'Bamunanika', 'Katikamu']
        for village_name in villages:
            Village.objects.get_or_create(
                subcounty=subcounty,
                name=village_name
            )
        
        # Create crop types
        crops = [
            {'name': 'Maize', 'category': 'CEREAL', 'days': 120},
            {'name': 'Beans', 'category': 'LEGUME', 'days': 90},
            {'name': 'Tomatoes', 'category': 'VEGETABLE', 'days': 75},
            {'name': 'Cassava', 'category': 'ROOT', 'days': 180},
            {'name': 'Coffee', 'category': 'CASH', 'days': 365},
        ]
        
        for crop in crops:
            crop_type, _ = CropType.objects.get_or_create(
                name=crop['name'],
                defaults={
                    'category': crop['category'],
                    'growing_season_days': crop['days']
                }
            )
            
            # Create varieties
            if crop['name'] == 'Maize':
                CropVariety.objects.get_or_create(
                    crop_type=crop_type,
                    variety_name='Longe 5',
                    defaults={'maturity_days': 120, 'yield_potential': '3-4 tons/ha'}
                )
            elif crop['name'] == 'Beans':
                CropVariety.objects.get_or_create(
                    crop_type=crop_type,
                    variety_name='NABE 15',
                    defaults={'maturity_days': 90, 'yield_potential': '1.5-2 tons/ha'}
                )
        
        # Create advisory content
        advisory_data = [
            {
                'title': 'Modern Maize Farming Techniques',
                'content_type': 'ARTICLE',
                'topic': 'CROP_PROD',
                'summary': 'Learn best practices for maize farming in Luweero',
                'content': 'Maize is a staple crop in Uganda...',
                'is_featured': True
            },
            {
                'title': 'Soil Testing and Management',
                'content_type': 'VIDEO',
                'topic': 'SOIL',
                'summary': 'How to test and improve your soil fertility',
                'content': 'Video content about soil management...',
                'is_featured': True
            },
            {
                'title': 'Organic Pest Control Methods',
                'content_type': 'ARTICLE',
                'topic': 'PEST',
                'summary': 'Natural ways to control pests without chemicals',
                'content': 'Learn about integrated pest management...',
                'is_featured': False
            }
        ]
        
        for data in advisory_data:
            AdvisoryContent.objects.get_or_create(
                title=data['title'],
                defaults=data
            )
        
        # Create weather alert
        WeatherAlert.objects.get_or_create(
            title='Heavy Rainfall Expected',
            alert_type='RAINFALL',
            severity='MODERATE',
            description='Expect heavy rainfall in Luweero district over the next 3 days',
            recommended_actions='Prepare drainage systems and protect harvested produce',
            start_date=date.today(),
            end_date=date.today() + timedelta(days=3),
            is_active=True
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully loaded sample data'))
"""
    with open(f"{PROJECT_NAME}/core/management/commands/load_sample_data.py", 'w') as f:
        f.write(content)
    print("  ✅ Created: sample data loader")

# ===========================================================
# STEP 20: INSTALL DEPENDENCIES AND SETUP
# ===========================================================

def install_dependencies():
    """Install required Python packages"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "-r", f"{PROJECT_NAME}/requirements.txt"])
        print("  ✅ Dependencies installed successfully")
    except Exception as e:
        print(f"  ⚠️  Could not install dependencies: {e}")
        print("  Please run: pip install -r eagri_system/requirements.txt")

def run_django_commands():
    """Run Django migrations and create superuser"""
    print("\n⚙️  Setting up Django...")
    
    # Change to project directory
    os.chdir(PROJECT_NAME)
    
    try:
        # Run migrations
        print("  Running migrations...")
        subprocess.check_call([sys.executable, "manage.py", "makemigrations"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.check_call([sys.executable, "manage.py", "migrate"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("  ✅ Migrations complete")
        
        # Create superuser
        if CREATE_SUPERUSER:
            print("  Creating admin user...")
            # Set up Django environment
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'eagri.settings')
            django.setup()
            from django.contrib.auth import get_user_model
            User = get_user_model()
            if not User.objects.filter(username=ADMIN_USERNAME).exists():
                User.objects.create_superuser(
                    username=ADMIN_USERNAME,
                    email=ADMIN_EMAIL,
                    password=ADMIN_PASSWORD
                )
                print(f"  ✅ Superuser created: {ADMIN_USERNAME} / {ADMIN_PASSWORD}")
            else:
                print(f"  ℹ️  Superuser '{ADMIN_USERNAME}' already exists")
        
        # Load sample data
        if LOAD_SAMPLE_DATA:
            print("  Loading sample data...")
            try:
                subprocess.check_call([sys.executable, "manage.py", "load_sample_data"], 
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                print("  ✅ Sample data loaded")
            except:
                print("  ℹ️  Sample data already loaded or not available")
        
        # Collect static files
        print("  Collecting static files...")
        subprocess.check_call([sys.executable, "manage.py", "collectstatic", "--noinput"], 
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("  ✅ Static files collected")
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
    
    # Change back
    os.chdir('..')

def start_server():
    """Start the Django development server"""
    print("\n🚀 Starting development server...")
    print(f"   Access the application at: http://127.0.0.1:{PORT}")
    print("   Press Ctrl+C to stop the server\n")
    
    os.chdir(PROJECT_NAME)
    
    # Open browser
    webbrowser.open(f'http://127.0.0.1:{PORT}')
    
    try:
        subprocess.run([sys.executable, "manage.py", "runserver", f"{PORT}"])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
    except Exception as e:
        print(f"❌ Error: {e}")

# ===========================================================
# STEP 21: MAIN EXECUTION
# ===========================================================

def main():
    """Main execution function"""
    print(SETUP_COMPLETE_MESSAGE)
    
    # Create project structure
    create_project_structure()
    
    # Create all files
    create_requirements()
    create_env_file()
    create_manage_py()
    create_settings()
    create_main_urls()
    create_wsgi()
    create_asgi()
    create_models()
    create_admin()
    create_views()
    create_core_urls()
    create_api_urls()
    create_serializers()
    create_api_views()
    create_apps()
    create_css()
    create_js()
    create_base_template()
    create_index_template()
    create_login_template()
    create_register_template()
    create_create_profile_template()
    create_dashboard_template()
    create_marketplace_template()
    create_add_plot_template()
    create_sample_data_loader()
    
    # Install dependencies and setup Django
    install_dependencies()
    run_django_commands()
    
    # Show completion message
    print("\n" + "="*60)
    print(SETUP_COMPLETE_MESSAGE)
    print("="*60 + "\n")
    
    # Start server
    start_server()

if __name__ == "__main__":
    main()