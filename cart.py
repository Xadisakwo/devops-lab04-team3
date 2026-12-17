def calculate_cart_total(items):
  total = 0
  for item in items:
    if "price" not in item or "qty" not in item:
      raise ValueError("ข้อมูลสินค้าไม่ครบ (ต้องมี 'price' และ 'qty')")
    if item["price"] < 0 or item["qty"] < 0:
      raise ValueError("ราคาและจำนวนสินค้าต้องไม่ติดลบ")
    total += item["price"] * item["qty"]
  return total


def average_price(items):
  if not items:
    return 0
  total_qty = sum(item["qty"] for item in items)
  if total_qty == 0:
    return 0
  return calculate_cart_total(items) / total_qty