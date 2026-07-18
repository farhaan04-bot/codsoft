from services.trainer import load_dataset

faces, labels, label_map = load_dataset()

print("\nSummary")
print("-------------------")
print("Total Faces :", len(faces))
print("Total Labels:", len(labels))
print(label_map)