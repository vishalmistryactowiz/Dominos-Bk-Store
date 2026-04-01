# from itemadapter import ItemAdapter
# import mysql.connector
#
#
# class BurgerkingsPipeline:
#     def __init__(self):
#         self.conn = None
#         self.curr = None
#         self.create_connection()
#         self.create_table()
#
#     def create_connection(self):
#         self.conn = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="actowiz",
#             database="stores_scrapy_db"
#         )
#         self.curr = self.conn.cursor()
#
#     def create_table(self):
#         self.curr.execute("""
#             CREATE TABLE IF NOT EXISTS burgerKings (
#                 id INT AUTO_INCREMENT PRIMARY KEY,
#                 outlet_name TEXT,
#                 storeId TEXT,
#                 state TEXT,
#                 city TEXT,
#                 OutletAddress TEXT,
#                 pincode TEXT,
#                 DeliveryTime TEXT,
#                 landmark TEXT,
#                 Phone TEXT,
#                 timings TEXT,
#                 MapUrl TEXT,
#                 OutletUrl TEXT,
#                 Cost TEXT,
#                 Status TEXT,
#                 menuUrl TEXT
#             )
#         """)
#
#         self.curr.execute("""
#             CREATE TABLE IF NOT EXISTS dominos (
#                 id INT AUTO_INCREMENT PRIMARY KEY,
#                 outlet_name TEXT,
#                 storeId TEXT,
#                 state TEXT,
#                 city TEXT,
#                 OutletAddress TEXT,
#                 pincode TEXT,
#                 DeliveryTime TEXT,
#                 landmark TEXT,
#                 Phone TEXT,
#                 timings TEXT,
#                 MapUrl TEXT,
#                 OutletUrl TEXT,
#                 Cost TEXT,
#                 Status TEXT,
#                 menuUrl TEXT
#             )
#         """)
#         self.conn.commit()
#
#     def process_item(self, item, spider):
#         if spider.name == "bk_spider":
#             self.insert_burgerking(item)
#
#         elif spider.name == "dominos":
#             self.insert_dominos(item)
#
#         return item
#
#     def insert_burgerking(self, item):
#         self.curr.execute("""
#             INSERT INTO burgerKings (
#                 outlet_name,
#                 storeId,
#                 state,
#                 city,
#                 OutletAddress,
#                 pincode,
#                 DeliveryTime,
#                 landmark,
#                 Phone,
#                 timings,
#                 MapUrl,
#                 OutletUrl,
#                 Cost,
#                 Status,
#                 menuUrl
#             )
#             VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
#         """, (
#             item.get("outlet_name"),
#             item.get("storeId"),
#             item.get("state"),
#             item.get("city"),
#             item.get("OutletAddress"),
#             item.get("pincode"),
#             item.get("DeliveryTime"),
#             item.get("landmark"),
#             item.get("Phone"),
#             item.get("timings"),
#             item.get("MapUrl"),
#             item.get("OutletUrl"),
#             item.get("Cost"),
#             item.get("Status"),
#             item.get("menuUrl")
#         ))
#         self.conn.commit()
#
#     def insert_dominos(self, item):
#         self.curr.execute("""
#             INSERT INTO dominos (
#                 outlet_name,
#                 storeId,
#                 state,
#                 city,
#                 OutletAddress,
#                 pincode,
#                 DeliveryTime,
#                 landmark,
#                 Phone,
#                 timings,
#                 MapUrl,
#                 OutletUrl,
#                 Cost,
#                 Status,
#                 menuUrl
#             )
#             VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
#         """, (
#             item.get("outlet_name"),
#             item.get("storeId"),
#             item.get("state"),
#             item.get("city"),
#             item.get("OutletAddress"),
#             item.get("pincode"),
#             item.get("DeliveryTime"),
#             item.get("landmark"),
#             item.get("Phone"),
#             item.get("timings"),
#             item.get("MapUrl"),
#             item.get("OutletUrl"),
#             item.get("Cost"),
#             item.get("Status"),
#             item.get("menuUrl")
#         ))
#         self.conn.commit()
#
#     def close_spider(self, spider):
#         if self.curr:
#             self.curr.close()
#         if self.conn:
#             self.conn.close()