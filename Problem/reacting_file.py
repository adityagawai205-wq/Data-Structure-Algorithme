# import os

# folder = "01.Array"

# for i in range(1, 34):
#     filename = f"{i:02}.Array.py"
#     filepath = os.path.join(folder, filename)

#     with open(filepath, "w") as file:
#         pass
# import os

# print(os.getcwd())
# print("33 files created successfully!")

import os

folder = "Problem/01.Array"

for i in range(1, 34):
    filename = f"{i:02}.Array.py"
    filepath = os.path.join(folder, filename)

    if not os.path.exists(filepath):
        with open(filepath, "w") as file:
            pass

print("33 files created successfully!")