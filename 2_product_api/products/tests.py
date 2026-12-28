from rest_framework.test import APITestCase
from .models import Product

class ProductTests(APITestCase):
    def setUp(self):
        self.data = {"name": "Pen", "description": "Blue", "price": "10.00",
                     "stock_quantity": 5, "category": "Stationery"}
        self.product = Product.objects.create(**self.data)
        self.url = f"/api/products/{self.product.id}/"

    def test_create(self):
        response = self.client.post("/api/products/", self.data)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Product.objects.count(), 2)

    def test_list_and_detail(self):
        self.assertEqual(len(self.client.get("/api/products/").data), 1)
        self.assertEqual(self.client.get(self.url).data["name"], "Pen")

    def test_update(self):
        response = self.client.put(self.url, {**self.data, "name": "Pencil"})
        self.assertEqual(response.status_code, 200)
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, "Pencil")

    def test_delete(self):
        self.assertEqual(self.client.delete(self.url).status_code, 204)
        self.assertFalse(Product.objects.exists())

    def test_invalid_price(self):
        for price in ["-1", "0"]:
            response = self.client.post("/api/products/", {**self.data, "price": price})
            self.assertEqual(response.status_code, 400)
