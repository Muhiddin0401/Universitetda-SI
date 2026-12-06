import json

# JSON fayl nomi
filename = "sematik.json"

# Faylni o'qish
with open(filename, "r", encoding="utf-8") as f:
    data = json.load(f)

# Har bir node va uning relationslarini chiqarish
for node_entry in data:
    node_name = node_entry.get("node")
    relations = node_entry.get("relations", [])

    print(f"\nNode: {node_name}")
    if relations:
        print("Relations:")
        for rel in relations:
            relation_type = rel.get("relation")
            target = rel.get("target")
            print(f"  - {relation_type} -> {target}")
    else:
        print("No relations.")
