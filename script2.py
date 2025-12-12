import csv

csv_file = "MX.csv"

# Store nodes (classes) and connections (lines)
nodes = {}
connections = []

with open(csv_file, newline='', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        shape_id = row.get("Id")
        name = row.get("Name", "").strip()
        text = row.get("Text Area 1", "").strip()
        line_src = row.get("Line Source", "").strip()
        line_dst = row.get("Line Destination", "").strip()
        label = row.get("Text Area 2", "").strip()

        # Treat Blocks/MinimalTextBlocks/TerminatorBlocks as UML classes
        if name in ["Block", "MinimalTextBlock", "TerminatorBlock"]:
            if text:  # only add if it has a label
                nodes[shape_id] = text.replace("\n", " ")

        # Treat Lines as UML connections
        if name == "Line" and line_src and line_dst:
            src = nodes.get(line_src)
            dst = nodes.get(line_dst)
            if src and dst:
                connections.append((src, dst, label))

# Output PlantUML
print("@startuml")
for node in nodes.values():
    print(f"class {node} {{ }}")
for src, dst, label in connections:
    if label:
        print(f"{src} --> {dst} : {label}")
    else:
        print(f"{src} --> {dst}")
print("@enduml")
