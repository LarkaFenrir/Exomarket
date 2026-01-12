from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from shop.models import Item, Cart

User = get_user_model()

class ShopViewsTest(TestCase):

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
            seller = self.seller
        )

        self.home_url = reverse('shop:home')
        self.items_url = reverse('shop:items')
        self.my_shop_url = reverse('shop:my-shop')
        self.cart_url = reverse('shop:shopping-cart')
        self.item_detail_url = reverse('shop:item-detail', args=[self.item.id])
        self.add_to_cart_url = reverse(
            'shop:add-item-to-shopping-cart',
            args=[self.item.id]
        )
        self.remove_from_cart_url = reverse(
            'shop:remove-item-from-shopping-cart',
            args=[self.item.id]
        )

        self.client = Client()

    def test_home(self):
        response = self.client.get(self.home_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/home.html')
    
    def test_items(self):
        response = self.client.get(self.items_url)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'test_item')
    
    def test_item_detail(self):
        response = self.client.get(self.item_detail_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/item_detail.html')
        self.assertContains(response, self.item.name)
    
    def test_my_shop_not_logged_in(self):
        response = self.client.get(self.my_shop_url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            reverse('user:login') + '?next=' + self.my_shop_url
        )

    def test_my_shop_logged_in(self):
        self.client.login(
            username='test_seller',
            password='1234'
        )
        response = self.client.get(self.my_shop_url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'shop/my_shop.html')
        self.assertContains(response, 'test_item')

    def test_shopping_cart_no_logged_in(self):
        response = self.client.get(self.cart_url)
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response,
            reverse('user:login') + '?next=' + self.cart_url
        )
    
    def test_add_item_to_cart(self):
        self.client.login(
            username = 'test_buyer',
            password = '5678'
        )
        response = self.client.get(self.add_to_cart_url)
        self.assertEqual(response.status_code, 302)
        
        cart = Cart.objects.get(user=self.buyer)
        self.assertIn(self.item, cart.items.all())

    def test_remove_item_from_cart(self):
        self.client.login(
            username = 'test_buyer',
            password = '5678'
        )
        cart = Cart.objects.create(user=self.buyer)
        cart.items.add(self.item)

        response = self.client.get(self.remove_from_cart_url)
        self.assertEqual(response.status_code, 302)

        cart.refresh_from_db()
        self.assertNotIn(self.item, cart.items.all())
