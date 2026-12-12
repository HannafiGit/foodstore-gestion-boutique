import pytest
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from decimal import Decimal
from foodstore.store.models import Category, Product, Customer, Order, OrderItem, Payment

class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Fruits et Légumes",
            description="Produits frais"
        )
    
    def test_category_creation(self):
        self.assertEqual(self.category.name, "Fruits et Légumes")
        self.assertTrue(self.category.is_active)
    
    def test_category_str(self):
        self.assertEqual(str(self.category), "Fruits et Légumes")


class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name="Fruits")
        self.product = Product.objects.create(
            code="PROD001",
            name="Banane",
            category=self.category,
            purchase_price=Decimal('100.00'),
            selling_price=Decimal('150.00'),
            quantity=100,
            unit='kg'
        )
    
    def test_product_creation(self):
        self.assertEqual(self.product.code, "PROD001")
        self.assertEqual(self.product.name, "Banane")
    
    def test_profit_margin(self):
        expected_margin = ((Decimal('150.00') - Decimal('100.00')) / Decimal('100.00')) * 100
        self.assertEqual(self.product.profit_margin, 50.0)
    
    def test_low_stock(self):
        self.product.quantity = 5
        self.product.min_stock_level = 10
        self.product.save()
        self.assertTrue(self.product.is_low_stock)


class CustomerModelTest(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(
            first_name="Jean",
            last_name="Dupont",
            phone="0000000001",
            email="jean@example.com"
        )
    
    def test_customer_creation(self):
        self.assertEqual(self.customer.full_name, "Jean Dupont")
        self.assertEqual(self.customer.loyalty_points, 0)
    
    def test_customer_str(self):
        self.assertEqual(str(self.customer), "Jean Dupont")


class OrderModelTest(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(
            first_name="Jean",
            last_name="Dupont",
            phone="0000000001"
        )
        self.category = Category.objects.create(name="Fruits")
        self.product = Product.objects.create(
            code="PROD001",
            name="Banane",
            category=self.category,
            purchase_price=Decimal('100.00'),
            selling_price=Decimal('150.00'),
            quantity=100
        )
        self.order = Order.objects.create(
            order_number="ORD-20240101-0001",
            customer=self.customer,
            subtotal=Decimal('300.00'),
            total=Decimal('300.00')
        )
        self.order_item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=2,
            unit_price=Decimal('150.00')
        )
    
    def test_order_creation(self):
        self.assertEqual(self.order.order_number, "ORD-20240101-0001")
        self.assertEqual(self.order.status, 'pending')
    
    def test_order_item_total(self):
        self.assertEqual(
            self.order_item.total,
            Decimal('300.00')
        )


class OrderDetailViewTest(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="order-view-user", password="test")
        self.client.force_login(user)
        customer = Customer.objects.create(
            first_name="Jean",
            last_name="Dupont",
            phone="0000000001"
        )
        self.order = Order.objects.create(
            order_number="ORD-VIEW-0001",
            customer=customer,
            subtotal=Decimal('300.00'),
            total=Decimal('300.00')
        )

    def test_order_detail_renders_payment_link(self):
        response = self.client.get(reverse("web:order_detail", kwargs={"pk": self.order.pk}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            reverse("web:payment_create", kwargs={"order_id": self.order.pk})
        )


class WebFormRedirectTest(TestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="form-user", password="test")
        self.client.force_login(user)
        self.category = Category.objects.create(name="Fruits")

    def test_create_and_update_product_redirect(self):
        data = {
            "code": "TEST001",
            "name": "Banane",
            "category": str(self.category.pk),
            "purchase_price": "100",
            "selling_price": "150",
            "quantity": "20",
            "min_stock_level": "5",
            "unit": "kg",
            "is_active": "on",
        }
        response = self.client.post(reverse("web:product_create"), data)
        self.assertRedirects(response, reverse("web:product_list"))

        product = Product.objects.get(code="TEST001")
        data["name"] = "Mangue"
        response = self.client.post(reverse("web:product_update", args=[product.pk]), data)
        self.assertRedirects(response, reverse("web:product_detail", args=[product.pk]))
        product.refresh_from_db()
        self.assertEqual(product.name, "Mangue")

    def test_create_and_update_customer_redirect(self):
        data = {
            "first_name": "Client",
            "last_name": "Test",
            "phone": "0000000001",
            "is_active": "on",
        }
        response = self.client.post(reverse("web:customer_create"), data)
        self.assertRedirects(response, reverse("web:customer_list"))

        customer = Customer.objects.get(phone="0000000001")
        data["last_name"] = "Modifie"
        response = self.client.post(reverse("web:customer_update", args=[customer.pk]), data)
        self.assertRedirects(response, reverse("web:customer_detail", args=[customer.pk]))
        customer.refresh_from_db()
        self.assertEqual(customer.last_name, "Modifie")


@pytest.mark.django_db
class PaymentTest:
    def test_payment_creation(self):
        customer = Customer.objects.create(
            first_name="Test",
            last_name="User",
            phone="0000000001"
        )
        order = Order.objects.create(
            order_number="ORD-TEST",
            customer=customer,
            subtotal=Decimal('1000.00'),
            total=Decimal('1000.00')
        )
        payment = Payment.objects.create(
            order=order,
            amount=Decimal('500.00'),
            method='cash',
            status='completed'
        )
        assert payment.order == order
        assert payment.amount == Decimal('500.00')
