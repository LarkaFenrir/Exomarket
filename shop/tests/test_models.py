from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from shop.models import Item, Cart, Transaction

User = get_user_model()

class ShopModelsTest(TestCase):

    def setUp(self):
        self.seller = User.objects.create_user(
            username = 'test_seller',
            password = '1234'
        )
        self.buyer = User.objects.create_user(
            username = 'test_buyer',
            password = '5678'
        )
        
        self.image = SimpleUploadedFile(
            name = 'test_image.jpg',
            content = b'image_content',
            content_type = 'image/jpeg'
        )

        self.item = Item.objects.create(
            name = 'test_item',
            description = 'test_description',
            price = 12.30,
            image = self.image,
            category = 'Test',
            seller = self.seller,
            available = True
        )
    
    def test_item_creation(self):
        self.assertEqual(self.item.name, 'test_item')
        self.assertEqual(self.item.price, 12.30)
        self.assertTrue(self.item.available)
        self.assertEqual(self.item.seller, self.seller)

    def test_cart_creation(self):
        cart = Cart.objects.create(user=self.buyer)
        self.assertEqual(cart.user, self.buyer)
        self.assertEqual(cart.items.count(), 0)
    
    def test_cart_add_item_and_total_price(self):
        cart = Cart.objects.create(user=self.buyer)
        cart.items.add(self.item)
        self.assertIn(self.item, cart.items.all())
        self.assertEqual(cart.total_price(), 12.30)

    def test_transaction_creation(self):
        transaction = Transaction.objects.create(
            buyer = self.buyer,
            seller = self.seller,
            item = self.item,
            status = 'Completed'
        )
        self.assertEqual(transaction.buyer , self.buyer)
        self.assertEqual(transaction.seller , self.seller)
        self.assertEqual(transaction.item , self.item)
        self.assertEqual(transaction.status, 'Completed')

    def test_transaction_str_and_date(self):
        transaction = Transaction.objects.create(
            buyer = self.buyer,
            seller = self.seller,
            item = self.item,
            status = 'In progress'
        )
        self.assertEqual(transaction.status, 'In progress')
        self.assertIsNotNone(transaction.transaction_date)