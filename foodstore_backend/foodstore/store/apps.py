from django.apps import AppConfig

class StoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'foodstore.store'
    verbose_name = 'Store Management'
    
    def ready(self):
        import foodstore.store.signals
