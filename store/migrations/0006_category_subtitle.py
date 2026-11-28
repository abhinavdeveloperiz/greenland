from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('store', '0005_cart_wishlist_cartitem_wishlistitem'),
    ]

    operations = [
        migrations.AddField(
            model_name='category',
            name='subtitle',
            field=models.CharField(blank=True, help_text='Optional subtitle shown on the homepage category card', max_length=255, null=True),
        ),
    ]
