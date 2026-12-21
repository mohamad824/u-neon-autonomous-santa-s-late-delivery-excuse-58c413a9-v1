import os

TEXT = "Sorry I'm late — your parcel needed a witness protection check. It saw what the wrapping paper did to the last gift."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
