from django.apps import AppConfig


class MallConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mall'

    def ready(self):
        # Every save or delete of mall content asks the website to refresh its cache (mall/revalidate.py).
        from django.db.models.signals import post_delete, post_save

        from . import models, revalidate

        for model in (models.MallInfo, models.Floor, models.Zone, models.Category,
                      models.Store, models.StorePhoto, models.Product, models.Promotion):
            post_save.connect(revalidate.on_change, sender=model, dispatch_uid=f"revalidate-save-{model.__name__}")
            post_delete.connect(revalidate.on_change, sender=model, dispatch_uid=f"revalidate-delete-{model.__name__}")
        revalidate.warn_if_misconfigured()
