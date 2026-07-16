subscribers = {"riya@mail.com", "aman@mail.com", "sara@mail.com", "john@mail.com"}
customers = {"aman@mail.com", "sara@mail.com", "kiran@mail.com"}

never_purchased = subscribers - customers # in subscribers but not customers
purchased_no_sub = customers - subscribers # in customers but not subscribers

print("Subscribed but never purchased:", never_purchased)
print("Purchased but never subscribed:", purchased_no_sub)