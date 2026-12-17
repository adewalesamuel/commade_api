from environs import Env

env = Env()
env.read_env()

app = {
    'API_PREFIX': env._environ.get('APP_API_PREFIX', '')
}

db = {
    'HOSTNAME': env._environ.get('DB_HOSTNAME', 'localhost'),
    'USERNAME': env._environ.get('DB_USERNAME', 'root'),
    'PASSWORD': env._environ.get('DB_PASSWORD', ''),
    'DATABASE': env._environ.get('DB_DATABASE', ''),
    'POOL_SIZE': env._environ.get('DB_POOL_SIZE', 100),
    'MAX_OVERFLOW': env._environ.get('DB_MAX_OVERFLOW', 10)
}

mail = {
    'FROM': env._environ.get('MAIL_FROM', '')
}

jwt = {
    'SECRET_KEY': env._environ.get('JWT_SECRET_KEY', 'secret'),
    'EXPIRATION_DAYS': env._environ.get('JWT_EXPIRATION_DAYS', 3)
}