from js import document

restaurant_name = "Clash Cookies"
# this is a string data type and it uses my own restaurant name

owner_name = "John Vincent T. Ligas"
# string data type that says owner's name

year_established = 2025
# integer data type of the year established

popular_item_price = 150.75
# float data type to display decimals for the popular item price

has_delivery = True
# boolean data type to state it has delivery

product_names = ["Mini Cookie", "Butterfly Surprise", "Goblin Delight"]
# list data type to display a list of product names

business_hours = {
    "Monday": "9 AM - 9 PM",
    "Tuesday": "9 AM - 9 PM",
    "Wednesday": "9 AM - 9 PM",
    "Thursday": "9 AM - 9 PM",
    "Friday": "9 AM - 10 PM",
    "Saturday": "10 AM - 10 PM",
    "Sunday": "10 AM - 8 PM"
}
# dictionary data type to show a list while specifying business hours

menu_prices = {
    "Mini Cookie": 50.00,
    "Butterfly Surprise": 120.00,
    "Goblin Delight": 150.75
}
# dictionary data type again to show specific prices for the items 

common_allergens = {
    "Mini Cookie": ["gluten", "dairy"],
    "Butterfly Surprise": ["nuts", "eggs"],
    "Goblin Delight": ["soy", "peanuts"]
}
# dictionary data to show the allergies associated with each product 

tax_rate = 0.12
# float data type to indicate the decimal for a more accurate tax rate

# Owner info using string concatenation
owner_info = (
    "<h2>About Us</h2>"
    "<p><b>Owner:</b> " + owner_name + "</p>"
    "<p><b>Established:</b> " + str(year_established) + "</p>"
    "<p><b>Popular Item Price:</b> ₱" + str(popular_item_price) + "</p>"
    "<p><b>Delivery:</b> " + ("Yes" if has_delivery else "No") + "</p>"
    "<p><b>Tax Rate:</b> " + str(tax_rate * 100) + "%</p>"
)
document.getElementById("owner-info").innerHTML = owner_info

# Business hours
hours_html = "<h2>Business Hours</h2><ul>"
for day, hours in business_hours.items():
    hours_html += "<li><b>" + day + ":</b> " + hours + "</li>"
hours_html += "</ul>"
document.getElementById("business-hours").innerHTML = hours_html

# Menu
menu_html = "<h2>Menu</h2><ul>"
for item in product_names:
    price = menu_prices.get(item, "N/A")
    menu_html += "<li><b>" + item + ":</b> ₱" + str(price) + "</li>"
menu_html += "</ul>"
document.getElementById("menu").innerHTML = menu_html

# Allergens
allergen_html = "<h2>Common Allergens</h2><ul>"
for item, allergens in common_allergens.items():
    allergen_html += "<li><b>" + item + ":</b> " + ", ".join(allergens) + "</li>"
allergen_html += "</ul>"
document.getElementById("allergens").innerHTML = allergen_html