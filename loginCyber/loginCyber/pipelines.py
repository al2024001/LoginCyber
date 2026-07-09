import mysql.connector
class MariaDBPipeline:
    def open_spider(self,spider):
        self.connection=mysql.connector.connect(
            host="localhost",
            port=3306,
            user="root",
            password="",
            database="scrapy",
            charset="utf8mb4"
        )
        self.cursor=self.connection.cursor()
    def close_spider(self,spider):
        if self.connection.is_connected():
            self.cursor.close()
            self.connection.close()
    def process_item(self, item, spider):
            sql="INSERT IGNORE INTO produtos(nome,imagem_url,preco,disponibilidade,codigo)VALUES(%s,%s,%s,%s,%s)"
            valores=(item.get("nome"),item.get("imagem_url"),item.get("preco"),item.get("disponibilidade"),item.get("codigo"))
            try:
                self.cursor.execute(sql,valores)
                self.connection.commit()
            except Exception as e:
                 spider.logger("erro")
                 self.connection.rollback()    
            return item    