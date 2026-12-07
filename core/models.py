from django.contrib.auth.hashers import check_password, identify_hasher, make_password
from django.db import models


class Admin(models.Model):
    """Application admin account with a hashed password."""

    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)
    email = models.EmailField(unique=True)

    class Meta:
        verbose_name = 'Admin'
        verbose_name_plural = 'Admins'

    def set_password(self, raw_password):
        """Hash and set the raw password."""
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """Verify a raw password against the stored hash."""
        return check_password(raw_password, self.password)

    def save(self, *args, **kwargs):
        if self.password:
            try:
                identify_hasher(self.password)
            except ValueError:
                self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.username
