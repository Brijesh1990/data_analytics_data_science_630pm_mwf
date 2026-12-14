import os

# path = r"E:\data_analytics_data_science_630pm\data_analytics\module-3-python\advanced-python\5-file-handeling"

# if os.path.exists(path):
#     files = os.listdir(path)

#     for file in files:
#         print(file)
# else:
#     print("Folder path does not exist!")


path="E:/data_analytics_data_science_630pm/data_analytics/module-3-python/advanced-python/5-file-handeling"

if os.path.exists(path):
    files = os.listdir(path)

    for file in files:
        print(file)
else:
    print("Folder path does not exist!")