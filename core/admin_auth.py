from django.contrib.auth.hashers import make_password, check_password

def _init_admin_config():
    """Ensure the default password exists in the DB if none is set."""
    from .models import AdminConfiguration
    config = AdminConfiguration.get_config()
    if not config.password_hash:
        config.password_hash = make_password('1234567890')
        config.save()
    return config

def check_admin_password(password):
    """Verify the provided password against the stored hash in the database configuration."""
    config = _init_admin_config()
    return check_password(password, config.password_hash)

def set_admin_password(new_password):
    """Hash and save the new password to the database configuration."""
    config = _init_admin_config()
    config.password_hash = make_password(new_password)
    config.save()
