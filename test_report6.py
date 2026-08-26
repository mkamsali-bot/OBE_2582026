from services.nba_report6_service import get_direct_co_po_contribution

print("Calling service...")

data = get_direct_co_po_contribution(3)

print(type(data))
print(len(data))
print(data[0])