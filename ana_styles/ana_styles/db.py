import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# configuraciones para la base de datos mysql
MYSQL = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'ana_styles',
        'USER': 'root',
        'PASSWORD': 'oscarmontoya119',
        'HOST': 'localhost', 
        'PORT': '3306',
		'OPTIONS': {'init_command': "SET sql_mode='STRICT_TRANS_TABLES'"},
    }
}